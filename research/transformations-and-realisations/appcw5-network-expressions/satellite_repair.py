"""Repair of the G_x consensus test (p. 247) so that it also enforces (P2).

Under (P3), left(u_{t+1}) - left(u_t) = |u_t|, so (P2) says every wagon of a train except
the last has length in [pmin, pmax]. Repaired test: keep in G_x only the wagon edges i -> j
with j - i in [pmin, pmax]; x is a consensus model iff some chain of q - 1 such wagons,
joined by gap edges, ends at a left node that starts some wagon (of any length).
Compared with the brute-force definition from satellite.py on the same instance family.
Run (from this directory): python3 satellite_repair.py > satellite_repair.out
"""
from functools import lru_cache
from itertools import product
import satellite as S


def repaired(W, q, pmin, pmax):
    starts = {i for i, _ in W}
    short = [(i, j) for i, j in W if pmin <= j - i <= pmax]
    nxt = {}
    for i, j in short:
        nxt.setdefault(i, []).append(j)

    @lru_cache(None)
    def chain(i):  # max number of window-length wagons in a tandem chain starting at left end i
        return max([1 + chain(j) for j in nxt.get(i, []) if j in starts], default=0)

    return any(chain(i) >= q - 1 for i in starts)


cases = bad = 0
for n in range(1, 10):
    for w in map("".join, product("ab", repeat=n)):
        for k in (1, 2, 3):
            for x in map("".join, product("ab", repeat=k)):
                for d in (0, 1):
                    W = S.wagons(w, x, d)
                    for q in (2, 3):
                        for pmin, pmax in ((1, 2), (2, 3), (k, k), (1, 4)):
                            if not (pmin <= k <= pmax):
                                continue
                            cases += 1
                            if repaired(W, q, pmin, pmax) != bool(S.brute_trains(W, q, pmin, pmax, consensus=True)):
                                bad += 1
print("instances:", cases, "repaired G_x test vs (P1)+(P2)+(P3): disagreements", bad)
