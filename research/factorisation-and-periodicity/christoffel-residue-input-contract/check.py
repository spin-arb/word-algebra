"""Frozen independent T1/T2/phase checks; no imported project checker."""
from math import gcd


def word(n, h):
    return bytes(((j + 1) * h // n - j * h // n) for j in range(n))


def rho(root, i):
    n = len(root)
    for p in range(1, n + 1):
        if all(root[(i - p + j) % n] == root[(i + j) % n] for j in range(p)):
            return p
    raise AssertionError("period n must supply a square")


classes = phases = cuts = mutant_failures = 0
for n in range(2, 61):
    for h in range(1, n):
        if gcd(n, h) != 1:
            continue
        classes += 1
        w = word(n, h)
        q = pow(h, -1, n)
        critical = {0, n - q}
        assert {i for i in range(n) if rho(w, i) == n} == critical
        assert w[n-q:] + w[:n-q] == bytes([1]) + w[1:-1] + bytes([0])
        for p in range(1, n):
            left = sum(w[j % n] for j in range(-p, 0))
            right = sum(w[j % n] for j in range(p))
            assert left == (p*h+n-1)//n and right == p*h//n
            assert left == right + 1
        for a in range(n):
            phases += 1
            r = w[a:] + w[:a]
            actual = {i for i in range(n) if rho(r, i) == n}
            cuts += n
            assert actual == {(-a) % n, (n-q-a) % n}
            if actual != critical:
                mutant_failures += 1

n, h, a = 8, 3, 2
w = word(n, h)
u = bytes(w[j % n] for j in range(a, a+16))
t = bytes([1,1,0]) + u + bytes([1,1,1]) + u + bytes([0])
x, y = 3, 22
assert t[x:x+16] == t[y:y+16] == u
q = pow(h, -1, n)
anchors = [j for j in range(1, 16) if (a+j) % n in {0, n-q}]
left = 0
while x-left > 0 and y-left > 0 and t[x-left-1] == t[y-left-1]:
    left += 1
right = 0
while y+right < len(t) and t[x+right] == t[y+right]:
    right += 1
assert left == 0 and right == 16
print(f"classes={classes}; phases={phases}; cuts={cuts}; failures=0")
print(f"wrong-unshifted-phase mutant rejected in {mutant_failures} phases")
print(f"w={''.join(map(str,w))}; q={q}; rho={[rho(w,i) for i in range(n)]}")
print(f"u={''.join(map(str,u))}; T={''.join(map(str,t))}")
print(f"copies=[{x},{x+16}),[{y},{y+16}); relative anchors={anchors}")
print(f"anchor pairs={[(x+j,y+j) for j in anchors]}; left={left}; right={right}")
