"""Finite checks for the fine-wilf-extremal investigation (frozen range in LOG.md, entry 1).

Run: python3 check.py   (standard library only; prints one line per check and exits 1 on any mismatch)

Nothing here proves a general statement; it can only refute the stated forms.
"""
from itertools import product
from math import gcd
import sys

FAIL = []


def report(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    if not ok:
        FAIL.append(name)


def has_period(w, p):
    return all(w[i] == w[i + p] for i in range(len(w) - p))


def components(n, p, q):
    """Connected components of the period graph G(n; p, q) on positions 0..n-1."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edges = 0
    for s in (p, q):
        for i in range(n - s):
            a, b = find(i), find(i + s)
            edges += 1
            if a != b:
                parent[a] = b
    comps = {}
    for i in range(n):
        comps.setdefault(find(i), []).append(i)
    return list(comps.values()), edges


def c_coprime(n, p, q):
    """Claimed component count for coprime p, q and n <= p + q - 1."""
    return n - max(0, n - p) - max(0, n - q)


def c_formula(n, p, q):
    """Claimed component count for all p, q >= 1, n >= 0."""
    d = gcd(p, q)
    pp, qq = p // d, q // d
    total = 0
    for r in range(d):
        nr = len(range(r, n, d))  # length of residue column r
        total += c_coprime(min(nr, pp + qq - 1), pp, qq) if nr > 0 else 0
    return total


# H1: forest up to p+q-d (edges counted with multiplicity when p == q), component formula everywhere.
ok_forest = ok_formula = True
bad = []
for p in range(1, 25):
    for q in range(1, 25):
        d = gcd(p, q)
        for n in range(0, p + q + 3):
            comps, edges = components(n, p, q)
            if len(comps) != c_formula(n, p, q):
                ok_formula = False
                bad.append((n, p, q, len(comps), c_formula(n, p, q)))
            if p != q and n <= p + q - d and n - edges != len(comps):
                ok_forest = False
            if n >= p + q - d and len(comps) != d:
                ok_formula = False
                bad.append(("threshold", n, p, q))
report("H1 forest up to p+q-gcd (p!=q, 1<=p,q<=24)", ok_forest)
report("H1 component formula (1<=p,q<=24, n<=p+q+2)", ok_formula, str(bad[:3]))

# Exact count of words with periods p and q is k^c(n;p,q), by brute force.
ok_count = True
checked = 0
for k in (2, 3):
    for p in range(1, 8):
        for q in range(1, 8):
            for n in range(0, 12):
                if k ** n > 200_000:
                    continue
                cnt = sum(1 for w in product(range(k), repeat=n) if has_period(w, p) and has_period(w, q))
                checked += 1
                if cnt != k ** c_formula(n, p, q):
                    ok_count = False
report("count = k^c brute force (k=2,3; p,q<=7; n<=11)", ok_count, f"{checked} cases")

# Fine-Wilf threshold sharpness: at n = p+q-d-1 some word has periods p, q but not d (when p, q not multiples of each other).
ok_sharp = True
for k in (2, 3):
    for p in range(1, 8):
        for q in range(1, 8):
            d = gcd(p, q)
            n = p + q - d - 1
            if n < 0 or k ** n > 200_000:
                continue
            exists = any(has_period(w, p) and has_period(w, q) and not has_period(w, d)
                         for w in product(range(k), repeat=n))
            expected = d not in (p, q)  # if d is p or q, the period d is already given
            if exists != expected:
                ok_sharp = False
report("sharpness at p+q-gcd-1 iff neither period divides the other", ok_sharp)


# H2: extremal words in the gcd-d case: d-1 constant long columns, one non-constant short column
# that has periods p/d, q/d; and their number is k^d (k-1).
def is_h2_shape(w, p, q):
    d = gcd(p, q)
    pp, qq = p // d, q // d
    cols = [w[r::d] for r in range(d)]
    if any(len(cols[r]) != pp + qq - 1 for r in range(d - 1)) or len(cols[d - 1]) != pp + qq - 2:
        return False
    if any(len(set(c)) > 1 for c in cols[:d - 1]):
        return False
    c = cols[d - 1]
    return len(set(c)) == 2 and has_period(c, pp) and has_period(c, qq)


ok_h2 = ok_h2_count = True
cases = 0
for k in (2, 3):
    for p in range(2, 9):
        for q in range(p + 1, 9):
            d = gcd(p, q)
            if d == 1 or q % p == 0:
                continue
            n = p + q - d - 1
            if k ** n > 200_000:
                continue
            ext = [w for w in product(range(k), repeat=n)
                   if has_period(w, p) and has_period(w, q) and not has_period(w, d)]
            cases += 1
            shaped = [w for w in product(range(k), repeat=n) if is_h2_shape(w, p, q)]
            if set(ext) != set(shaped):
                ok_h2 = False
            if len(ext) != k ** d * (k - 1):
                ok_h2_count = False
report("H2 gcd-case extremal shape (brute force)", ok_h2, f"{cases} (k,p,q) cases")
report("H2 extremal count k^d (k-1)", ok_h2_count)


# Coprime extremal words: binary, palindromic, and the non-unary ones have a unique period pair.
def z(h, m):
    return tuple((n + 1) * h // m - n * h // m for n in range(1, m - 1))


def central_words(m):
    """Binary words of length m-2 having coprime periods k, l with k + l = m (Theorem 2.2.11 definition)."""
    out = {}
    for w in product((0, 1), repeat=m - 2):
        pairs = [(k, m - k) for k in range(1, m // 2 + 1)
                 if gcd(k, m) == 1 and has_period(w, k) and has_period(w, m - k)]
        if pairs:
            out[w] = pairs
    return out


ok_pal = ok_unique = ok_count_c = ok_bij = ok_periods = True
for m in range(2, 21):  # brute-force side of H3 (2^(m-2) words)
    cw = central_words(m)
    phi = sum(1 for h in range(1, m) if gcd(h, m) == 1) if m > 1 else 1
    if len(cw) != phi:
        ok_count_c = False
    for w, pairs in cw.items():
        if w != w[::-1]:
            ok_pal = False
        if len(set(w)) == 2 and len(pairs) != 1:
            ok_unique = False
    zs = {z(h, m) for h in range(1, m) if gcd(h, m) == 1}
    if zs != set(cw):
        ok_bij = False
report("central count = phi(m) for length m-2 (2<=m<=20)", ok_count_c)
report("central words are palindromes (2<=m<=20)", ok_pal)
report("non-unary central word has a unique period pair (2<=m<=20)", ok_unique)
report("{z_{h,m}} = central words of length m-2 (2<=m<=20)", ok_bij)

# H3 forward/inverse on 2 <= m <= 60 without brute force over words.
for m in range(2, 61):
    for h in range(1, m):
        if gcd(h, m) != 1:
            continue
        w = z(h, m)
        if sum(w) + 1 != h or len(w) + 2 != m:  # inverse recovers (h, m)
            ok_bij = False
        k = pow(h, -1, m) if m > 1 else 1
        if not (has_period(w, k) and has_period(w, m - k)):
            ok_periods = False
report("H3 inverse w -> (|w|_1 + 1, |w| + 2) on z_{h,m}, 2<=m<=60", ok_bij)
report("z_{h,m} has periods k, m-k with kh = 1 mod m, 2<=m<=60", ok_periods)
report("Example 2.2.14 z_{5,18}", "".join(map(str, z(5, 18))) == "0010001001000100"
       and has_period(z(5, 18), 7) and has_period(z(5, 18), 11))


# Component colouring: for coprime 2 <= p < q, G(p+q-2) has 2 components;
# check the class of position i is the bit a_{i+1} of z_{h,m} (h = p^{-1} mod m) up to swapping.
ok_col = True
for p in range(2, 30):
    for q in range(p + 1, 30):
        if gcd(p, q) != 1:
            continue
        m = p + q
        comps, _ = components(m - 2, p, q)
        if len(comps) != 2:
            ok_col = False
            continue
        h = pow(p, -1, m)
        w = z(h, m)
        cls = {i: j for j, c in enumerate(comps) for i in c}
        if not (all(cls[i] == w[i] for i in range(m - 2)) or all(cls[i] != w[i] for i in range(m - 2))):
            ok_col = False
report("2-colouring of G(p+q-2;p,q) equals z_{p^-1 mod m, m} up to swap (p<q<30)", ok_col)


# H2 on a wider range by colouring components (exact: a word has periods p and q iff it is constant
# on every component of G(n; p, q)).
ok_h2w = True
cases = 0
for k in (2, 3):
    for p in range(2, 17):
        for q in range(p + 1, 17):
            d = gcd(p, q)
            if d == 1 or q % p == 0:
                continue
            n = p + q - d - 1
            comps, _ = components(n, p, q)
            if k ** len(comps) > 200_000:
                continue
            cases += 1
            ext = set()
            for colours in product(range(k), repeat=len(comps)):
                w = [None] * n
                for c, col in zip(comps, colours):
                    for i in c:
                        w[i] = col
                w = tuple(w)
                if not has_period(w, d):
                    ext.add(w)
                if (not has_period(w, d)) != is_h2_shape(w, p, q):
                    ok_h2w = False
            if len(ext) != k ** d * (k - 1):
                ok_h2w = False
report("H2 shape and count by component colouring (k=2,3; p<q<=16, gcd>1)", ok_h2w, f"{cases} cases")


# P10P split (Corollary 2.2.9 form) of non-unary z_{h,m}: unique, with |p| + 2 = h^-1 mod m.
ok_split = True
tot = 0
for m in range(4, 200):
    for h in range(2, m - 1):
        if gcd(h, m) != 1:
            continue
        s = "".join(map(str, z(h, m)))
        sp = [i for i in range(len(s) - 1) if s[i:i + 2] == "10"
              and s[:i] == s[:i][::-1] and s[i + 2:] == s[i + 2:][::-1]]
        tot += 1
        if len(sp) != 1 or sp[0] + 2 != pow(h, -1, m):
            ok_split = False
report("P10P split unique with |p|+2 = h^-1 mod m (4<=m<200)", ok_split, f"{tot} words")

sys.exit(1 if FAIL else 0)
