"""Independent rerun of the hull-rank-chain exact minimum: every set of 6 distinct binary words with
total length <= LIM (word lengths unrestricted except by LIM) tested for r < r_u < r_w < r_f < 6 with
rewrite.py (own implementation), hits confirmed with the factorisation-union oracle (indep.py)."""
import sys
from itertools import product
from rewrite import hull
import indep as I
LIM = int(sys.argv[1])
W = sorted(("".join(p) for n in range(1, LIM) for p in product("ab", repeat=n)), key=lambda w: (len(w), w))
count = hits = 0
def test(X):
    global hits
    if I.is_code(X): return
    if len(hull(X, "free")[0]) != 5: return
    if len(hull(X, "omega")[0]) != 4: return
    if len(hull(X, "ru")[0]) != 3: return
    if I.comb_rank(X) != 2: return
    assert I.ranks(X) == (2, 3, 4, 5, 6), X
    hits += 1; print("HIT", X, flush=True)
def rec(i0, chosen, lg):
    global count
    k = len(chosen)
    if k == 6:
        count += 1; test(chosen); return
    for i in range(i0, len(W)):
        w = W[i]
        if lg + len(w) * (6 - k) > LIM: break   # remaining words are at least this long
        rec(i + 1, chosen + [w], lg + len(w))
rec(0, [], 0)
print("LIM", LIM, "sets", count, "hits", hits)
