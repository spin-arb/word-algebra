"""s6: the Devolder (1993) conjecture quoted in the Notes (acow p. 201), read here as:
a three-element code X such that w^n in X* (n >= 1) implies w in X* has no purely periodic
right-infinite word p^omega with two X-factorisations.

Reduction used (independently-proved in LOG.md): for a 3-element code X that is not an
omega-code, p^omega has two X-factorisations iff the unique word theta of Prop. 6.3.15 is
purely periodic. For every such X in the domain we search an impurity witness w^n in X*,
w not in X*, first among conjugates of powers q^j of the primitive period q of theta
(j <= 4, n <= 8), then by brute force over all w with |w| <= 10, n <= 6.
Usage: python3 devolder.py ALPHABET MAXTOTAL
"""
import sys
from codes import *
from sweep_gen import gen_sets

A, MAXT = sys.argv[1], int(sys.argv[2])
stats = dict(codes=0, nonomega=0, theta_purely_periodic=0, witness_conjugate=0, witness_brute=0, none_found=0)
cands = []

def witness(X, cand_ws, nmax):
    for w in cand_ws:
        if in_star(w, X):
            continue
        for n in range(2, nmax + 1):
            if in_star(w * n, X):
                return (w, n)
    return None

for X in gen_sets(A, 3, MAXT):
    if not is_code(X):
        continue
    stats["codes"] += 1
    if is_omega_code(X):
        continue
    stats["nonomega"] += 1
    k, wd = ambiguous_infinite_words(X)
    assert k == "one"
    u, q = normalise_up(*wd)
    if u:
        # cross-check of the reduction: no p^omega, |p| <= 8, has two factorisations
        if any(periodic_factorisations_ge2(p, X) for p in all_words(A, 8)):
            stats["reduction_fail"] = stats.get("reduction_fail", 0) + 1
        continue
    if not periodic_factorisations_ge2(q, X):
        stats["reduction_fail"] = stats.get("reduction_fail", 0) + 1
    stats["theta_purely_periodic"] += 1
    conj = []
    for j in range(1, 5):
        Q = q * j
        conj += [Q[i:] + Q[:i] for i in range(len(Q))]
    wt = witness(X, conj, 8)
    if wt:
        stats["witness_conjugate"] += 1
        continue
    wt = witness(X, all_words(A, 10), 6)
    if wt:
        stats["witness_brute"] += 1
        continue
    stats["none_found"] += 1
    cands.append((X, q))
print("alphabet %s, Card 3, total <= %d: %s" % (A, MAXT, stats))
print("codes with theta purely periodic and no impurity witness found:", cands[:10])
