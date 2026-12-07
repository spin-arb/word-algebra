"""Definitional avoidance check of the longest survivors of the capped searches (lower bounds)."""
import re
from crosscheck import has
lines = []
for f, mode, k, n, p in [("sesq_3_3", "sesq", 3, 3, None), ("zimin_3_3", "zimin", 3, 3, None),
                         ("shirshov-bi_2_3_4", "shirshov-bi", 2, 3, 4), ("sesq_2_4", "sesq", 2, 4, None)]:
    w = re.search(r"witness=(\w+)", open(f"runs/{f}.txt").read())[1]
    lines.append(f"{f} |w|={len(w)} avoids={not has(mode, w, n, p)}")
    print(lines[-1], flush=True)
open("witness_check2.out", "w").write("\n".join(lines) + "\n")
