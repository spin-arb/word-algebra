"""Checks C1-C5 of LOG.md (synthesis ab2bff). Run: python3 check.py [mutant]"""
import sys, itertools
from math import gcd
MUT = sys.argv[1] if len(sys.argv) > 1 else ""

def lcp(u, v):
    n = 0
    for a, b in zip(u, v):
        if a != b: break
        n += 1
    return n

def descent(x, y):
    S = 0
    while len(x) != len(y):
        if len(x) > len(y): x, y = y, x
        if not y.startswith(x): break
        S += len(x); y = y[len(x):]
    return S + (0 if MUT == "m1" else lcp(x, y))

def words(alpha, n):
    return ("".join(t) for t in itertools.product(alpha, repeat=n))

def standard_pairs(maxlen):
    out, frontier = set(), [("0", "1")]
    while frontier:
        nxt = []
        for u, v in frontier:
            if len(u) + len(v) > maxlen: continue
            out.add((u, v))
            nxt += [(u, u + v), (v + u, v)]
        frontier = nxt
    return out

def thetas(alpha, d):
    for u in words(alpha, d - 1):
        for a in alpha:
            for b in alpha:
                if a == b: continue
                if MUT == "m2" and any(ch != a for ch in u): continue
                yield {"0": u + a, "1": u + b}

def img(th, s): return "".join(th[c] for c in s)

def thr(p, q): return p + q - gcd(p, q) - (0 if MUT == "m3" else 1)

fails = []
def fail(*a):
    fails.append(a)
    print("FAIL", *a)

SP = standard_pairs(124)
SPlen = {}
for s, t in SP: SPlen.setdefault((len(s), len(t)), []).append((s, t))

def predicted_extremal(alpha, p, q):
    d = gcd(p, q); res = set()
    for s, t in SPlen.get((p // d, q // d), []):
        for th in thetas(alpha, d):
            res.add((img(th, s), img(th, t)))
    return res

# C1, C2
for alpha, N in (("ab", 16), ("abc", 10)):
    k = len(alpha); npairs = 0
    for tot in range(2, N + 1):
        allw = {n: list(words(alpha, n)) for n in range(1, tot)}
        for p in range(1, tot):
            q = tot - p
            ext = set()
            for x in allw[p]:
                for y in allw[q]:
                    if x + y == y + x: continue
                    npairs += 1
                    z = lcp(x + y, y + x)
                    if z != descent(x, y): fail("C1 formula", x, y, z)
                    if z > p + q - gcd(p, q) - 1: fail("C1 bound", x, y)
                    if z == thr(p, q): ext.add((x, y))
            pred = predicted_extremal(alpha, p, q)
            if ext != pred: fail("C2 set", alpha, p, q, len(ext), len(pred))
            if len(ext) != k ** gcd(p, q) * (k - 1): fail("C2 count", alpha, p, q, len(ext))
    print(f"C1/C2 {alpha}: {npairs} non-commuting pairs, |x|+|y| <= {N}")

# C3 (frozen form compared all p != q; C3b, added after the first run, separates the
# cases where one length divides the other: there "not period gcd" is impossible)
c3div = []
def periodic(w, p): return all(w[i] == w[i + p] for i in range(len(w) - p))
for alpha, N in (("ab", 14), ("abc", 9)):
    cnt = 0
    for p in range(1, N):
        for q in range(1, N - p + 1):
            if p == q: continue
            d = gcd(p, q); n = p + q - d - 1
            brute = {w for w in words(alpha, n) if periodic(w, p) and periodic(w, q) and not periodic(w, d)}
            via = set()
            for x, y in predicted_extremal(alpha, p, q):
                xw = (x * (n // p + 2))[:n + 5]; yw = (y * (n // q + 2))[:n + 5]
                via.add(xw[:lcp(xw, yw)])
            div = p % q == 0 or q % p == 0
            if brute != via:
                if div: c3div.append((alpha, p, q, len(brute), len(via)))
                else: fail("C3", alpha, p, q, len(brute), len(via))
            cnt += len(brute)
    print(f"C3 {alpha}: {cnt} extremal Fine-Wilf words, p+q <= {N}")
print(f"C3b: {len(c3div)} (alphabet, p, q) with p | q or q | p where the frozen C3 comparison differs;",
      "all have empty brute set:", all(r[3] == 0 for r in c3div))

# C4
def is_central(z, p, q): return z == z[::-1] and periodic(z, p) and periodic(z, q)
n4 = 0
for x, y in SP:
    if (x, y) == ("0", "1"): continue
    n4 += 1; p, q = len(x), len(y)
    zl = lcp(x + y, y + x); z = (x + y)[:zl]
    if zl != p + q - 2 or not is_central(z, p, q): fail("C4 central", x, y)
    if min(p, q) >= 2:
        if x != z[:p] or y != z[:q]: fail("C4 recover", x, y)
    else:
        sh, lo = (x, y) if p == 1 else (y, x)
        if lo[:-1] != z: fail("C4 min1", x, y)
SPset = set(SP)
nz = 0
for m in range(2, 61):
    for h in range(1, m):
        if gcd(h, m) != 1: continue
        z = "".join(str((n + 1) * h // m - n * h // m) for n in range(1, m - 1))
        k = pow(h, -1, m); nz += 1
        cands = set()
        for a, b in ((k, m - k), (m - k, k)):
            if min(a, b) >= 2: cands.add((z[:a], z[:b]))
            else:  # min = 1: the letter, and z followed by the other letter
                for c, o in (("0", "1"), ("1", "0")):
                    cands.add((c, z + o) if a == 1 else (z + o, c))
        if not (cands & SPset): fail("C4 inverse", m, h, z)
# C4b (added after the first run): the order. For a standard pair (x, y) with central word z,
# m = |x| + |y| and h = |z|_1 + 1, |x| is the inverse of h modulo m.
for x, y in SP:
    if (x, y) == ("0", "1"): continue
    m = len(x) + len(y); z = (x + y)[:lcp(x + y, y + x)]
    if len(x) != pow(z.count("1") + 1, -1, m): fail("C4b order", x, y)
print(f"C4: {n4} standard pairs (|x|+|y| <= 124), {nz} central words z_(h,m), m <= 60")

# C5
def compose(f, g): return {c: img(f, g[c]) for c in "01"}
gens = [{"0": "1", "1": "0"}, {"0": "01", "1": "0"}]
mon, front = set(), [("0", "1")]
seen = {("0", "1")}
while front:
    nx = []
    for f0, f1 in front:
        f = {"0": f0, "1": f1}
        for g in gens:
            h = compose(f, g)
            key = (h["0"], h["1"])
            if len(key[0]) + len(key[1]) <= 16 and key not in seen:
                seen.add(key); nx.append(key)
    front = nx
n5 = 0
for tot in range(2, 17):
    for p in range(1, tot):
        q = tot - p
        if gcd(p, q) != 1: continue
        for x in words("01", p):
            for y in words("01", q):
                if x + y == y + x: continue
                n5 += 1
                ext = lcp(x + y, y + x) == thr(p, q)
                if ext != ((x, y) in seen): fail("C5", x, y, ext)
print(f"C5: {n5} coprime binary pairs, <E,phi> has {len(seen)} elements with ||f|| <= 16")
print("mutant:", MUT or "none", "failures:", len(fails))
