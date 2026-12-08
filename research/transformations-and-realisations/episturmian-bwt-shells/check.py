"""Finite checks for the episturmian BWT shell law (LOG.md, H1-H6).

Naive reference: BWT of a primitive cyclic word sorts its rotations (for primitive words the
omega-order of rotations equals lexicographic order of the length-n rotations); eBWT of a
multiset sorts all rotations by omega-order, compared on length lcm-safe prefixes.
Orders on the alphabet are given as a string listing letters from smallest to largest.
Run: python3 -I check.py > check.out
"""
import itertools
import random
import sys
from collections import Counter

random.seed(20261208)


def key(order):
    rank = {c: i for i, c in enumerate(order)}
    return lambda s: [rank[c] for c in s]


def is_primitive(w):
    n = len(w)
    return all(n % p or w != w[p:] + w[:p] for p in range(1, n))


def bwt(w, order):
    k = key(order)
    n = len(w)
    rots = sorted(range(n), key=lambda i: k(w[i:] + w[:i]))
    return "".join(w[i - 1] for i in rots)


def ebwt(ws, order):
    k = key(order)
    L = max(len(w) for w in ws)
    rows = []
    for w in ws:
        n = len(w)
        for i in range(n):
            r = w[i:] + w[:i]
            # omega-order of periodic words: compare prefixes of length |u|+|v| (Fine-Wilf)
            rows.append((k((r * (2 * L // n + 2))[: 2 * L + 1]), w[i - 1]))
    rows.sort(key=lambda t: t[0])
    return "".join(c for _, c in rows)


def mu(x, w):
    return "".join(c if c == x else x + c for c in w)


def tau(x, w):
    return "".join(c if c == x else c + x for c in w)


def shell(x, w_bwt, w, order):
    lo = sum(1 for c in w if order.index(c) < order.index(x))
    hi = sum(1 for c in w if order.index(c) > order.index(x))
    return x * lo + w_bwt + x * hi


def runs(s):
    return 0 if not s else 1 + sum(1 for a, b in zip(s, s[1:]) if a != b)


def words(alpha, n):
    for t in itertools.product(alpha, repeat=n):
        yield "".join(t)


def orders(alpha):
    return ["".join(p) for p in itertools.permutations(alpha)]


fails = Counter()
counts = Counter()

# H1, H2: shell law and run increment, exhaustive.
for alpha, nmax in (("a", 1), ("ab", 12), ("abc", 9), ("abcd", 7)):
    for n in range(1, nmax + 1):
        for w in words(alpha, n):
            if not is_primitive(w):
                continue
            for order in orders(alpha):
                b = bwt(w, order)
                for x in alpha:
                    for phi in (mu, tau):
                        img = phi(x, w)
                        counts["H1"] += 1
                        if bwt(img, order) != shell(x, b, w, order):
                            fails["H1"] += 1
                            if fails["H1"] < 5:
                                print("H1 FAIL", w, x, order, phi.__name__)
                    lo = any(order.index(c) < order.index(x) for c in w)
                    hi = any(order.index(c) > order.index(x) for c in w)
                    pred = runs(b) + (lo and b[0] != x) + (hi and b[-1] != x)
                    counts["H2"] += 1
                    if runs(bwt(mu(x, w), order)) != pred:
                        fails["H2"] += 1
                    # image primitive
                    counts["prim"] += 1
                    if not is_primitive(mu(x, w)):
                        fails["prim"] += 1

# H6: eBWT on random multisets of primitive words (duplicates allowed).
for _ in range(4000):
    alpha = random.choice(["ab", "abc", "abcd"])
    m = random.randint(1, 4)
    ws = []
    while len(ws) < m:
        w = "".join(random.choice(alpha) for _ in range(random.randint(1, 7)))
        if is_primitive(w):
            ws.append(w)
    order = "".join(random.sample(alpha, len(alpha)))
    x = random.choice(alpha)
    b = ebwt(ws, order)
    allw = "".join(ws)
    counts["H6"] += 1
    if ebwt([mu(x, w) for w in ws], order) != shell(x, b, allw, order):
        fails["H6"] += 1


# Directive words: sigma_delta(s) with delta = x1..xm, outermost x1 (tau convention of FZ).
def apply_dir(delta, s, phi=tau):
    for x in reversed(delta):
        s = phi(x, s)
    return s


def shell_word(delta, s, order):
    """Run-length shell list [(letter, exponent)] of BWT(sigma_delta(s)) by H1, never materialising."""
    # parikh vectors of inner words w_i = sigma_{x_{i+1}..x_m}(s)
    m = len(delta)
    par = [None] * (m + 1)
    par[m] = Counter(s)
    for i in range(m - 1, -1, -1):
        x = delta[i]
        p = Counter(par[i + 1])
        p[x] += sum(v for c, v in par[i + 1].items() if c != x)
        par[i] = p
    left, right = [], []
    for i, x in enumerate(delta):
        w = par[i + 1]
        lo = sum(v for c, v in w.items() if order.index(c) < order.index(x))
        hi = sum(v for c, v in w.items() if order.index(c) > order.index(x))
        if lo:
            left.append((x, lo))
        if hi:
            right.append((x, hi))
    centre = [(c, 1) for c in bwt(s, order)]
    return left + centre + right[::-1]


def rle_merge(lst):
    out = []
    for c, e in lst:
        if out and out[-1][0] == c:
            out[-1] = (c, out[-1][1] + e)
        else:
            out.append((c, e))
    return out


def expand(lst):
    return "".join(c * e for c, e in lst)


def noninc(s, order):
    return all(order.index(a) >= order.index(b) for a, b in zip(s, s[1:]))


def fz_cor13(delta, z):
    """FZ Corollary 13: clusters iff some z' such that z' followed by both other letters
    (at increasing indices) does not occur in delta.z; perfect for orders with z' in the middle."""
    word = delta + z
    good = []
    for zp in "abc":
        others = [c for c in "abc" if c != zp]
        try:
            i = word.index(zp)
        except ValueError:
            good.append(zp)
            continue
        rest = word[i + 1:]
        bad = False
        for u, v in (others, others[::-1]):
            j = rest.find(u)
            if j >= 0 and v in rest[j + 1:]:
                bad = True
        if not bad:
            good.append(zp)
    return good


for m in range(0, 10):
    for delta in words("abc", m) if m else [""]:
        for z in "abc":
            T = apply_dir(delta, z)
            if not is_primitive(T):
                fails["dir-prim"] += 1
            good = fz_cor13(delta, z)
            for order in orders("abc"):
                sw = rle_merge(shell_word(delta, z, order))
                b = bwt(T, order)
                counts["H1-dir"] += 1
                if expand(sw) != b:
                    fails["H1-dir"] += 1
                pc = noninc(b, order)
                pc_shell = noninc(expand(sw), order)
                counts["H4-shell"] += 1
                if pc != pc_shell:
                    fails["H4-shell"] += 1
                if len(set(T)) == 3:
                    counts["H4-FZ-perfect"] += 1
                    if pc != (order[1] in good):
                        fails["H4-FZ-perfect"] += 1
                        if fails["H4-FZ-perfect"] < 6:
                            print("FZ perfect mismatch", delta, z, order, pc, good, b)
                    clus = runs(b) == len(set(T))
                    counts["H4-FZ-cluster"] += 1
                    # FZ: for an order with no admissible z' in the middle, no clustering for any permutation
                    if clus != (order[1] in good):
                        fails["H4-FZ-cluster"] += 1
                        if fails["H4-FZ-cluster"] < 6:
                            print("FZ cluster mismatch", delta, z, order, clus, good, b)
                # H5: derivation by first directive letter: shell of the derived word is the inner factor
                if delta:
                    inner = apply_dir(delta[1:], z)
                    if pc and not noninc(bwt(inner, order), order):
                        fails["H5-preserve"] += 1
                    counts["H5-preserve"] += 1
                    if not pc and noninc(bwt(inner, order), order):
                        counts["H5-created"] += 1

# H5 proper: the cyclic return words to x in mu_x(w) / tau_x(w) and the induced order.
def derive_letter(T, x, order):
    """Cyclic derived word of T w.r.t. the factor x (return blocks starting at each x), with the
    induced order on blocks (r1 < r2 iff (r1 x)^omega ... compare r1.x lexicographically)."""
    n = len(T)
    occ = [i for i in range(n) if T[i] == x]
    blocks = []
    for j, i in enumerate(occ):
        nxt = occ[(j + 1) % len(occ)]
        ln = (nxt - i) % n or n
        blocks.append((T + T)[i:i + ln])
    return blocks


for alpha, nmax in (("ab", 10), ("abc", 8), ("abcd", 6)):
    for n in range(1, nmax + 1):
        for w in words(alpha, n):
            if not is_primitive(w):
                continue
            for x in alpha:
                T = mu(x, w)
                bl = derive_letter(T, x, alpha)
                # blocks, read cyclically from the first x, spell mu_x of a rotation of w
                inv = {mu(x, c): c for c in alpha}
                dw = "".join(inv[b] for b in bl)
                counts["H5-derive"] += 1
                ok = any(dw == w[i:] + w[:i] for i in range(n))
                # induced order on return blocks equals the order on letters
                for order in orders(alpha):
                    k = key(order)
                    bs = sorted(set(bl), key=lambda r: k(r + x))
                    if [inv[b] for b in bs] != sorted({inv[b] for b in bl}, key=order.index):
                        ok = False
                if not ok:
                    fails["H5-derive"] += 1

# H3: Theorem L4b k-bonacci words t_n = sigma_k^n(0), sigma_k = mu_0 o pi; directive 0 1 ... (n-1 mod k), seed n mod k.
def kbon(k, n):
    s = "0"
    for _ in range(n):
        s = "".join("0" + str(int(c) + 1) if int(c) < k - 1 else "0" for c in s)
    return s


for k in range(2, 6):
    alpha = "".join(str(i) for i in range(k))
    for n in range(0, 4 * k + 1):
        t = kbon(k, n)
        if len(t) > 6000:
            break
        delta = "".join(str(i % k) for i in range(n))
        seed = str(n % k)
        counts["H3"] += 1
        if apply_dir(delta, seed, mu) != t:
            fails["H3-word"] += 1
        sw = rle_merge(shell_word(delta, seed, alpha))
        if expand(sw) != bwt(t, alpha):
            fails["H3"] += 1
        q, j = divmod(n, k)
        if k >= 3:
            pred = n + 1 if q == 0 else 2 * (k - 1) * q + 1 + min(j, k - 2)
        else:
            pred = 1 if n == 0 else 2
        if len(sw) != pred:
            fails["H3-runs"] += 1

# Large RLE realisation: Tribonacci directive (abc)^m, seed a, m up to 60 (|T| ~ 1e15): runs only.
big = []
for m in (10, 20, 40, 60):
    delta = ("abc" * m)[: m * 3]
    sw = rle_merge(shell_word(delta, "a", "abc"))
    big.append((len(delta), sum(e for _, e in sw), len(sw)))

for kk in sorted(counts):
    print(f"{kk}: {counts[kk]} cases, {fails.get(kk, 0)} failures")
for kk in sorted(set(fails) - set(counts)):
    print(f"{kk}: {fails[kk]} failures")
print("H5-created (non-clustering words whose first-letter derivative clusters):", counts["H5-created"])
print("RLE shells, Tribonacci-directive (abc)^m prefix, order a<b<c: (|delta|, |T|, runs) =", big)
sys.exit(1 if fails else 0)
