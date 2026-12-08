"""recheck.py: rule R5 (i). For each formula, 200 subtrees drawn (random.seed(1)) from those recorded
with at most 5000 nodes; naive.c (NAIVE env, default /tmp/naive) must reproduce count and longest length."""
import gzip, os, random, subprocess, sys
NAIVE = os.environ.get("NAIVE", "/tmp/naive")
bad = 0
for F in ("ab.bcbac", "ab.cbcac"):
    rows = [l.split() for l in gzip.open(f"runs/sub-{F}.txt.gz", "rt")]
    pool = [r for r in rows if int(r[4]) <= 5000]
    random.seed(1)
    sample = random.sample(pool, 200)
    for r in sample:
        out = subprocess.run([NAIVE, F, "prefix", r[2]], capture_output=True, text=True).stdout.split()
        if out[2] != r[4] or out[3] != r[5]:
            bad += 1; print("MISMATCH", F, r[2], r[4], r[5], out)
    print(F, "pool", len(pool), "sampled", len(sample), "nodes", sum(int(r[4]) for r in sample), "mismatches so far", bad, flush=True)
print("R5(i) mismatches", bad)
