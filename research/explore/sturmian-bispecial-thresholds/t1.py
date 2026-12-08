"""T1 (LOG.md): external minimal central squares versus bispecial lengths."""
import sys, time
from fractions import Fraction as F
import sbt
JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 600
SHIFTS = range(0, 41)
for name, ds in sbt.SLOPES:
    t = time.time()
    x = sbt.standard(ds, sbt.L + 100)
    Lg = sbt.Lang(x[:30000])
    B = [n for n in range(JMAX + 2) if Lg.bispecial(n)]
    sat = all(Lg.saturated(n) for n in range(JMAX + 3))
    rows = {}
    for m in SHIFTS:
        y = x[m:m + sbt.L]
        ext = []
        undet = None
        for j in range(JMAX):
            p, internal = sbt.central(y, j, F(2), pmax=len(y))
            if p == "unknown" or p is None:
                undet = j; break
            if not internal:
                ext.append((j, p))
        rows[m] = (ext, undet)
    e0 = rows[0][0]
    g1a = [j for j, p in e0] == [b for b in B if b < JMAX] and all(p == j + 2 for j, p in e0)
    print(f"== {name}: saturated={sat} B<= {JMAX+1}: {B}")
    print(f"   m=0 external (j, rho2): {e0}")
    print(f"   G1a (external iff j in B, rho2 = j+2): {'PASS' if g1a else 'FAIL'}")
    for m in list(SHIFTS)[1:]:
        ext, undet = rows[m]
        print(f"   m={m:2d} external: {ext}" + (f" undetermined from j={undet}" if undet is not None else ""))
    print(f"   [{time.time()-t:.1f}s]", flush=True)
