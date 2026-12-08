"""H1-H5 runs. Usage: python3 run_rational.py > runs/rational.txt"""
import sys, time
from itertools import combinations, product
from collections import defaultdict
from ratsys import *

t0 = time.time()
AB = "ab"
W = list(words(AB, 1, 8))

def bases(n, total):
    for c in combinations(W, n):
        if sum(map(len, c)) <= total and is_base(list(c)):
            yield list(c)

def accepted_upto(aut, L):
    fwd = defaultdict(list)
    for e in aut.edges: fwd[e[0]].append(e)
    out = set()
    st = [(aut.initial, (), ())]
    while st:
        p, u, v = st.pop()
        if p in aut.finals and u and v: out.add((u, v))
        for _, (a, b), q in fwd[p]:
            if len(u)+len(a) <= L and len(v)+len(b) <= L:
                st.append((q, u+a, v+b))
    return out

def brute_kernel(X, L):
    by = defaultdict(list)
    n = len(X)
    for k in range(1, L+1):
        for w in product(range(n), repeat=k):
            by["".join(X[i] for i in w)].append(w)
    return {(u, v) for g in by.values() for u in g for v in g}

# ---- H3 on F1
F1 = list(bases(2, 8)) + list(bases(3, 8))
bad = 0
for X in F1:
    aut = kernel_automaton(X)
    if accepted_upto(aut, 6) != brute_kernel(X, 6):
        bad += 1; print("H3 FAIL", X)
print(f"H3: {len(F1)} bases in F1, kernel automaton = brute force up to length 6 on {len(F1)-bad}; failures {bad}")

# ---- H1/H2 cross-check: for each X in F1 and each assignment of the unknowns to words of
# length <= 2 (target alphabet ab), potentials, the finite subsystem R0, the independent
# re-check, and brute force on pairs up to length 6 must agree where they can.
W2 = list(words(AB, 1, 2))
stats = defaultdict(int)
for X in F1:
    aut = kernel_automaton(X)
    R0 = finite_subsystem(aut)
    assert all(accepts(aut, p) for p in R0)
    stats["R0max"] = max(stats["R0max"], len(R0))
    stats["edges+states_max"] = max(stats["edges+states_max"], len(aut.edges)+len(aut.states()))
    K6 = brute_kernel(X, 6)
    for img in product(W2, repeat=len(X)):
        sig = dict(enumerate(img))
        ok, r = potentials(aut, sig)
        okR0 = all(solves_pair(sig, p) for p in R0)
        okB = all(solves_pair(sig, p) for p in K6)
        stats["cases"] += 1
        if ok:
            assert check_potentials(aut, sig, r)
            assert okR0 and okB, (X, img)
            stats["solutions"] += 1
        else:
            assert accepts(aut, r) and not solves_pair(sig, r)
            assert not okR0, (X, img)
            stats["nonsolutions"] += 1
            if okB: stats["nonsol_missed_by_brute6"] += 1
print("H1/H2:", dict(stats))

# ---- H2 sanity on Problem 13.2.1 shape in groups: x^i=y^i, i in {k+jm}
print(f"elapsed {time.time()-t0:.1f}s")
