"""Q3 follow-up (not a changed rule): candidate repairs of Problem 8.1.4, binary n <= 16, ternary n <= 10.
R1 (Berstel-Boasson form): some word of period gcd(p,q) agrees with v (and w) off position t.
R2: at least one of v, w has period gcd(p,q).
R3: printed conclusion (v = w, both gcd-periodic) under the stronger length n >= p + q + ... : report the largest
    failing n for each (p, q), compared with 2*max(p,q)."""
import sys
sys.path.insert(0, '.')
from finite import periodic_words
from math import gcd
def hasper(x, r):
    return all(x[i] == x[i + r] for i in range(len(x) - r))
bad1, bad2, maxfail, cnt = [], [], {}, 0
for k, nmax in ((2, 16), (3, 10)):
    L = 'abc'[:k]
    for n in range(2, nmax + 1):
        for p in range(1, n):
            for q in range(1, n):
                if p == q or p + q > n:
                    continue
                g = gcd(p, q)
                Ws = set(periodic_words(k, n, q))
                for v in periodic_words(k, n, p):
                    for t in range(n):
                        for c in L:
                            w = v[:t] + c + v[t + 1:]
                            if w not in Ws:
                                continue
                            cnt += 1
                            # R1: fill position t with some letter giving period g
                            if not any(hasper(v[:t] + d + v[t + 1:], g) for d in L):
                                bad1.append((n, p, q, v, w, t + 1))
                            if not (hasper(v, g) or hasper(w, g)):
                                bad2.append((n, p, q, v, w, t + 1))
                            if v != w:
                                key = (min(p, q), max(p, q))
                                maxfail[key] = max(maxfail.get(key, 0), n)
print('instances', cnt)
print('R1 Berstel-Boasson form failures:', len(bad1), bad1[:3])
print('R2 one of v,w gcd-periodic failures:', len(bad2), bad2[:3])
viol = {k: v for k, v in maxfail.items() if v >= 2 * k[1]}
print('R3 largest failing n per (p<q) (binary/ternary ranges):', sorted(maxfail.items())[:30])
print('R3 any failure with n >= 2*max(p,q)?', viol)
