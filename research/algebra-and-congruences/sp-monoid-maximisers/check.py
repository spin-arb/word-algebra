"""Frozen checks for investigation sp-monoid-maximisers (rules in LOG.md, frozen before code).
Independent of classify.py / monoids.py / sp2.py: own sp routines, own stack builders.
Usage: python3 check.py MAXDIR   (MAXDIR holds mN.txt = output of `menum N M(N)` for N = 1..7)
"""
import sys, os, itertools
from math import gcd
from functools import lru_cache

ok = True
def fail(*a):
    global ok; ok = False; print("FAIL", *a)

# ---------- g and M from the definitions ----------
def f(c): return (c + 1) ** 2 // 4
def g_table(n):
    g = [1] * (n + 1)
    for N in range(1, n + 1):
        g[N] = max(f(c) * g[N - c] for c in range(1, N + 1))
    return g
NMAX = 3000
g = g_table(NMAX)
M = [None] + [max(u * g[N - u] for u in range(1, N + 1)) for N in range(1, NMAX + 1)]
argM = [None] + [{u for u in range(1, N + 1) if u * g[N - u] == M[N]} for N in range(1, NMAX + 1)]

# K1: closed forms of g (N >= 3) and M (N >= 5), argmax sets U(N)
for N in range(3, NMAX + 1):
    k, r = divmod(N, 3)
    want = [4 ** k, 6 * 4 ** (k - 1), 9 * 4 ** (k - 1)][r]
    if g[N] != want: fail("K1 g", N)
for N in range(5, NMAX + 1):
    k, r = divmod(N, 3)
    want = [3 * 4 ** (k - 1), 18 * 4 ** (k - 2) if k >= 2 else None, 2 * 4 ** k][r]
    if M[N] != want: fail("K1 M", N)
    if argM[N] != ({2} if r == 2 else {2, 3}): fail("K1 argmax", N, argM[N])
print("K1 closed forms g (3<=N<=%d), M (5<=N<=%d), argmax U(N) checked" % (NMAX, NMAX))
print("   M(1..15) =", M[1:16], " argmax(1..8) =", argM[1:9])

# K2: Step 0 of the classification: optimal compositions (multisets) have parts in {3,4,5}
def opt_comps(N):
    out = []
    def rec(rem, mx, parts, val):
        if rem == 0:
            if val == g[N]: out.append(tuple(parts))
            return
        for c in range(min(rem, mx), 0, -1):
            rec(rem - c, c, parts + [c], val * f(c))
    rec(N, N, [], 1); return out
for N in range(3, 31):
    oc = opt_comps(N)
    k, r = divmod(N, 3)
    pred = {0: [(3,) * k], 1: [(4,) + (3,) * (k - 1)], 2: [(5,) + (3,) * (k - 1)] + ([(4, 4) + (3,) * (k - 2)] if k >= 2 else [])}[r]
    if sorted(oc) != sorted(pred): fail("K2", N, oc)
print("K2 optimal compositions are exactly the predicted ones for 3<=N<=30")

# ---------- semigroups as tables ----------
def sp(t):
    """least m: every m-tuple has an idempotent factor; longest path over suffix-product sets."""
    n = len(t); E = {x for x in range(n) if t[x][x] == x}
    sys.setrecursionlimit(100000)
    @lru_cache(None)
    def lp(S):
        best = 0
        for x in range(n):
            ns = frozenset([x] + [t[p][x] for p in S])
            if ns & E: continue
            best = max(best, 1 + lp(ns))
        return best
    return lp(frozenset()) + 1

def sp_naive(t, cap=40):
    """brute force over all sequences, breadth first; only for small tables."""
    n = len(t); E = {x for x in range(n) if t[x][x] == x}
    layer = {frozenset()}; L = 0
    while layer:
        nxt = set()
        for S in layer:
            for x in range(n):
                ns = frozenset([x] + [t[p][x] for p in S])
                if not ns & E: nxt.add(ns)
        if not nxt: return L + 1
        layer = nxt; L += 1
        if L > cap: raise RuntimeError
    return L + 1

def assoc(t):
    n = len(t)
    return all(t[t[x][y]][z] == t[x][t[y][z]] for x in range(n) for y in range(n) for z in range(n))

def group_on_top(T, u):
    """Z_u on top of T (T may be empty), trivial action. New elements 0..u-1 = Z_u, then T shifted."""
    m = len(T); n = u + m
    t = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < u and y < u: t[x][y] = (x + y) % u
            elif x < u: t[x][y] = y
            elif y < u: t[x][y] = x
            else: t[x][y] = u + T[x - u][y - u]
    return t

def identity_of(t):
    for e in range(len(t)):
        if all(t[e][x] == x and t[x][e] == x for x in range(len(t))): return e
    return None

def chain_on_top(T, r):
    """chain a..a^r on top of monoid T (overflow to its identity), trivial action."""
    e = identity_of(T); assert e is not None
    m = len(T); n = r + m
    t = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < r and y < r: t[x][y] = x + y + 1 if x + y + 2 <= r else r + e
            elif x < r: t[x][y] = y
            elif y < r: t[x][y] = x
            else: t[x][y] = r + T[x - r][y - r]
    return t

OPT = {3: [(1, 2)], 4: [(1, 3), (2, 2)], 5: [(2, 3)]}
def layer_sequences(N):
    """all sequences of optimal pairs (top first) whose costs are an optimal composition of N"""
    seqs = set()
    for comp in opt_comps(N):
        for perm in set(itertools.permutations(comp)):
            for pairs in itertools.product(*[OPT[c] for c in perm]):
                seqs.add(pairs)
    return sorted(seqs)

def build_stack(pairs):
    T = []
    for r, s in reversed(pairs):
        T = chain_on_top(group_on_top(T, s), r)
    return T

