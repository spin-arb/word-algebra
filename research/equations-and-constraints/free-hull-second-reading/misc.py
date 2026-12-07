"""Independent checks of the remaining finite statements in the four records (indep.py oracle only)."""
from itertools import combinations, product
import indep as I
H = lambda X, m: I.oracle_hull(X, m)
def R(X): return I.ranks(X)
def rz(X): return len(H(X, "zeta"))
out = []
# hull-rank-chain: rank vectors of the single-gap examples and incomparability
for X, v in ((["a","ba","bb"],(2,3,3,3,3)),(["a","ab","abb"],(2,2,3,3,3)),(["a","ab","bb"],(2,2,2,3,3)),(["a","aa"],(1,1,1,1,2))):
    out.append(("rank vector", X, R(X), R(X) == v))
out.append(("r_zeta < r_u", ["a","ba","bb"], rz(["a","ba","bb"]), len(H(["a","ba","bb"],"ru"))))
out.append(("r_zeta > r_u", ["a","ab","abb"], rz(["a","ab","abb"]), len(H(["a","ab","abb"],"ru"))))
# the four fully strict examples: hull bases as tabulated
for X in (["a","aa","aba","abb","baba","babb"], ["a","aa","aba","abb","bbba","bbbb"]):
    out.append(("strict", X, R(X), H(X,"free"), H(X,"omega"), H(X,"ru")))
# acow Thm 6.3.4 sharpness: shortest binary code with neither X nor X~ an omega-code, all 4-sets Lg <= 9
W = ["".join(p) for n in range(1, 7) for p in product("ab", repeat=n)]
best = None
for X in combinations(W, 4):
    lg = sum(map(len, X))
    if lg > 9: continue
    if I.is_code(X) and not I.is_omega(X) and not I.is_omega([x[::-1] for x in X]):
        best = min(best or (99,), (lg, X))
        if lg <= 9: out.append(("thm634 case", X, lg, H(X, "zeta")))
out.append(("thm634 least", best))
# Card 2 boundary: r_u = r_w = r_f on every binary pair of words of length <= 5
W5 = ["".join(p) for n in range(1, 6) for p in product("ab", repeat=n)]
badpairs = [X for X in combinations(W5, 2) if len({len(H(X,m)) for m in ("ru","omega","free")}) != 1]
out.append(("card-2 pairs with unequal hull ranks", len(badpairs), badpairs[:3]))
# 'X ⊆ z*: every hull is {rho}' boundary wording
for X in (["aa"], ["aa","aaaa"], ["abab","ababab"]):
    out.append(("power set", X, {m: H(X, m) for m in ("free","omega","zeta","ru")}))
# free-hull record: monotonicity counterexample, conjugacy triples
out.append(("non-monotone", R(["a","abb","ba"])[3], R(["a","abb","ba","aa","bab","bbb"])[3]))
for u, v, k in (("a","b",2),("ab","a",1),("aa","aa",1),("","ab",3),("ab","aab",0)):
    X = [w for w in (u+v, v+u, (u+v)*k+u) if w]
    out.append(("conjugacy", (u, v, k), H(X, "free")))
for o in out: print(*o)
