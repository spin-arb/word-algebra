"""K6, added after the frozen run (not frozen in advance; labelled as such in LOG.md).
Order rule of standard pairs (synthesis ab2bff, Corollary C): for every standard pair (x, y) != (0, 1)
with |x| + |y| <= N, (i) xy = z01 and yx = z10 with z = xy ^ yx; (ii) z = z_{h,m} with h = |z|_1 + 1,
m = |x| + |y|; (iii) |x| = h^-1 mod m. Also (iv) for every central z_{h,m} with k = h^-1 mod m in
[2, m-2]: z[:k] z[:m-k] = z01 and z[:m-k] z[:k] = z10. Run: python3 -I check2.py > check2.out"""
from math import gcd
N = 400
def zhm(h, m):
    return "".join(str(((n + 1) * h) // m - (n * h) // m) for n in range(1, m - 1))
fail = {"i": 0, "ii": 0, "iii": 0, "iv": 0}; seen = 0
stack = [("0", "1")]
while stack:
    x, y = stack.pop()
    for nx in ((x, x + y), (y + x, y)):
        if len(nx[0]) + len(nx[1]) <= N: stack.append(nx)
    if (x, y) == ("0", "1"): continue
    seen += 1; m = len(x) + len(y); z = (x + y)[:m - 2]
    if not (x + y == z + "01" and y + x == z + "10"): fail["i"] += 1
    h = z.count("1") + 1
    if z != zhm(h, m): fail["ii"] += 1
    if len(x) != pow(h, -1, m): fail["iii"] += 1
cent = 0
for m in range(4, N + 1):
    for h in range(1, m):
        if gcd(h, m) != 1: continue
        k = pow(h, -1, m)
        if not 2 <= k <= m - 2: continue
        z = zhm(h, m); cent += 1
        if not (z[:k] + z[:m - k] == z + "01" and z[:m - k] + z[:k] == z + "10"): fail["iv"] += 1
print("standard pairs checked", seen, "central words checked", cent, "failures", fail)
