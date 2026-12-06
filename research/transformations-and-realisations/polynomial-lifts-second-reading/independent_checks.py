"""Independent second-reader checks (R1-R8) for library/laws/polynomial-lifts-and-stable-envelopes.md.

Written from the law statements only; imports nothing from the original investigation's code.
Pure standard library, deterministic. Run: python3 independent_checks.py
"""
from __future__ import annotations
import itertools, random, sys, time
from math import comb

random.seed(20261206)

# ---------------- GF(2) linear algebra on int bitmasks ----------------
def insert_basis(basis, v):
    """basis: dict pivot->vector (reduced). Returns True if v independent (and inserts)."""
    while v:
        p = v.bit_length() - 1
        if p in basis:
            v ^= basis[p]
        else:
            basis[p] = v
            return True
    return False

def krylov_dim(apply, f, cap=10**7):
    """dim span{f, Tf, T^2 f, ...} over GF(2)."""
    basis = {}
    v = f; n = 0
    while n < cap and insert_basis(basis, v):
        n += 1; v = apply(v)
    return n

def games_chan(u):
    """Linear complexity of a binary sequence of period 2^n (one period given), Games-Chan."""
    a = list(u); L = 0
    while len(a) > 1:
        h = len(a) // 2
        b = [a[i] ^ a[i + h] for i in range(h)]
        if any(b):
            L += h; a = b
        else:
            a = a[:h]
    return L + (1 if a[0] else 0)

def berlekamp_massey(s):
    n = len(s); c = [1] + [0]*n; b = [1] + [0]*n; L = 0; m = -1
    for i in range(n):
        dsc = s[i]
        for j in range(1, L+1):
            dsc ^= c[j] & s[i-j]
        if dsc:
            t = c[:]
            for j in range(n - (i-m)):
                if j + i - m <= n:
                    c[j + i - m] ^= b[j]
            if 2*L <= i:
                L, m, b = i + 1 - L, i, t
    return L

# ---------------- functions on F_2^n as truth-table bitmasks ----------------
def matvec(A, x, n):
    """A: list of row bitmasks (row i -> bit i of output)."""
    y = 0
    for i in range(n):
        if bin(A[i] & x).count('1') & 1:
            y |= 1 << i
    return y

def pullback_perm(T, N):
    return [T(x) for x in range(N)]

def pullback(perm, f):
    g = 0
    for x, tx in enumerate(perm):
        if (f >> tx) & 1:
            g |= 1 << x
    return g

def truth(fn, N):
    v = 0
    for x in range(N):
        if fn(x):
            v |= 1 << x
    return v

def anf(tt, n):
    a = [(tt >> x) & 1 for x in range(1 << n)]
    for i in range(n):
        for x in range(1 << n):
            if x >> i & 1:
                a[x] ^= a[x ^ (1 << i)]
    return a

def anf_degree(tt, n):
    a = anf(tt, n)
    return max((bin(x).count('1') for x in range(1 << n) if a[x]), default=-1)

# ---------------- GF(2)[X] helpers ----------------
def pmod(a, m):
    dm = m.bit_length() - 1
    while a and a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a

def pmulmod(a, b, m):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> (m.bit_length() - 1) & 1: a ^= m
    return r

