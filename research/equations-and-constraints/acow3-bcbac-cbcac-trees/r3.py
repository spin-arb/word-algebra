"""r3.py OUTDIR FORMULA: rule R3. The overall longest avoider and the longest avoiders of 200 randomly
drawn subtrees (seed 0) must avoid FORMULA and each of their one-letter extensions must encounter it,
by check.py's direct definition (independent of ftree*.c)."""
import sys, os, random
from check import encounters
o, F = sys.argv[1], sys.argv[2]
rows = [l.split() for l in open(os.path.join(o, "sub.txt")) if l.split()[3] == "terminated"]
best = max(rows, key=lambda r: int(r[5]))
random.seed(0)
sample = [best] + random.sample(rows, 200)
bad = 0
for r in sample:
    w = r[6]
    if encounters(F, w) or not all(encounters(F, w + c) for c in "012"):
        bad += 1; print("FAIL", r[2], w)
print(F, "R3 words checked", len(sample), "failures", bad, "longest", len(best[6]), best[6])
