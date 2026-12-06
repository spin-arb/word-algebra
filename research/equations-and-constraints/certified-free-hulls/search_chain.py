"""Targeted search: binary codes X (Card 5, words of length <= L) with r < r_u < r_omega < r_f = Card(X).
Adding one product of two elements then gives the fully strict chain of acow Problem 6.2.5(b)."""
import sys
from itertools import combinations, product
from hulls import comb_rank, hull, is_code, is_omega_code, check_certificate

L = int(sys.argv[1]) if len(sys.argv) > 1 else 4
W = ["".join(p) for n in range(1, L + 1) for p in product("ab", repeat=n)]
best = None
count = 0
for X in combinations(W, 5):
    X = list(X)
    if not is_code(X) or is_omega_code(X):
        continue
    ro = len(hull(X, "omega")[0])
    if ro >= 5 or ro < 4:
        continue
    ru = len(hull(X, "ru")[0])
    if ru != 3:
        continue
    if comb_rank(X) != 2:
        continue
    count += 1
    lg = sum(map(len, X))
    if best is None or lg < best[0]:
        best = (lg, X)
        print("found", lg, X, flush=True)
print("total", count, "best", best)
