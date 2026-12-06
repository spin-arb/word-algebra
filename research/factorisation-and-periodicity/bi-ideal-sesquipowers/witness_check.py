"""Check, with the definitional functions of crosscheck.py, that the longest survivors
reported by thresholds.py avoid their property (the lower-bound half of each threshold)."""
from crosscheck import has
W = [("zimin", 2, 3, None, "aabaabaabbabbabbbbbbaaaaaabb"),
     ("shirshov-bi", 2, 3, 3, "abbabbababbabbaabbabbababbabbaabaababaabbaabbabbababbabbaabb"),
     ("shirshov-bi", 3, 2, 3, "ccbbccaaccbbcc"),
     ("shirshov-bi", 3, 3, 2, "bcbacbcacbacabcbacbcacbabcacbcabcbacbcacbacabacbcacbabcbacbcacbacabcacbcabcbacbcacbacabcb")]
lines = []
for mode, k, n, p, w in W:
    lines.append(f"{mode} k={k} n={n} p={p} |w|={len(w)} avoids={not has(mode, w, n, p)}")
    print(lines[-1], flush=True)
open("witness_check.out", "w").write("\n".join(lines) + "\n")
