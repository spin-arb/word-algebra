"""Check st(y) = (n+1) + #{left-special factors of y that are not prefixes of y}
and the S(y) <= 2n-1 bound (n >= 2) exhaustively; all words over k letters."""
from itertools import product
from idx import *
tot = bad = bad2 = 0
for k, N in ((2, 14), (3, 9), (4, 7)):
    for n in range(1, N + 1):
        for t in product("abcd"[:k], repeat=n):
            y = "".join(t)
            if y[0] != "a": continue
            F = factors(y)
            pref = {y[:j] for j in range(n + 1)}
            ls = {u for u in F if len({a for a in "abcd"[:k] if a + u in F}) >= 2}
            tot += 1
            if sa_online(y)["states"] != n + 1 + len(ls - pref): bad += 1; print("LS FAIL", y)
            if n >= 2 and stree_by_compaction(y)["nodes"] > 2 * n - 1: bad2 += 1; print("S FAIL", y)
print(f"words={tot} st-formula failures={bad} S<=2n-1 failures={bad2}")
