"""Corollaries checked on every labelled semigroup of order <= 5 (tables from the second reading's enum2.c):
(M) max sp over monoids of order N equals max_{1<=u<=N} u g(N-u);
(C) every sp maximiser is commutative and is not a monoid for N >= 3;
(H) the lemma sp(H(r,s,alpha)) <= s(floor(r/o)+1), o = order of alpha, on every (r, s, alpha) with r + s <= 9.
Usage: python3 monoids.py TABLEDIR"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify import g, sp_py, is_assoc

G = g(12)
mon_pred = {N: max(u * G[N - u] for u in range(1, N + 1)) for N in range(1, 13)}
ok = True
for N in range(1, 6):
    best_mon = 0; maxis = 0; comm = 0; monmax = 0
    with open(os.path.join(sys.argv[1], f"t{N}.txt")) as f:
        for line in f:
            d = line.strip(); t = [[int(d[i * N + j]) for j in range(N)] for i in range(N)]
            v = sp_py(t)
            ismon = any(all(t[u][x] == x and t[x][u] == x for x in range(N)) for u in range(N))
            if ismon: best_mon = max(best_mon, v)
            if v == G[N]:
                maxis += 1
                comm += all(t[x][y] == t[y][x] for x in range(N) for y in range(N))
                monmax += ismon
    print(f"N={N} max sp over monoids={best_mon} predicted={mon_pred[N]} maximiser tables={maxis} commutative={comm} monoids among them={monmax}")
    ok &= best_mon == mon_pred[N] and comm == maxis and (N < 3 or monmax == 0)
print("monoid maxima predicted N=1..12:", [mon_pred[N] for N in range(1, 13)])

def H(r, s, al):
    n = r + s  # 0..r-1 = a^1..a^r, r + i = alpha-power g^i in Z_s
    def val(x):  # (exponent of a, group element) -> element
        return x
    t = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < r and y < r:
                k = x + y + 2
                t[x][y] = k - 1 if k <= r else r + (al * k) % s
            elif x < r:
                t[x][y] = r + ((al * (x + 1)) + (y - r)) % s
            elif y < r:
                t[x][y] = r + ((x - r) + al * (y + 1)) % s
            else:
                t[x][y] = r + ((x - r) + (y - r)) % s
    return t

from math import gcd
for r in range(0, 8):
    for s in range(1, 10 - r):
        for al in range(s):
            t = H(r, s, al); assert is_assoc(t)
            o = s // gcd(al, s)
            v = sp_py(t); bound = s * (r // o + 1)
            if v > bound or (o == 1 and v != s * (r + 1)) or (o > 1 and v >= s * (r + 1) and r >= 1):
                ok = False; print("H FAIL", r, s, al, v, bound)
print("H lemma checked for r <= 7, r + s <= 9; tight cases:",
      sorted({(r, s, al) for r in range(0, 8) for s in range(1, 10 - r) for al in range(1, s)
              if sp_py(H(r, s, al)) == s * (r // (s // gcd(al, s)) + 1)})[:12], "...")
print("ALL OK" if ok else "FAILURE")
