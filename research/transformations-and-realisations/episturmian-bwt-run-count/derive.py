"""Check the derivation corollary of the law record: r(T) - 2 <= r(D_{x_1} T) <= r(T), T = sigma_delta(z),
D_{x_1} T = sigma_{x_2...x_m}(z) (episturmian-bwt-shells S5). Naive BWT for |delta| <= 8 over 3 letters, <= 6 over 4.
Run: python3 -I derive.py > derive.out"""
import itertools, importlib.util, os
from collections import Counter
spec = importlib.util.spec_from_file_location("chk", os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_lib.py"))
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
dist, fails, n = Counter(), 0, 0
for alpha, mmax in (("abc", 8), ("abcd", 6)):
    for m in range(1, mmax + 1):
        for d in map("".join, itertools.product(alpha, repeat=m)):
            for z in alpha:
                T, D = chk.materialise(d, z), chk.materialise(d[1:], z)
                for o in map("".join, itertools.permutations(alpha)):
                    rT, rD = chk.runs(chk.bwt(T, o)), chk.runs(chk.bwt(D, o))
                    n += 1; dist[rT - rD] += 1
                    fails += not (0 <= rT - rD <= 2)
print("cases", n, "failures", fails, "distribution of r(T) - r(D):", dict(sorted(dist.items())))
