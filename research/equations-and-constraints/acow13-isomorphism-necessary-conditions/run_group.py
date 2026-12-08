"""H1/H2 in the free group F(a,b) (deviation 1: reduced family).
Non-code three-word bases over {a,b} of total length <= 7; unknowns sent to every triple of
nonempty reduced words of length <= 2 over a, b and their inverses; brute force over kernel
pairs with |u|, |v| <= 4. Usage: python3 run_group.py > runs/group.txt"""
import time
from itertools import combinations, product
from collections import defaultdict
from ratsys import *

t0 = time.time()
W = list(words("ab", 1, 5))
B = [list(c) for c in combinations(W, 3) if sum(map(len, c)) <= 7 and is_base(list(c))]
G2 = [g for n in range(1, 3) for g in ("".join(t) for t in product("abAB", repeat=n)) if mul(g) == g]
def fg(sig, w): return mul(*[sig[i] for i in w])
st = defaultdict(int)
for X in B:
    a = kernel_automaton(X)
    R0 = finite_subsystem(a)
    if all(u == v for u, v in R0):
        st["codes skipped"] += 1; continue
    st["bases"] += 1
    by = defaultdict(list)
    for k in range(1, 5):
        for w in product(range(3), repeat=k):
            by["".join(X[i] for i in w)].append(w)
    K = [(u, v) for g in by.values() for u in g for v in g if u != v]
    acc, order = a.access()
    for img in product(G2, repeat=3):
        sig = dict(enumerate(img))
        h = {p: mul(inv(fg(sig, acc[p][1])), fg(sig, acc[p][0])) for p in order}
        okP = all(mul(inv(fg(sig, b)), h[p], fg(sig, al)) == h[q] for p, (al, b), q in a.edges) and all(h[f] == "" for f in a.finals)
        okR0 = all(fg(sig, u) == fg(sig, v) for u, v in R0)
        okK = all(fg(sig, u) == fg(sig, v) for u, v in K)
        st["cases"] += 1
        st["potential == R0 verdict"] += okP == okR0
        st["potential solution and brute-4 violated"] += okP and not okK
        st["solutions"] += okP
print("H1/H2 in F(a,b):", dict(st))
print(f"elapsed {time.time() - t0:.1f}s")
