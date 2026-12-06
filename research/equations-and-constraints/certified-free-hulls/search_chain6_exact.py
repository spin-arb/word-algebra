"""Exactness of the minimum: enumerate EVERY binary set of 6 distinct nonempty words with total
length <= 16 (any word lengths) and test r < r_u < r_omega < r_f < 6.  Expected: none."""
from itertools import product
from hulls import comb_rank, hull, is_code

W = ["".join(p) for n in range(1, 12) for p in product("ab", repeat=n)]
W.sort(key=lambda w: (len(w), w))
import sys
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 16
count = hits = 0


def rec(start, chosen, lg):
    global count, hits
    if len(chosen) == 6:
        count += 1
        X = list(chosen)
        if is_code(X):
            return
        if len(hull(X, "free")[0]) != 5:
            return
        if len(hull(X, "omega")[0]) != 4 or len(hull(X, "ru")[0]) != 3 or comb_rank(X) != 2:
            return
        hits += 1
        print("HIT", X, flush=True)
        return
    need = 6 - len(chosen)
    for i in range(start, len(W)):
        w = W[i]
        # remaining words have length >= len(w)
        if lg + need * len(w) > LIM:
            break
        chosen.append(w)
        rec(i + 1, chosen, lg + len(w))
        chosen.pop()


rec(0, [], 0)
print("sets enumerated", count, "hits", hits)
