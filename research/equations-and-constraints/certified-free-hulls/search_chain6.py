"""Exhaustive: binary sets X of 6 words of length <= 4 with r < r_u < r_omega < r_f < Card(X)
(acow Problem 6.2.5(b)); Card 6 is the least possible (see the law record).  Reports the minimum
total length and all minimisers."""
from itertools import combinations, product
from hulls import comb_rank, hull, is_code, check_certificate

W = ["".join(p) for n in range(1, 5) for p in product("ab", repeat=n)]
res = []
for X in combinations(W, 6):
    X = list(X)
    if is_code(X):
        continue
    Yf = hull(X, "free")[0]
    if len(Yf) != 5:
        continue
    if len(hull(X, "omega")[0]) != 4 or len(hull(X, "ru")[0]) != 3 or comb_rank(X) != 2:
        continue
    res.append((sum(map(len, X)), X))
res.sort()
print("count", len(res))
m = res[0][0] if res else None
print("min total length", m)
for lg, X in res:
    if lg == m:
        print(" ", X, {k: hull(X, k)[0] for k in ("free", "omega", "ru")})
