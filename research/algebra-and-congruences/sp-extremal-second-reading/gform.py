"""Part C: the closed form of g, now with a proof (see LOG.md). Checks the finite
exchange inequalities the proof uses and compares the recursion with the closed form
to N = 1000 (exact integers), and g(N) <= 4^(N/3) with equality iff 3 | N."""
from sp2 import g_table
f = lambda c: (c + 1) ** 2 // 4  # best pair value at cost c = r + s
# f(c) = max_{r+s=c, s>=1} (r+1)s
for c in range(1, 60):
    assert f(c) == max((r + 1) * (c - r) for r in range(c)), c
# exchanges
assert all(f(c) < f(3) * f(c - 3) for c in range(6, 2000))
assert all(f(c + 1) > f(c) for c in range(1, 2000))
assert [f(2) * f(2) < f(4), f(2) * f(3) < f(5), f(2) * f(4) < f(3) ** 2, f(2) * f(5) < f(3) * f(4)] == [True] * 4
assert f(4) ** 2 == f(3) * f(5) and f(4) * f(5) < f(3) ** 3 and f(5) ** 2 < f(3) ** 2 * f(4) and f(4) ** 3 < f(3) ** 4
print("f(1..8) =", [f(c) for c in range(1, 9)], "; exchange inequalities hold")
N = 1000
g = g_table(N)
def closed(n):
    if n < 3: return [1, 1, 2][n]
    k, m = divmod(n, 3)
    return [4 ** k, 6 * 4 ** (k - 1), 9 * 4 ** (k - 1)][m]
bad = [n for n in range(N + 1) if g[n] != closed(n)]
print("g vs closed form, N = 0..%d: mismatches %s" % (N, bad))
# g(N) <= 4^(N/3) <=> g(N)^3 <= 4^N, equality iff 3 | N
print("g^3 <= 4^N for all N<=1000:", all(g[n] ** 3 <= 4 ** n for n in range(N + 1)),
      "; equality exactly at multiples of 3:", [n for n in range(31) if g[n] ** 3 == 4 ** n])
print("g(1..15) =", g[1:16])
