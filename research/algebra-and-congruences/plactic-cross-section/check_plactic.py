"""Exhaustive finite checks for the plactic cross-section investigation.

Frozen rule: see log.md (2026-12-05 20:15 UTC). Words are tuples over 1..n.
A tableau is stored as a list of rows, bottom row first; its reading word
lists the rows from the top row down to the bottom row (acow ch. 5 convention).
Run: python3 check_plactic.py  (prints one line per check, exits 1 on failure)
"""
import itertools
import math
import sys
from collections import defaultdict

FAIL = []


def report(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        FAIL.append(name)


# ---------- Schensted insertion ----------

def row_insert(row, x):
    """Insert x into nondecreasing row. Return (new_row, bumped or None)."""
    for i, y in enumerate(row):
        if y > x:
            new = list(row)
            new[i] = x
            return new, y
    return list(row) + [x], None


def insert(tab, x):
    """Insert x into tableau (rows bottom-first). Return (tableau, row index of new box)."""
    tab = [list(r) for r in tab]
    r = 0
    while True:
        if r == len(tab):
            tab.append([x])
            return tab, r
        tab[r], x = row_insert(tab[r], x)
        if x is None:
            return tab, r
        r += 1


def P(w):
    t = []
    for x in w:
        t, _ = insert(t, x)
    return t


def PQ(w):
    t, q = [], []
    for i, x in enumerate(w, 1):
        t, r = insert(t, x)
        if r == len(q):
            q.append([])
        q[r].append(i)
    return t, q


def reading(t):
    return tuple(x for row in reversed(t) for x in row)


def shape(t):
    return tuple(len(r) for r in t)


def key(t):
    return tuple(tuple(r) for r in t)


def is_tableau(t):
    for r in t:
        if any(r[i] > r[i + 1] for i in range(len(r) - 1)):
            return False
    for lo, hi in zip(t, t[1:]):
        if len(hi) > len(lo) or any(hi[i] <= lo[i] for i in range(len(hi))):
            return False
    return True


def inverse_rs(t, q):
    """Reverse bumping: delete boxes of q labelled m, m-1, ..., 1 from t."""
    t = [list(r) for r in t]
    q = [list(r) for r in q]
    m = sum(map(len, q))
    out = []
    for lab in range(m, 0, -1):
        r = next(i for i, row in enumerate(q) if row and row[-1] == lab)
        q[r].pop()
        x = t[r].pop()
        if not t[r]:
            t.pop(); q.pop()
        for rr in range(r - 1, -1, -1):
            row = t[rr]
            # rightmost letter strictly smaller than x is bumped out, x takes its place
            j = max(i for i, y in enumerate(row) if y < x)
            row[j], x = x, row[j]
        out.append(x)
    return tuple(reversed(out))


# ---------- Knuth congruence ----------

def knuth_moves(w):
    for i in range(len(w) - 2):
        a, b, c = w[i:i + 3]
        if min(a, b) <= c < max(a, b):  # xzy <-> zxy, x <= y < z
            yield w[:i] + (b, a, c) + w[i + 3:]
        if min(b, c) < a <= max(b, c):  # yxz <-> yzx, x < y <= z
            yield w[:i] + (a, c, b) + w[i + 3:]


def knuth_classes(words):
    parent = {w: w for w in words}

    def find(w):
        while parent[w] != w:
            parent[w] = parent[parent[w]]
            w = parent[w]
        return w

    for w in words:
        for v in knuth_moves(w):
            a, b = find(w), find(v)
            if a != b:
                parent[a] = b
    cls = defaultdict(list)
    for w in words:
        cls[find(w)].append(w)
    return list(cls.values())


# ---------- helpers ----------

def hook_count(lam):
    m = sum(lam)
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    prod = 1
    for i, r in enumerate(lam):
        for j in range(r):
            prod *= (r - j - 1) + (conj[j] - i - 1) + 1
    return math.factorial(m) // prod


def conjugate(lam):
    return tuple(sum(1 for r in lam if r > j) for j in range(lam[0])) if lam else ()


def longest(seq, strict_decreasing):
    best = []
    for i, x in enumerate(seq):
        b = 1
        for j in range(i):
            if (seq[j] > x if strict_decreasing else seq[j] <= x):
                b = max(b, best[j] + 1)
        best.append(b)
    return max(best, default=0)


def greene(w, k, decreasing):
    """l_k (nondecreasing) or l'_k (strictly decreasing) by Dilworth duality."""
    m = len(w)
    best = 0
    for mask in range(1 << m):
        sub = [w[i] for i in range(m) if mask >> i & 1]
        if len(sub) <= best:
            continue
        # covered by k chains iff longest antichain <= k
        if longest(sub, strict_decreasing=not decreasing) <= k:
            best = len(sub)
    return best


def std(w):
    order = sorted(range(len(w)), key=lambda i: (w[i], i))
    s = [0] * len(w)
    for rank, i in enumerate(order, 1):
        s[i] = rank
    return tuple(s)


def inv(s):
    r = [0] * len(s)
    for i, x in enumerate(s, 1):
        r[x - 1] = i
    return tuple(r)


def column_reading(t):
    """Columns left to right, each read top to bottom (strictly decreasing)."""
    out = []
    for j in range(len(t[0]) if t else 0):
        out.extend(t[r][j] for r in range(len(t) - 1, -1, -1) if len(t[r]) > j)
    return tuple(out)


def series_coeff(n, k):
    # coefficient of z^k in (1-z)^-n (1-z^2)^-(n(n-1)/2)
    e = n * (n - 1) // 2
    tot = 0
    for j in range(k // 2 + 1):
        a = math.comb(n - 1 + k - 2 * j, k - 2 * j)
        b = math.comb(e - 1 + j, j) if e else (1 if j == 0 else 0)
        tot += a * b
    return tot


def bicyclic(w):
    """Image in <a,b | ba = 1> with a=1, b=2: normal form (i, j) for a^i b^j."""
    i = j = 0  # current normal form a^i b^j; append letters
    for x in w:
        if x == 1:
            if j:
                j -= 1  # b a = 1
            else:
                i += 1
        else:
            j += 1
    return (i, j)


# ---------- the checks ----------

LIMITS = {1: 12, 2: 12, 3: 9, 4: 8}


def main():
    c1 = c2 = c4 = c6 = c7 = c8 = c9 = c10 = c11 = True
    counter = {}
    totals = 0
    for n, M in LIMITS.items():
        for m in range(M + 1):
            words = list(itertools.product(range(1, n + 1), repeat=m))
            totals += len(words)
            classes = knuth_classes(words)
            Pof = {w: key(P(w)) for w in words}
            # C1: Knuth classes = P-fibres
            fib = defaultdict(set)
            for w in words:
                fib[Pof[w]].add(w)
            if sorted(map(frozenset, classes), key=sorted) != sorted(map(frozenset, fib.values()), key=sorted):
                c1 = False
            # C2
            for tk, ws in fib.items():
                t = [list(r) for r in tk]
                tabs = [w for w in ws if key(P(w)) == tk and is_tableau(P(w)) and reading(P(w)) == w]
                if not is_tableau(t) or Pof[reading(t)] != tk or len(tabs) != 1:
                    c2 = False
                # C8 column reading
                if Pof.get(column_reading(t), None) != tk:
                    c8 = False
            # C9
            if len(fib) != series_coeff(n, m):
                c9 = False
                counter.setdefault('C9', (n, m, len(fib), series_coeff(n, m)))
            # C4: (P,Q) injective, inverse, class sizes
            seen = set()
            for w in words:
                t, q = PQ(w)
                if shape(q) != shape(t) or sorted(x for r in q for x in r) != list(range(1, m + 1)) or not is_tableau(q):
                    c4 = False
                pair = (key(t), key(q))
                if pair in seen or inverse_rs(t, q) != w:
                    c4 = False
                seen.add(pair)
            for tk, ws in fib.items():
                if len(ws) != hook_count(tuple(len(r) for r in tk)):
                    c4 = False
            # C6: restriction to intervals descends; non-intervals may fail
            for lo in range(1, n + 1):
                for hi in range(lo, n + 1):
                    for ws in fib.values():
                        imgs = {key(P(tuple(x for x in w if lo <= x <= hi))) for w in ws}
                        if len(imgs) != 1:
                            c6 = False
            if n >= 3 and m == 3 and 'C6-non-interval' not in counter:
                for ws in fib.values():
                    imgs = {tuple(x for x in w if x in (1, 3)) for w in ws}
                    if len({key(P(v)) for v in imgs}) > 1:
                        counter['C6-non-interval'] = (sorted(ws), sorted(imgs))
                        break
            # C7: reversal with complement descends; plain reversal fails
            for ws in fib.values():
                rc = {key(P(tuple(n + 1 - x for x in reversed(w)))) for w in ws}
                if len(rc) != 1:
                    c7 = False
                if n >= 2 and 'C7-reversal' not in counter:
                    rv = {key(P(tuple(reversed(w)))) for w in ws}
                    if len(rv) > 1:
                        counter['C7-reversal'] = (n, sorted(ws))
            # C10: two letters
            if n == 2:
                img = {}
                for tk, ws in fib.items():
                    vals = {(w.count(1), w.count(2), bicyclic(w)) for w in ws}
                    if len(vals) != 1:
                        c10 = False
                    v = vals.pop()
                    if v in img:
                        c10 = False
                    img[v] = tk
            # C11: standardisation descends, Q(w) = Q(std w)
            for ws in fib.values():
                if len({key(P(std(w))) for w in ws}) != 1:
                    c11 = False
            for w in words:
                if key(PQ(w)[1]) != key(PQ(std(w))[1]):
                    c11 = False
    report('C1 Knuth classes = P-fibres', c1, f'({totals} words)')
    report('C2 one tableau per class, P idempotent', c2)
    report('C4 RS bijection, explicit inverse, |class| = f^lambda', c4)
    report('C6 interval restriction descends', c6)
    report('C6 non-interval counterexample found', 'C6-non-interval' in counter, str(counter.get('C6-non-interval')))
    report('C7 reversal-complement descends', c7)
    report('C7 plain reversal counterexample found', 'C7-reversal' in counter, str(counter.get('C7-reversal')))
    report('C8 column reading congruent to tableau', c8)
    report('C9 class count = series coefficient', c9, str(counter.get('C9', '')))
    report('C10 two-letter embedding in N^2 x bicyclic', c10)
    report('C11 standardisation descends, Q(w)=Q(std w)', c11)

    # C3 Greene
    c3 = True
    nw = 0
    for n in (1, 2, 3):
        for m in range(0, 10):
            for w in itertools.product(range(1, n + 1), repeat=m):
                nw += 1
                lam = shape(P(w))
                con = conjugate(lam)
                for k in range(1, len(lam) + 1):
                    if greene(w, k, False) != sum(lam[:k]):
                        c3 = False
                for k in range(1, len(con) + 1):
                    if greene(w, k, True) != sum(con[:k]):
                        c3 = False
    report('C3 Greene invariants', c3, f'({nw} words)')

    # C5, C7 standard: Q(s) = P(s^-1); P(rev s) = transpose P(s)
    c5 = c7s = True
    for n in range(0, 9):
        for s in itertools.permutations(range(1, n + 1)):
            t, q = PQ(s)
            if key(q) != key(P(inv(s))):
                c5 = False
            # transpose: column j of t (bottom-up) becomes row j
            tr = [[t[r][j] for r in range(len(t)) if len(t[r]) > j] for j in range(len(t[0]))] if t else []
            if key(P(tuple(reversed(s)))) != key(tr):
                c7s = False
    report('C5 Q(s) = P(s^-1), S_n n<=8', c5)
    report('C7 P(rev s) = transpose P(s), S_n n<=8', c7s)
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
