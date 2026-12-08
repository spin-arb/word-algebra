"""Follow-up checks after check.py run 1 (LOG.md): R3 failure witness at N = 1, extremal families for R5,
order-reversal invariance, and k >= 4 construction. Run: python3 -I extra.py > extra.out"""
import itertools
import importlib.util
import sys
import os

spec = importlib.util.spec_from_file_location("chk", os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_lib.py"))
chk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chk)
r_formula, materialise, bwt, runs, chc = chk.r_formula, chk.materialise, chk.bwt, chk.runs, chk.chc

# (a) smallest R3 failure at N = 1 (shortest u, p, standard order first)
found = None
for ul in range(1, 5):
    for pl in range(0, 3):
        for alpha in ("abc",):
            for u in map("".join, itertools.product(alpha, repeat=ul)):
                for p in map("".join, itertools.product(alpha, repeat=pl)):
                    for z in alpha:
                        order = alpha
                        S = set(u + p + z)
                        mn, mx = min(S), max(S)
                        pred = chc("".join(c for c in u if c > mn)) + chc("".join(c for c in u if c < mx))
                        r1, r2, r3 = (r_formula(u * N + p, z, order) for N in (1, 2, 3))
                        if r2 - r1 != pred and found is None:
                            found = (u, p, z, order, r1, r2, r3, pred,
                                     runs(bwt(materialise(u + p, z), order)), runs(bwt(materialise(u * 2 + p, z), order)))
print("(a) first R3 failure at N=1 (u, p, z, order, r(N=1), r(N=2), r(N=3), predicted increment, naive r N=1, naive r N=2):", found)

# (b) R5 extremal families, k = 3, standard order a<b<c, seed c; compare with floor(4(m+1)/3)
def fam3(m):
    q, s = divmod(m, 3)
    if s == 2:
        return "bac" * q + "ba"
    if s == 0:
        return "a" + "bac" * (q - 1) + "ba" if q >= 1 else ""
    return "a" + "bac" * (q - 1) + "bab" if q >= 1 else "a"
bad = 0
for m in range(0, 301):
    d = fam3(m)
    assert len(d) == m, (m, d)
    r = r_formula(d, "c", "abc")
    if r != (4 * (m + 1)) // 3:
        bad += 1
        print("  fam3 mismatch", m, d, r)
    if m <= 14:
        assert runs(bwt(materialise(d, "c"), "abc")) == r
print("(b) k=3 family r = floor(4(m+1)/3) for m = 0..300 (naive BWT for m <= 14): mismatches", bad)

# (c) k >= 4 family: delta = alternating word over two middle letters of length m-1, then min letter, seed max letter: r = 2m
bad = 0
for k in range(4, 8):
    alpha = "abcdefg"[:k]
    for m in range(1, 200):
        d = ("bc" * m)[: m - 1] + "a"
        r = r_formula(d, alpha[-1], alpha)
        if r != 2 * m:
            bad += 1
        if m <= 8 and k == 4:
            assert runs(bwt(materialise(d, alpha[-1]), alpha)) == r
print("(c) k=4..7 family r = 2m for m = 1..199 (naive for k=4, m <= 8): mismatches", bad)

# (d) order reversal invariance r_<(delta,z) = r_>(delta,z), exhaustive formula + naive on small
bad = cnt = 0
for alpha, mmax in (("abc", 8), ("abcd", 6)):
    for m in range(0, mmax + 1):
        for d in map("".join, itertools.product(alpha, repeat=m)):
            for z in alpha:
                for order in map("".join, itertools.permutations(alpha)):
                    cnt += 1
                    if r_formula(d, z, order) != r_formula(d, z, order[::-1]):
                        bad += 1
print("(d) order-reversal invariance:", cnt, "cases, failures", bad)

# (e) k=3 max r over all delta of length m, exhaustive by formula for m <= 13 (all 6 orders, all seeds)
for m in range(10, 14):
    best = max(r_formula("".join(t), z, o) for t in itertools.product("abc", repeat=m) for z in "abc"
               for o in ("abc", "acb", "bac"))
    print(f"(e) k=3 m={m}: max r over all delta, seeds, orders = {best}; floor(4(m+1)/3) = {4*(m+1)//3}")
