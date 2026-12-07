"""H3 sharpened: on A_C(y) the Prop. 2.6.3 traversal for a factor with k
occurrences explores at most 2k - 2 edges (argument in the operator record);
on A(y) one occurrence can cost |y| - 1 edges. Exhaustive over all words up to
renaming, K letters, lengths 1..N."""
import sys
from collections import Counter
from ops import SA, Compact, sa_out, list_positions, occurrences, normal_forms

K, N = int(sys.argv[1]), int(sys.argv[2])
over = 0
attained = Counter()
worstA = {}
for n in range(1, N + 1):
    for y in normal_forms(K, n):
        sa = SA(y); C = Compact(sa); outA = sa_out(sa)
        for x, L in occurrences(y).items():
            k = len(L)
            q, w = C.end(x)
            _, c = list_positions(C.out, C.terminal, q, n, len(x) + len(w))
            if c > 2 * k - 2:
                over += 1
            if c == 2 * k - 2 and k >= 2:
                attained[n] += 1
            _, cA = list_positions(outA, sa.terminal, sa.run(x), n, len(x))
            if k == 1 and cA > worstA.get(n, (-1,))[0]:
                worstA[n] = (cA, y, x)
print(f"K={K} N={N}: queries exceeding 2k-2 on A_C: {over}")
print("queries with k >= 2 attaining 2k-2, by n:", dict(attained))
print("A(y), k = 1: max explored edges by n (edges, y, x):", worstA)
print("RESULT", "no failures" if not over else "failures")