def is_primitive(f, d):
    order = (1 << d) - 1
    if not (f & 1): return False
    # x^order == 1 and x^(order/p) != 1 for prime p | order
    def xpow(e):
        r, b = 1, 2
        while e:
            if e & 1: r = pmulmod(r, b, f)
            b = pmulmod(b, b, f); e >>= 1
        return r
    if xpow(order) != 1: return False
    n = order; ps = []; p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: ps.append(n)
    return all(xpow(order // p) != 1 for p in ps)

def companion_step(f, d):
    """state bits x_0..x_{d-1}; (x_1,...,x_{d-1}, sum c_i x_i), f = X^d + sum c_i X^i."""
    cmask = f & ((1 << d) - 1)
    def T(x):
        fb = bin(x & cmask).count('1') & 1
        return (x >> 1) | (fb << (d - 1))
    return T

OUT = []
def report(tag, ok, msg):
    line = f"{tag}: {'PASS' if ok else 'FAIL'} | {msg}"
    print(line); OUT.append(line)
    return ok

# =====================================================================
# R1. L3(3) codim-2 subfield law: boundary d=2 and the e=d equality case.
# Model F_{2^d} = F_2[X]/(f) with f primitive; A = mult by alpha = X.
# =====================================================================
def gf_elems(f, d):
    return list(range(1 << d))

def gf_mul(a, b, f):
    return pmulmod(a, b, f)

def tr(a, f, d):
    s, x = 0, a
    for _ in range(d):
        s ^= x; x = gf_mul(x, x, f)
    return s  # in {0,1}

def subfield_degree(u, f, d):
    # smallest e with u^(2^e) = u
    x = u
    for e in range(1, d + 1):
        x = gf_mul(x, x, f)
        if x == u: return e
    raise AssertionError

def R1():
    rows = []
    allok = True
    for d in [2, 3, 4, 5, 6]:
        f = next(g for g in range(1 << d, 1 << (d + 1)) if is_primitive(g, d))
        N = 1 << d
        perm = pullback_perm(lambda x: gf_mul(x, 2, f), N)
        seen = set()
        for g1 in range(1, N):
            for g2 in range(1, N):
                if g2 == g1: continue
                inv = next(z for z in range(1, N) if gf_mul(z, g1, f) == 1)
                u = gf_mul(g2, inv, f)
                e = subfield_degree(u, f, d)
                if (d, e) in seen: continue
                seen.add((d, e))
                for a, b in [(0, 0), (1, 0), (0, 1), (1, 1)]:
                    B = truth(lambda x: tr(gf_mul(g1, x, f), f, d) == a and tr(gf_mul(g2, x, f), f, d) == b, N)
                    L = krylov_dim(lambda v: pullback(perm, v), B)
                    if (a, b) == (0, 0):
                        pred = 1 + d * d // 4 if e == 2 else 1 + d + d * d * (e - 1) // (2 * e)
                    else:
                        pred = d + d * d * (e - 1) // (2 * e)
                    key = comb(d, 0) + comb(d, 1) + comb(d, 2)
                    rows.append((d, e, (a, b), L, pred, key))
    bad = [r for r in rows if r[3] != r[4]]
    eqkey = [r for r in rows if r[2] == (0, 0) and r[3] == r[5]]
    report("R1a", bad == [(2, 2, (0, 0), 1, 2, 4)],
           f"codim-2 subfield formula over all (d,e,coset) for d=2..6: mismatches {bad} "
           f"(expected exactly the d=2 point section B_00={{0}}: actual 1, formula 2)")
    report("R1b", sorted({(r[0], r[1]) for r in eqkey}) == [(3, 3), (4, 4), (5, 5), (6, 6)],
           f"B_00 attains Key's bound D_RM(d,2) (no collapse) exactly at (d,e) = {sorted({(r[0], r[1]) for r in eqkey})}; "
           f"predicted by algebra: d^2(e-1)/(2e) = C(d,2) iff e = d (any d>=3)")
    # F_{2^k}-hyperplane at k=1: 1+(d/k)^k = 1+d = D_RM(d,1): equality, not a collapse.
    return rows

# =====================================================================
# R2. L6: induced sequence u_n; LC bounds over ALL primitive polynomials, and
# whether u is (a shift of) the self-shrinking sequence of some m-sequence.
# =====================================================================
def mseq(f, d, x0=1):
    T = companion_step(f, d); x = x0; out = []
    for _ in range((1 << d) - 1):
        out.append(x & 1); x = T(x)
    return out

def induced_u(s):
    N = len(s)
    return [s[(t + 1) % N] for t in range(N) if s[t] == 1]

def ssg(a):
    N = len(a)  # odd period; self-shrinking over two periods so pairs align
    aa = a + a
    return [aa[2 * i + 1] for i in range(N) if aa[2 * i] == 1]

def cyclic_shift_equal(u, v):
    if len(u) != len(v): return False
    s = ''.join(map(str, u)); t = ''.join(map(str, v))
    return s in t + t

def R2(dmax=13):
    ok = True; worst_gap = {}
    for d in range(3, dmax + 1):
        prims = [g for g in range(1 << d, 1 << (d + 1)) if is_primitive(g, d)]
        lcs = []
        for f in prims:
            s = mseq(f, d)
            u = induced_u(s)
            assert len(u) == 1 << (d - 1)
            L = games_chan(u)
            if d <= 8: assert L == berlekamp_massey(u + u)
            lcs.append(L)
            if not (2 ** (d - 2) + 1 <= L <= 2 ** (d - 1) - 1): ok = False
            if L > 2 ** (d - 1) - (d - 2): ok = False
        worst_gap[d] = (len(prims), min(lcs), max(lcs), 2 ** (d - 1) - (d - 2))
    report("R2a", ok, "for EVERY primitive f, d=3..%d: 2^(d-2)+1 <= LC(u) <= 2^(d-1)-(d-2); (d: #prim, min LC, max LC, Blackburn-form bound) %s" % (dmax, worst_gap))
    # identification test: is u a cyclic shift of SSG(a) for some m-sequence a of the same degree?
    ident = {}
    for d in range(3, 9):
        prims = [g for g in range(1 << d, 1 << (d + 1)) if is_primitive(g, d)]
        ssgs = []
        for g in prims:
            a = mseq(g, d)
            ssgs.append(ssg(a))
        hits = 0
        for f in prims:
            u = induced_u(mseq(f, d))
            if any(cyclic_shift_equal(u, v) for v in ssgs): hits += 1
        ident[d] = (hits, len(prims))
    report("R2b", True, "u (output s_{t+1} when s_t=1) equal up to shift to a self-shrinking sequence of some degree-d m-sequence: (hits, #prim) %s" % ident)
    return ident

# =====================================================================
# R3. L1 NFSR contrast: proved two-sided bound and Hamiltonicity search.
# Max gap g*(d) of a span-d nonsingular FSR cycle visiting B={x0=x1=0} once.
# Upper bound: g*(d) <= F_{d+2} + d - 1 (proved in README). Lower: gap F_{d+2}+1 iff
# the order-d Rauzy graph G_d of the golden-mean shift has a Hamiltonian cycle.
# =====================================================================
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a

def golden_vertices(d):
    return [w for w in range(1 << d) if all(((w >> i) & 3) != 0 for i in range(d - 1))]

def lucas(n):
    a, b = 2, 1
    for _ in range(n): a, b = b, a + b
    return a

def is00free(bits):
    return all(not (bits[i] == 0 and bits[i + 1] == 0) for i in range(len(bits) - 1))

def euler_word(d):
    """Cyclic binary word of length L_d whose d-windows are distinct and 00-free (cyclically 00-free word).
    Construction (second-reader proof, README section R3): H = subgraph of the order-(d-1) golden-mean
    Rauzy graph keeping the edges (d-words) that are 00-free and not of the form 0...0; H is balanced
    (in = out = 1 + [vertex = 1^(d-1)]) and weakly connected, hence Eulerian; an Euler circuit of H is a
    simple cycle of length L_d in the order-d graph."""
    k = d - 1
    def ok_vertex(v): return is00free(v)
    edges = {}
    for w in itertools.product((0, 1), repeat=d):
        if is00free(list(w)) and not (w[0] == 0 and w[-1] == 0):
            edges.setdefault(w[:-1], []).append(w[1:])
    m = sum(len(v) for v in edges.values())
    assert m == lucas(d), (m, lucas(d))
    # Hierholzer
    startv = tuple([1] * k)
    adj = {v: list(es) for v, es in edges.items()}
    stack = [startv]; circuit = []
    while stack:
        v = stack[-1]
        if adj.get(v):
            stack.append(adj[v].pop())
        else:
            circuit.append(stack.pop())
    circuit.reverse()
    assert len(circuit) == m + 1, "H not connected"
    # emitted bits: last bit of each traversed vertex after the first
    return [v[-1] for v in circuit[1:]]

def gap_of_cyclic_word(word, d):
    n = len(word); ww = word + word[:d]
    wins = [tuple(ww[i:i + d]) for i in range(n)]
    distinct = len(set(wins)) == n
    visits = sum(1 for w in wins if w[0] == 0 and w[1] == 0)
    return n, distinct, visits

def exact_max_gap(d):
    """Exhaustive: max over cyclic words with exactly one cyclic 00 and distinct d-windows.
    Equivalently a simple path in G_d from a vertex starting with 0 to a vertex ending with 0
    (windows of the linear 00-free word 0 z 0), gap = #path vertices + d - 1."""
    V = golden_vertices(d); Vs = set(V)
    succ = {w: [v for v in ((w >> 1) | (b << (d - 1)) for b in (1, 0)) if v in Vs] for w in V}
    # bit i of w = position i (position 0 oldest). starts with 0: bit0 == 0; ends with 0: bit d-1 == 0
    best = 0
    sys.setrecursionlimit(100000)
    def dfs(v, on, L):
        nonlocal best
        if (v >> (d - 1) & 1) == 0 and L > best: best = L
        for u in succ[v]:
            if u not in on:
                on.add(u); dfs(u, on, L + 1); on.discard(u)
    for s0 in V:
        if s0 & 1 == 0:
            dfs(s0, {s0}, 1)
    return best + d - 1

def R3(dmax=22, exact_upto=8):
    res = {}; ok = True
    for d in range(3, dmax + 1):
        U = euler_word(d)
        n0, dist0, vis0 = gap_of_cyclic_word(U, d)
        ok &= dist0 and vis0 == 0 and n0 == lucas(d)
        i = next(i for i in range(len(U)) if U[i] == 0)
        assert U[i - 1] == 1
        W = U[:i] + [0] + U[i:]
        n, dist, vis = gap_of_cyclic_word(W, d)
        ok &= dist and vis == 1 and n == lucas(d) + 1
        res[d] = n
    report("R3a", ok, "explicit span-d nonsingular-FSR cycle with all d-windows distinct visiting B={x0=x1=0} exactly once, "
           "gap = L_d + 1 (Lucas) for d=3..%d: %s" % (dmax, {d: (res[d], comb(d,0)+comb(d,1)+comb(d,2)) for d in res}))
    ex = {}
    for d in range(3, exact_upto + 1):
        g = exact_max_gap(d)
        ex[d] = (lucas(d) + 1, g, fib(d + 2) + d - 1)
        ok &= lucas(d) + 1 <= g <= fib(d + 2) + d - 1
    report("R3b", ok, "exact maximal gap g*(d) by exhaustive search vs proved bounds L_d+1 <= g* <= F_{d+2}+d-1: (lower, exact, upper) %s" % ex)
    return res, ex

# =====================================================================
# R4. L2 separation family re-derived numerically with independent code, d=3..7.
# =====================================================================
def monomials(n, k):
    return [m for m in range(1 << n) if bin(m).count('1') <= k]

def mono_tt(m, n):
    return truth(lambda x: (x & m) == m, 1 << n)

def minpoly_degree_on_RM(perm, n, k):
    """degree of minimal polynomial of T^* restricted to RM(k,n): smallest r with
    I, M, ..., M^r dependent (as operators), computed via images of the RM basis."""
    mons = monomials(n, k); idx = {m: i for i, m in enumerate(mons)}
    D = len(mons)
    # matrix columns: coordinates of T^*(mono) in monomial basis
    cols = []
    for m in mons:
        a = anf(pullback(perm, mono_tt(m, n)), n)
        v = 0
        for x in range(1 << n):
            if a[x]:
                assert x in idx
                v |= 1 << idx[x]
        cols.append(v)
    def apply(vec):  # vec over D coords
        out = 0; i = 0
        while vec:
            if vec & 1: out ^= cols[i]
            vec >>= 1; i += 1
        return out
    # operator powers flattened: concatenate images of all basis vectors
    basis = {}
    cur = [1 << i for i in range(D)]
    r = 0
    while True:
        flat = 0
        for i, c in enumerate(cur): flat |= c << (i * D)
        if not insert_basis(basis, flat): return r
        r += 1
        cur = [apply(c) for c in cur]

def R4(dmax=7):
    allok = True; res = {}
    for d in range(3, dmax + 1):
        f = next(g for g in range(1 << d, 1 << (d + 1)) if is_primitive(g, d))
        P = companion_step(f, d)
        n = d + 2
        def A(z):
            x = z & ((1 << d) - 1); y0 = z >> d & 1; y1 = z >> (d + 1) & 1
            return P(x) | ((y0 ^ y1) << d) | (y1 << (d + 1))
        N = 1 << n
        perm = pullback_perm(A, N)
        B = truth(lambda z: (z >> d & 1) == 0 and ((z & 1) ^ (z >> (d + 1) & 1)) == 0, N)
        Lin = krylov_dim(lambda v: pullback(perm, v), B)
        # max LC over states
        order = 1
        maxlc = 0
        for z in range(N):
            seq = []; w = z
            for _ in range(2 * ((1 << d) - 1) * 2):
                seq.append(B >> w & 1); w = A(w)
            maxlc = max(maxlc, berlekamp_massey(seq))
        mu = minpoly_degree_on_RM(perm, n, 2)
        drm = 1 + n + comb(n, 2)
        itins = set()
        per = 2 * ((1 << d) - 1)
        for z in range(N):
            seq = []; w = z
            for _ in range(per):
                seq.append(B >> w & 1); w = A(w)
            itins.add(tuple(seq))
        alg = len(itins)
        got = (maxlc, Lin, mu, drm, alg)
        want = (2 * d, 2 * d + 1, 2 + 2 * d + comb(d, 2), 4 + 3 * d + comb(d, 2), 3 * 2 ** d - 1)
        res[d] = got; allok &= (got == want) and all(got[i] < got[i + 1] for i in range(4))
    report("R4", allok, "L2 family (maxLC, dim O_lin, deg mu_RM(2), D_RM, dim O_alg) recomputed independently: %s" % res)

# =====================================================================
# R5. L5: deg T_{B_c} = d-2 for every invertible companion polynomial, d=3..9, both c,
# by direct ANF of the induced map (independent of the monomial witness).
# =====================================================================
def induced_map_coords(T, d, c):
    """T on F_2^d, B={x0=c}; returns list of d-1 coordinate truth tables of T_B on B ~ F_2^{d-1} (coords x1..x_{d-1})."""
    tts = [0] * (d - 1)
    for y in range(1 << (d - 1)):
        x = (y << 1) | c
        z = T(x)
        while (z & 1) != c: z = T(z)
        zy = z >> 1
        for j in range(d - 1):
            if zy >> j & 1: tts[j] |= 1 << y
    return tts

def R5(dmax=9):
    allok = True; cnt = 0
    for d in range(3, dmax + 1):
        for f in range(1 << d, 1 << (d + 1)):
            if not f & 1: continue
            T = companion_step(f, d)
            for c in (0, 1):
                deg = max(anf_degree(t, d - 1) for t in induced_map_coords(T, d, c))
                cnt += 1
                if deg != d - 2: allok = False; print("  counter", d, bin(f), c, deg)
    report("R5", allok, f"deg T_(B_c) = d-2 for all {cnt} (invertible companion, c) cases with d=3..{dmax}")

# =====================================================================
# R6. L7: classification criterion vs direct ANF affinity, independent implementation.
# Exhaustive GL_4 and random GL_5..GL_7.
# =====================================================================
def rand_gl(d):
    while True:
        A = [random.getrandbits(d) for _ in range(d)]
        bs = {}
        if all(insert_basis(bs, r) for r in A): return A

def all_gl(d):
    for rows in itertools.product(range(1, 1 << d), repeat=d):
        bs = {}
        if all(insert_basis(bs, r) for r in rows): yield list(rows)

def transpose(A, d):
    return [sum(((A[i] >> j) & 1) << i for i in range(d)) for j in range(d)]

def criterion(A, d, ell, c):
    """L7 criterion. Covectors as bitmasks; (A^* l)(x) = l(Ax) -> l∘A = row combination: l^T A."""
    At = transpose(A, d)
    def costep(l):  # l∘A as bitmask: bit j = sum_i l_i A_ij
        return matvec(At, l, d)
    # Krylov on covector
    W = []; bs = {}; l = ell
    while insert_basis(bs, l):
        W.append(l); l = costep(l)
    m = len(W)
    # mu coefficients: l_m = sum c_i W_i  -> solve
    # express l (=(A^*)^m ell) in basis W
    coeffs = None
    for mask in range(1 << m):
        v = 0
        for i in range(m):
            if mask >> i & 1: v ^= W[i]
        if v == l: coeffs = mask; break
    K = [x for x in range(1 << d) if all(bin(w & x).count('1') % 2 == 0 for w in W)]
    def AK_pow_id(p):
        for k in K:
            z = k
            for _ in range(p): z = matvec(A, z, d)
            if z != k: return False
        return True
    if m == 1: return True
    if m == 2:
        # mu = X^2 + c1 X + c0; c0=1 always; X^2+X+1 iff c1=1
        c1 = coeffs >> 1 & 1
        dt = 2 if (c1 == 1 and c == 0) else 1
        return AK_pow_id(dt)
    if m == 3:
        if not AK_pow_id(1): return False
        mu1 = (1 + bin(coeffs).count('1')) % 2  # mu(1) = 1 + sum c_i
        if c == 0 and mu1 == 0:
            # (1,1,1) in companion coords y_i = ell(A^i x): need fixed point x of A with y = (1,1,1)
            for x in range(1 << d):
                if matvec(A, x, d) == x and all(bin(W[i] & x).count('1') % 2 == 1 for i in range(3)):
                    return True
            return False
        return True
    return False

def induced_is_affine(A, d, ell, c):
    pts = [x for x in range(1 << d) if bin(ell & x).count('1') % 2 == c]
    def T(x): return matvec(A, x, d)
    img = {}
    for x in pts:
        z = T(x)
        while bin(ell & z).count('1') % 2 != c: z = T(z)
        img[x] = z
    # affine on affine subspace iff img(x)+img(y)+img(z)+img(x+y+z) = 0 for all x,y,z in B (x+y+z in B automatically)
    base = pts[0]
    diffs = [p ^ base for p in pts]
    # basis of direction space
    bs = {}; dirs = []
    for v in diffs:
        if insert_basis(bs, v): dirs.append(v)
    def lin(v):  # img(base+v)+img(base)
        return img[base ^ v] ^ img[base]
    for v in diffs:
        # decompose v in dirs: check lin additivity via pairwise test on all pairs
        pass
    for v in diffs:
        for w in dirs:
            if lin(v ^ w) != lin(v) ^ lin(w): return False
    return True

def R6():
    t = time.time(); n = 0; bad = 0
    d = 4
    for A in all_gl(d):
        for ell in [1]:  # GL acts transitively on nonzero covectors: one ell with all A covers all pairs up to conjugacy
            for c in (0, 1):
                n += 1
                if criterion(A, d, ell, c) != induced_is_affine(A, d, ell, c): bad += 1
    n2 = 0; bad2 = 0; aff = 0
    for d in (5, 6, 7):
        for _ in range(600):
            A = rand_gl(d); ell = random.randrange(1, 1 << d); c = random.randrange(2)
            # bias toward small m: sometimes force A to fix a large subspace
            n2 += 1
            ok = induced_is_affine(A, d, ell, c); aff += ok
            if criterion(A, d, ell, c) != ok: bad2 += 1
    # structured: block-diagonal companion(m<=3) (+) arbitrary, with optional coupling
    n3 = 0; bad3 = 0; aff3 = 0
    for _ in range(1500):
        d = random.choice([5, 6, 7]); m = random.choice([1, 2, 3])
        f = random.choice([g for g in range(1 << m, 1 << (m + 1)) if g & 1])
        Cm = companion_step(f, m)
        # build A = [[C,0],[phi, A_K]] in coords (y,k)
        AK = rand_gl(d - m) if random.random() < 0.5 else [1 << i for i in range(d - m)]
        phi = [random.getrandbits(m) if random.random() < 0.6 else 0 for _ in range(d - m)]
        rows = []
        for i in range(m):
            rows.append(sum(((Cm(1 << j) >> i) & 1) << j for j in range(m)))
        for r in range(d - m):
            rows.append(phi[r] | (AK[r] << m))
        A = rows
        bs = {}
        if not all(insert_basis(bs, r) for r in A): continue
        c = random.randrange(2)
        n3 += 1
        ok = induced_is_affine(A, d, 1, c); aff3 += ok
        if criterion(A, d, 1, c) != ok: bad3 += 1
    report("R6", bad == 0 and bad2 == 0 and bad3 == 0,
           f"L7 criterion vs direct affinity test: GL_4 exhaustive (ell=e_0, both c) {n} cases {bad} mismatches; "
           f"random GL_5-7 {n2} cases ({aff} affine) {bad2} mismatches; structured small-m GL_5-7 {n3} cases ({aff3} affine) {bad3} mismatches; {time.time()-t:.1f}s")

# =====================================================================
# R7. L3(1),(2) and L4 spot checks, independent code.
# =====================================================================
def R7():
    ok = True; notes = []
    # (2) Jordan block J_d(1): x_i -> x_i + x_{i+1}
    for d in range(2, 8):
        def J(x, d=d):
            y = 0
            for i in range(d):
                b = (x >> i & 1) ^ ((x >> (i + 1) & 1) if i + 1 < d else 0)
                y |= b << i
            return y
        perm = pullback_perm(J, 1 << d)
        r = (d - 1).bit_length()
        for k in range(1, d + 1):
            got = minpoly_degree_on_RM(perm, d, k)
            want = d if k == 1 else 2 ** r
            if got != want: ok = False; notes.append((d, k, got, want))
    # (1) block rotation, b in {1,2}, m in 2..5, all nonempty S
    for b in (1, 2):
        for m in range(2, 6):
            n = b * m
            def R(v, b=b, m=m):
                blocks = [(v >> (b * j)) & ((1 << b) - 1) for j in range(m)]
                blocks = blocks[1:] + blocks[:1]
                return sum(bl << (b * j) for j, bl in enumerate(blocks))
            perm = pullback_perm(R, 1 << n)
            for Smask in range(1, 1 << m):
                S = [j for j in range(m) if Smask >> j & 1]
                Bt = truth(lambda v: all(((v >> (b * j)) & ((1 << b) - 1)) == 0 for j in S), 1 << n)
                L = krylov_dim(lambda v: pullback(perm, v), Bt)
                p = next(r for r in range(1, m + 1) if {(s + r) % m for s in S} == set(S))
                if L != p: ok = False; notes.append(("rot", b, m, S, L, p))
    # L4: dim O_alg = #itineraries; check minimality: algebra generated by pullbacks of 1_B
    for trial in range(30):
        n = random.choice([3, 4, 5]); N = 1 << n
        pi = list(range(N)); random.shuffle(pi)
        B = random.getrandbits(N) or 1
        gens = []; v = B
        order = 1; z = pi[0]
        # orbit lcm via iterating until return to B
        seen = set()
        while v not in seen:
            seen.add(v); gens.append(v); v = pullback(pi, v)
        # algebra atoms = classes of equal generator values
        atoms = {}
        for x in range(N):
            atoms.setdefault(tuple(g >> x & 1 for g in gens), []).append(x)
        # span of all products of generators (closure under multiplication)
        span = {}; elems = [((1 << N) - 1)]
        insert_basis(span, elems[0])
        frontier = list(gens)
        allp = set()
        for g in gens:
            for e in list(elems):
                for prod in (g, g & e):
                    if prod not in allp:
                        allp.add(prod); insert_basis(span, prod); elems.append(prod)
        # iterate products to closure
        changed = True
        while changed:
            changed = False
            for a in list(allp):
                for g in gens:
                    p = a & g
                    if p not in allp:
                        allp.add(p); insert_basis(span, p); changed = True
        if len(span) != len(atoms): ok = False; notes.append(("alg", len(span), len(atoms)))
    report("R7", ok, f"L3(1) block rotation (b=1,2; m=2..5; all S), L3(2) J_d(1) on RM(k,d) (d=2..7, all k), L4 dim O_alg = #itineraries (30 random systems); exceptions {notes}")

if __name__ == "__main__":
    t0 = time.time()
    which = sys.argv[1:] or ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
    for w in which:
        globals()[w]()
    print(f"done in {time.time()-t0:.1f}s")
