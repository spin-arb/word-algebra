"""R1 on the cheaper families found by search2.py / comm2.py: exact agreement lengths."""
import itertools, math
from hd0l import depth_ok, build, agreement_length, coprime
FAM3 = [(1, "", "ab"), (2, "a", "a"), (3, "ab", "ab"), (2, "b", "b"), (1, "ab", "")]   # profile (2,2,1)
FAM2 = [(1, "", "a"), (2, "b", "b"), (1, "a", "")]                                    # profile (2,1)
for name, fam, d in [("FAM2", FAM2, 2), ("FAM3", FAM3, 3)]:
    assert depth_ok(fam, d)
    cnt = bad = 0; best = {}
    for p in itertools.product(range(1, 41), repeat=d):
        if not coprime(p) or math.prod(p) > 5000: continue
        alph, alpha, g1, g2, w = build(fam, p)
        N = agreement_length(alpha, alpha, g1, g2, w, math.prod(p) + 2)
        cnt += 1; bad += N != math.prod(p) - 1
        n = len(alph)
        if n not in best or N > best[n][0]: best[n] = (N, p)
    print(f"{name}: depth {d} ok; instances {cnt}; mismatches {bad}")
    m = -1
    for n in sorted(best):
        if best[n][0] > m and n <= 40:
            m = best[n][0]; print(f"  n={n}\tN={best[n][0]}\tp={best[n][1]}\t2n={2*n}")
