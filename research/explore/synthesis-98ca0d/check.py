"""Frozen checks K1-K5 and mutants m1-m3 of LOG.md (synthesis 98ca0d).
Brute force from definitions. Run: python3 -I check.py > check.out"""
import itertools, sys
from collections import Counter
from math import gcd

MUT = sys.argv[1] if len(sys.argv) > 1 else None

def christoffel(n, h):
    return "".join("b" if (j * h) % n >= n - h else "a" for j in range(n))

def per_locp(r, i):
    """local period of the bi-infinite r^Z at the cut before index i"""
    p = len(r); W = r * 6; c = 3 * p + i
    return next(q for q in range(1, p + 1) if W[c - q:c] == W[c:c + q])

def square_at(r, i, q):
    p = len(r); W = r * 6; c = 3 * p + i
    return W[c - q:c] == W[c:c + q]

def crit_res(r):
    return [i for i in range(len(r)) if per_locp(r, i) == len(r)]

def periods(u):
    return [q for q in range(1, len(u) + 1) if all(u[j] == u[j + q] for j in range(len(u) - q))]

def is_lower_christoffel(x):
    n = len(x); h = x.count("b")
    return n >= 1 and (n == 1 or gcd(h, n) == 1) and x == christoffel(n, h) if n > 1 else x in ("a", "b")

def prim(r):
    return all(r != r[i:] + r[:i] for i in range(1, len(r)))

fail = Counter(); tot = Counter()
# K1, K2, K3
for n in range(2, 301):
    for h in range(1, n):
        if gcd(h, n) != 1: continue
        w = christoffel(n, h); q = pow(h, -1, n); qq = n - q
        if MUT == "m1": q = q % (n - 1) + 1 if n > 2 else q
        tot["K1"] += 1
        cr = crit_res(w)
        if cr != sorted({0, n - pow(h, -1, n)}): fail["K1"] += 1; print("K1 crit", w, cr)
        for i in range(n):
            if i in (0, n - pow(h, -1, n)): continue
            if not (square_at(w, i, q) or square_at(w, i, n - q)):
                fail["K1"] += 1
                if fail["K1"] < 5: print("K1 sq", n, h, i)
        q = pow(h, -1, n)
        if n >= 3:
            u = w[1:-1]; P = periods(u); tot["K2"] += 1
            if not (q in P and n - q in P and P[0] == min(q, n - q)):
                fail["K2"] += 1; print("K2", w, q, P[:3])
            tot["K3"] += 1
            c = q if MUT == "m2" else n - q
            conj = w[c:] + w[:c]
            if conj != "b" + u + "a" or not (is_lower_christoffel(w[:c]) and is_lower_christoffel(w[c:])):
                fail["K3"] += 1
                if fail["K3"] < 5: print("K3", w, c, conj, w[:c], w[c:])

# K4: finite binary words with Christoffel-conjugate roots
def fin_locp(w, i):
    n = len(w)
    for q in range(1, n + 1):
        if all(w[i - q + t] == w[i + t] for t in range(q) if 0 <= i - q + t and i + t < n):
            return q

def least_period(w):
    return next(p for p in range(1, len(w) + 1) if all(w[j] == w[j + p] for j in range(len(w) - p)))

chris = {}
for n in range(2, 19):
    for h in range(1, n):
        if gcd(h, n) == 1:
            w = christoffel(n, h)
            for s in range(n):
                chris[w[s:] + w[:s]] = (n, h, s)
gapdist = Counter()
for L in range(4, 19):
    for t in itertools.product("ab", repeat=L):
        w = "".join(t); p = least_period(w)
        if p < 2 or p > L: continue
        r = w[:p]
        if r not in chris: continue
        n, h, s = chris[r]; q = pow(h, -1, n)
        # residues of W = r^Z: cut before index i of r^Z; r = c[s:]+c[:s], c the Christoffel word,
        # so cut i in r corresponds to cut (i + s) mod n in c.
        res = {(-s) % n, (n - q - s) % n}
        if MUT == "m3": res = {(x + 1) % n for x in res}
        crit = [i for i in range(1, L) if fin_locp(w, i) == p]
        tot["K4"] += 1
        if len(crit) >= 2:
            lo, hi = crit[0], crit[-1]
            inner = [i for i in range(lo, hi + 1) if i % n in res]
            if inner != [i for i in crit]:
                fail["K4"] += 1
                if fail["K4"] < 5: print("K4", w, p, crit, inner)
            gaps = {b - a - 1 for a, b in zip(crit, crit[1:])}
            for g in gaps: gapdist[g == p - 2] += 1
            if (p - 2 in gaps) != (min(q, n - q) == 1 and p >= 3 and len(crit) >= 2 and any(b - a - 1 == p - 2 for a, b in zip(crit, crit[1:]))):
                fail["K4"] += 1
            # H4 second half: gap p-2 possible only if min(q, n-q) == 1
            if p >= 3 and (p - 2) in gaps and min(q, n - q) != 1:
                fail["K4"] += 1; print("K4 gap", w)

print("K1-K4 totals", dict(tot)); print("K1-K4 failures", dict(fail))
if MUT: sys.exit(0)

# K5 observations
def mu(x, w): return "".join(c if c == x else x + c for c in w)
def mat(d, z):
    w = z
    for x in reversed(d): w = mu(x, w)
    return w
for k, M in ((3, 8), (4, 6)):
    A = "abcd"[:k]; st = Counter()
    for m in range(M + 1):
        for d in itertools.product(A, repeat=m):
            for z in A:
                w = mat(d, z)
                if len(w) > 4000: continue
                kk = len(set(w)); c = len(crit_res(w))
                st[(kk, "=k" if c == kk else (">k" if c > kk else "<k"))] += 1
    print("K5 episturmian k=%d" % k, sorted(st.items()))
for n in range(2, 17):
    c = Counter(); cc = 0
    for t in itertools.product("ab", repeat=n):
        r = "".join(t)
        if len(set(r)) < 2 or not prim(r) or r != min(r[i:] + r[:i] for i in range(n)): continue
        k2 = len(crit_res(r)); c[k2] += 1
        if k2 == 2 and any(r == min(x[s:] + x[:s] for s in range(n)) for x in [christoffel(n, h) for h in range(1, n) if gcd(h, n) == 1]):
            cc += 1
    print("K5 binary n=%d" % n, sorted(c.items()), "christoffel among 2:", cc)
