"""Rule 3: independent oracle (indep.py) vs recorded implementations on the extended domain."""
import sys, time
from itertools import combinations, product
sys.path.insert(0, "../certified-free-hulls")
import hulls as H
sys.path.insert(0, "../defect-theorem-free-hull")
import importlib.util
spec = importlib.util.spec_from_file_location("hullA", "../defect-theorem-free-hull/hull.py")
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
import indep as I

def words(alph, L):
    return ["".join(p) for n in range(1, L + 1) for p in product(alph, repeat=n)]

def domain():
    Wb = words("ab", 4)
    for k in range(1, 5):
        yield from combinations(Wb, k)
    Wt = words("abc", 3)
    for k in range(1, 4):
        yield from combinations(Wt, k)

key = lambda w: (len(w), w)
n = bad = 0
t = time.time()
for X in domain():
    X = list(X); n += 1
    for m in ("free", "omega", "zeta", "ru"):
        o = I.oracle_hull(X, m)
        Y, steps = H.hull(X, m)
        ok = H.check_certificate(X, m, steps, Y)[0]
        if sorted(Y, key=key) != o or not ok:
            bad += 1; print("DISAGREE", m, X, o, Y)
        if m == "free":
            Ya = sorted(A.free_hull(X)[0], key=key)
            if Ya != o:
                bad += 1; print("DISAGREE-A", X, o, Ya)
    if I.comb_rank(X) != H.comb_rank(X):
        bad += 1; print("RANK", X)
print("sets", n, "disagreements", bad, "secs", round(time.time() - t))
