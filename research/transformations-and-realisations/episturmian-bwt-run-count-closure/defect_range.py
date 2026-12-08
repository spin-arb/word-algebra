"""Range of the junction defect D of C1 (formula only; C1 itself is checked against naive BWT in check.py).
Run from the repository root: python3 -I .../defect_range.py > .../defect_range.out
"""
import itertools, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
import importlib.util
_spec = importlib.util.spec_from_file_location("closure_check", os.path.join(HERE, "check.py"))
_mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)
c1_parts = _mod.c1_parts

for k, umax, pmax in ((3, 8, 3), (4, 6, 2), (5, 5, 2)):
    alpha = "abcde"[:k]
    order = alpha
    H = Counter(); split = Counter(); ex = {}
    for nu in range(1, umax + 1):
        for u in itertools.product(alpha, repeat=nu):
            u = "".join(u)
            for npp in range(0, pmax + 1):
                for p in itertools.product(alpha, repeat=npp):
                    p = "".join(p)
                    for z in alpha:
                        T, X, Y, D, m, M = c1_parts(u, p, z, order)
                        dx = ((X[-1] != T[0]) - (X[-1] != X[0])) if X else 0
                        dy = ((T[-1] != Y[0]) - (Y[-1] != Y[0])) if Y else 0
                        H[D] += 1; split[(dx, dy)] += 1
                        ex.setdefault((dx, dy), (u, p, z))
    print(f"k={k} |u|<={umax} |p|<={pmax} letter seeds, standard order: D {dict(sorted(H.items()))}")
    print(f"   (D_X, D_Y) {dict(sorted(split.items()))}")
    print(f"   first examples {dict(sorted(ex.items()))}")