def sg_maximisers(m):
    if m == 0: return [[]]
    if m == 1: return [[[0]]]
    if m == 2: return [[[0, 1], [1, 0]], [[0, 0], [0, 0]]]
    return [build_stack(p) for p in layer_sequences(m)]

def pred_monoid_maximisers(N):
    return [(u, group_on_top(K, u)) for u in sorted(argM[N]) for K in sg_maximisers(N - u)]

# K3: every predicted semigroup stack has sp = g, every predicted monoid has sp = M (independent sp)
for N in range(3, 13):
    for p in layer_sequences(N):
        t = build_stack(p)
        if len(t) != N or not assoc(t) or sp(t) != g[N]: fail("K3 stack", N, p)
for N in range(5, 14):
    for u, t in pred_monoid_maximisers(N):
        if len(t) != N or not assoc(t) or identity_of(t) is None or sp(t) != M[N]: fail("K3 monoid", N, u)
print("K3 predicted semigroup stacks (N<=12) have sp=g; predicted monoids (5<=N<=13) are monoids with sp=M")

# K4: predicted class counts
def pred_count(N):
    k, r = divmod(N, 3)
    return {0: 2 * k - 1, 1: (k - 1) * (2 * k - 1), 2: 1}[r]
for N in range(5, 30):
    c = sum(len(layer_sequences(N - u)) if N - u >= 3 else 1 for u in argM[N])
    if c != pred_count(N): fail("K4", N, c)
print("K4 class-count formula 2k-1, (k-1)(2k-1), 1 matches the construction for 5<=N<=29:",
      [pred_count(N) for N in range(5, 17)])

# ---------- K5: enumeration of all labelled monoids N <= 7 ----------
def canon(t):
    n = len(t); e = identity_of(t)
    others = [x for x in range(n) if x != e]
    best = None
    for perm in itertools.permutations(range(1, n)):
        lab = {e: 0}; lab.update(dict(zip(others, perm)))
        inv = {v: k for k, v in lab.items()}
        s = tuple(lab[t[inv[i]][inv[j]]] for i in range(n) for j in range(n))
        if best is None or s < best: best = s
    return best

def read(path):
    out = []
    for line in open(path):
        d, v = line.split(); n = int(len(d) ** 0.5)
        out.append(([[int(d[i * n + j]) for j in range(n)] for i in range(n)], int(v)))
    return out

MAXDIR = sys.argv[1]
for N in range(1, 8):
    path = os.path.join(MAXDIR, f"m{N}.txt")
    if not os.path.exists(path): print(f"K5 N={N}: no enumeration file, skipped"); continue
    rows = read(path)
    if any(v > M[N] for _, v in rows): fail("K5 exceeds M", N)
    tabs = [t for t, v in rows if v == M[N]]
    for t in tabs[:50]:
        if not assoc(t) or sp_naive(t) != M[N]: fail("K5 recheck", N)
    classes = {canon(t) for t in tabs}
    line = f"K5 N={N}: M={M[N]}, labelled maximisers {len(tabs)}, iso classes {len(classes)}"
    if N >= 5:
        pred = {canon(t) for _, t in pred_monoid_maximisers(N)}
        line += f", predicted {len(pred)}, equal={classes == pred}"
        if classes != pred: fail("K5 classes", N)
    else:
        Z = lambda u: [[(x + y) % u for y in range(u)] for x in range(u)]
        V4 = [[x ^ y for y in range(4)] for x in range(4)]
        groups = {1: [Z(1)], 2: [Z(2)], 3: [Z(3)], 4: [Z(4), V4]}
        def on_top(T, G):
            u = len(G); m = len(T); n = u + m
            return [[G[x][y] if x < u and y < u else (y if x < u else (x if y < u else u + T[x - u][y - u])) for y in range(n)] for x in range(n)]
        pred = {canon(on_top(K, G)) for u in argM[N] for G in groups[u] for K in sg_maximisers(N - u)}
        line += f", predicted (any group of order u in argmax on top of a semigroup maximiser) {len(pred)}, equal={classes == pred}"
        if classes != pred: fail("K5 small classes", N)
        desc = []
        for c in sorted(classes):
            t = [list(c[i * N:(i + 1) * N]) for i in range(N)]
            U = [x for x in range(N) if any(t[x][y] == 0 for y in range(N))]
            desc.append(f"|U|={len(U)} comm={all(t[x][y]==t[y][x] for x in range(N) for y in range(N))} idem={sum(t[x][x]==x for x in range(N))}")
        line += "; classes: " + "; ".join(desc)
    print(line)

# K6: Lemma H re-built here: chain a..a^r over Z_s, a acting by alpha
for r in range(1, 7):
    for s in range(1, 8):
        for al in range(s):
            n = r + s
            t = [[0] * n for _ in range(n)]
            for x in range(n):
                for y in range(n):
                    ex = x + 1 if x < r else 0; ey = y + 1 if y < r else 0
                    gx = 0 if x < r else x - r; gy = 0 if y < r else y - r
                    if x < r and y < r and ex + ey <= r: t[x][y] = ex + ey - 1
                    else: t[x][y] = r + (al * (ex + ey) + gx + gy) % s
            if not assoc(t): fail("K6 assoc", r, s, al); continue
            o = s // gcd(al, s)
            v = sp(t)
            if v > s * (r // o + 1): fail("K6 bound", r, s, al, v)
            if (o == 1) != (v == s * (r + 1)): fail("K6 equality", r, s, al, v)
print("K6 Lemma H: sp <= s(floor(r/o)+1), with sp = s(r+1) iff alpha = e, for 1<=r<=6, 1<=s<=7")
print("ALL OK" if ok else "FAILURE")
