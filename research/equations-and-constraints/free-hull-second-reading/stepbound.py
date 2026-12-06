"""Longest flattening sequence over all choices vs the bound Lg(X) - Card Alph(X) (free-hull record),
on the frozen binary range; reports how often the bound is attained."""
from functools import lru_cache
from itertools import combinations, product
from graph import steps, frozen
import indep as I
@lru_cache(None)
def longest(S): return max((1 + longest(T) for T in steps(S)), default=0)
viol = att = n = 0
for X in frozen:
    if I.is_code(X): continue
    n += 1; S = frozenset(X)
    b = sum(map(len, X)) - len(set("".join(X)))
    L = longest(S); viol += L > b; att += L == b
print("noncodes", n, "longest-path violations", viol, "bound attained", att)
