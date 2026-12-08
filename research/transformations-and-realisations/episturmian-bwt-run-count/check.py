"""Finite checks for the episturmian BWT run-count hypotheses R1-R5 (LOG.md).
Naive reference: materialise sigma_delta(z) = mu_{x_1} ... mu_{x_m}(z) and sort its rotations
(primitive by episturmian-bwt-shells S1). Orders are strings listing letters smallest first.
Run: python3 -I check.py > check.out
"""
import itertools
import sys
from collections import Counter
from fractions import Fraction


def mu(x, w):
    return "".join(c if c == x else x + c for c in w)


def materialise(delta, z):
    w = z
    for x in reversed(delta):
        w = mu(x, w)
    return w


def bwt(w, order):
    tr = str.maketrans(order, "".join(chr(97 + i) for i in range(len(order))))
    t = w.translate(tr)
    d = t + t
    n = len(t)
    rots = sorted(range(n), key=lambda i: d[i:i + n])
    return "".join(w[i - 1] for i in rots)


def runs(s):
    return 0 if not s else 1 + sum(1 for a, b in zip(s, s[1:]) if a != b)


def ch(v):
    return sum(1 for a, b in zip(v, v[1:]) if a != b)


def chc(v):
    return 0 if not v else ch(v) + (v[-1] != v[0])


def r_formula(delta, z, order):
    """R1: r = runs(Lw z Rw), Lw = x_i with x_i > lo_i ascending, Rw = x_i with x_i < hi_i descending."""
    rk = {c: i for i, c in enumerate(order)}
    W = delta + z
    Lw, Rw = [], []
    lo = hi = rk[z]
    for i in range(len(delta) - 1, -1, -1):  # scan right to left, lo/hi of the suffix after i
        x = rk[delta[i]]
        if x > lo:
            Lw.append(delta[i])
        if x < hi:
            Rw.append(delta[i])
        lo, hi = min(lo, x), max(hi, x)
    Lw.reverse()  # ascending i
    # Rw collected for descending i already
    return runs("".join(Lw) + z + "".join(Rw))


def collapse(delta):
    return "".join(k for k, _ in itertools.groupby(delta))


fails = Counter()
counts = Counter()
maxr = {}

# R1, R2, R5 exhaustive against naive BWT.
for alpha, mmax in (("ab", 12), ("abc", 9), ("abcd", 7)):
    ords = ["".join(p) for p in itertools.permutations(alpha)]
    for m in range(0, mmax + 1):
        for t in itertools.product(alpha, repeat=m):
            delta = "".join(t)
            for z in alpha:
                w = materialise(delta, z)
                for order in ords:
                    r = runs(bwt(w, order))
                    counts["R1"] += 1
                    if r != r_formula(delta, z, order):
                        fails["R1"] += 1
                        if fails["R1"] < 5:
                            print("R1 FAIL", delta, z, order, r, r_formula(delta, z, order))
                    # R2: collapse equal blocks, including a trailing block equal to z
                    cd = collapse(delta)
                    if cd.endswith(z):
                        cd = cd[:-1]
                    counts["R2"] += 1
                    if r_formula(cd, z, order) != r:
                        fails["R2"] += 1
                    if order == alpha:  # R5 for the standard order
                        key = (alpha, m)
                        if r > maxr.get(key, (-1,))[0]:
                            maxr[key] = (r, delta + "." + z)
        print("done", alpha, "m <=", m, dict(counts), dict(fails), file=sys.stderr, flush=True)

print("R1/R2 cases:", dict(counts), "failures:", dict(fails))
print("R5 max r over |delta| = m, letter seed, standard order (S2 bound 2m+1); one witness delta.z:")
for (alpha, m), (r, wit) in sorted(maxr.items()):
    print(f"  k={len(alpha)} m={m}: max r = {r}  (2m+1 = {2*m+1})  witness {wit}")

# R3 periodic increment, formula vs naive (naive while the word stays small).
c3 = Counter()
f3 = Counter()
LIMIT = 60000
for alpha, umax, pmax in (("abc", 6, 2), ("abcd", 5, 1)):
    ords = ["".join(p) for p in itertools.permutations(alpha)]
    for ul in range(1, umax + 1):
        for u in map("".join, itertools.product(alpha, repeat=ul)):
            for pl in range(0, pmax + 1):
                for p in map("".join, itertools.product(alpha, repeat=pl)):
                    for z in alpha:
                        S = set(u + p + z)
                        for order in ords:
                            rk = {c: i for i, c in enumerate(order)}
                            mn = min(S, key=rk.get)
                            mx = max(S, key=rk.get)
                            pred = chc("".join(c for c in u if rk[c] > rk[mn])) + chc("".join(c for c in u if rk[c] < rk[mx]))
                            rs = [r_formula(u * N + p, z, order) for N in range(0, 5)]
                            for N in range(1, 4):
                                c3[N] += 1
                                if rs[N + 1] - rs[N] != pred:
                                    f3[N] += 1
                            # naive spot check of the formula on the materialised word when small
                            w = materialise(u * 2 + p, z)
                            if len(w) <= LIMIT and ul <= 4:
                                c3["naive"] += 1
                                if runs(bwt(w, order)) != rs[2]:
                                    f3["naive"] += 1
print("R3 increment cases by N:", dict(c3), "failures:", dict(f3))

# R4 rates: max g(u) over periodic u with alph(u) = full alphabet, standard order.
for alpha, umax in (("abc", 12), ("abcd", 10), ("abcde", 8)):
    best = {}
    for ul in range(len(alpha), umax + 1):
        bg, bu = Fraction(-1), None
        n_opt = 0
        for u in map("".join, itertools.product(alpha, repeat=ul)):
            if set(u) != set(alpha):
                continue
            g = Fraction(chc(u.replace(alpha[0], "")) + chc(u.replace(alpha[-1], "")), ul)
            if g > bg:
                bg, bu, n_opt = g, u, 1
            elif g == bg:
                n_opt += 1
        best[ul] = (bg, bu, n_opt)
    print(f"R4 k={len(alpha)}: max g(u) by |u| (value, witness, number of maximisers):")
    for ul, (g, u, n) in best.items():
        print(f"  |u|={ul}: {g} = {float(g):.4f}  {u}  ({n})")
