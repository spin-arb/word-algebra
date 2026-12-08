"""S6: Problem 6.4.2. For elementary X over A with Card X < Card A, search a word w
(|w| <= W) with X u {w} elementary; also record whether some letter erasure pi_c keeps
X elementary of the same cardinality (the proof route of the record).
Usage: python3 max_elementary.py A card Lmax W"""
import sys, time
from itertools import product
import lib

A, card, Lmax, W = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
t0 = time.time()
ws = ["".join(p) for n in range(1, W + 1) for p in product(A, repeat=n)]
n = fails = noerase = full = 0
hist = {}
for L in range(card, Lmax + 1):
    for X in lib.sets_by_total_length(A, card, L):
        if not lib.is_elementary(X):
            continue
        n += 1
        full += lib.alph(X) == frozenset(A)
        found = None
        for w in ws:
            if w in X:
                continue
            if lib.is_elementary(X | {w}):
                found = w
                break
        if found is None:
            fails += 1
            print("NO EXTENSION up to", W, sorted(X))
        else:
            hist[len(found)] = hist.get(len(found), 0) + 1
        ok = False
        for c in lib.alph(X):
            P = frozenset(x.replace(c, "") for x in X)
            if "" not in P and len(P) == len(X) and lib.is_elementary(P):
                ok = True
                break
        if lib.alph(X) != frozenset(A):
            ok = True
        if not ok:
            noerase += 1
            if noerase <= 5:
                print("no rank-preserving erasure:", sorted(X), "extension", found)
print("elementary sets", n, "with full alphabet", full, "shortest extension length histogram", hist)
print(f"S6 A={A} card={card} Lmax={Lmax} W={W} no_extension={fails} no_erasure={noerase} time={time.time()-t0:.1f}s")
