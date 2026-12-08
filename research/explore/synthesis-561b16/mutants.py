"""Mutation checks: each check must reject a deliberately wrong variant."""
import io, contextlib
import r1_evac, r2_duval, r3_sturmian

def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()):
        return f(*a)

results = []
# M1: evacuation without the reversal of labels (cell vacated at step k gets k)
orig = r1_evac.evac
def evac_bad(t):
    m = sum(r1_evac.shape(t)); out = [[None] * L for L in r1_evac.shape(t)]; cur = t
    for k in range(1, m + 1):
        cur, (r, c) = r1_evac.slide_out(cur); out[r][c] = k
    return out
r1_evac.evac = evac_bad
results.append(("M1 evac without label reversal", quiet(r1_evac.main, 6, 3, 5) > 0))
r1_evac.evac = orig
# M2: Duval hypothesis weakened to unbordered factors of length <= n + 1
orig2 = r2_duval.ok_end
r2_duval.ok_end = lambda w, n: orig2(w, n + 1)
results.append(("M2 Duval hypothesis weakened", quiet(r2_duval.main, 9) > 0))
r2_duval.ok_end = orig2
# M3: predict S(n) from bispecial length n instead of n - 1
orig3 = r3_sturmian.analyse
def analyse_bad(w, nmax):
    S, B, bad = orig3(w, nmax)
    return S, {b + 1 for b in B}, bad
r3_sturmian.analyse = analyse_bad
r3_sturmian.CASES = [(n, d, 40, 4000) for (n, d, _, _) in r3_sturmian.CASES]
results.append(("M3 bispecial offset shifted", quiet(r3_sturmian.main) > 0))
for name, caught in results:
    print(f"{name}: {'caught' if caught else 'NOT CAUGHT'}")
