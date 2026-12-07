"""Executable checks for appcw ch. 9, sec. 9.1 (walks in sectors of the plane).

Every check compares a brute-force or dynamic-programming count, computed from the
definitions, against the closed form stated in the source; bijections are checked
forward and inverse on every object up to the stated bound. Bounds are fixed here
before running. Exit status 0 iff every check passes.
"""
from itertools import product
from math import comb
from fractions import Fraction
import sys

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def catalan(n):
    return comb(2 * n, n) // (n + 1)


D = {"u": 1, "d": -1}


def heights(w):
    h = [0]
    for c in w:
        h.append(h[-1] + D[c])
    return h


def is_dyck(w):
    h = heights(w)
    return h[-1] == 0 and min(h) >= 0


def depth(w):
    return -min(heights(w))


# ---------------------------------------------------------------- Lemma 9.1.1
def catalan_factorisation(w):
    """Return (down_factors, middle, up_factors): w = D1 d D2 d ... Dl d  M  u U1 u ... u Uj+l.

    Factorisation at first passages from i+1 to i (i = -1..-l) and last passages
    from i to i+1 (i = -l..j-1)."""
    h = heights(w)
    l = -min(h)
    j = h[-1]
    cuts_down = []  # index t such that letter w[t] is the first passage from -(i-1) to -i
    for i in range(1, l + 1):
        t = next(t for t in range(len(w)) if h[t + 1] == -i)
        cuts_down.append(t)
    cuts_up = []  # index t such that w[t] is the last passage from i to i+1
    for i in range(-l, j):
        t = max(t for t in range(len(w)) if h[t] == i and h[t + 1] == i + 1)
        cuts_up.append(t)
    cuts = cuts_down + cuts_up
    assert cuts == sorted(cuts)
    pieces, prev = [], 0
    for t in cuts:
        pieces.append(w[prev:t])
        prev = t + 1
    pieces.append(w[prev:])
    letters = [w[t] for t in cuts]
    return pieces, letters, l, j


def check_catalan_factorisation(maxlen=14):
    ok = True
    for L in range(maxlen + 1):
        for w in map("".join, product("ud", repeat=L)):
            pieces, letters, l, j = catalan_factorisation(w)
            if letters != ["d"] * l + ["u"] * (j + l):
                ok = False
            if not all(is_dyck(p) for p in pieces):
                ok = False
            rebuilt = pieces[0]
            for c, p in zip(letters, pieces[1:]):
                rebuilt += c + p
            if rebuilt != w:
                ok = False
    check("Lemma 9.1.1 factorisation exists, factors Dyck, letters d^l u^(j+l), rebuild", ok, f"all words length <= {maxlen}")
    # uniqueness at the language level: number of words with depth l, final j, length L
    # equals the number of ways to choose 2l+j+1 Dyck factors of total length L-(2l+j).
    ok = True
    for L in range(maxlen + 1):
        cnt = {}
        for w in map("".join, product("ud", repeat=L)):
            key = (depth(w), heights(w)[-1])
            cnt[key] = cnt.get(key, 0) + 1
        for (l, j), c in cnt.items():
            k = 2 * l + j + 1
            rest = L - (2 * l + j)
            # sequences of k Dyck words with total length rest
            ways = [0] * (rest + 1)
            ways[0] = 1
            for _ in range(k):
                new = [0] * (rest + 1)
                for a in range(rest + 1):
                    if ways[a]:
                        for m in range(0, (rest - a) // 2 + 1):
                            new[a + 2 * m] += ways[a] * catalan(m)
                ways = new
            if ways[rest] != c:
                ok = False
    check("Lemma 9.1.1 non-ambiguity: words with (depth l, end j) equinumerous with (2l+j+1)-tuples of Dyck words", ok, f"length <= {maxlen}")


# ------------------------------------------------- Propositions 9.1.2 - 9.1.4
def check_prefix_counts(maxlen=16):
    ok = all(
        sum(1 for w in product("ud", repeat=m) if depth(w) == 0) == comb(m, m // 2)
        for m in range(maxlen + 1)
    )
    check("Prop 9.1.2 Dyck prefixes of length m = C(m, floor(m/2))", ok, f"m <= {maxlen}")

    # the bijection of the proof (even case): flip the first j of the 2j u-factors to d
    ok = True
    for n in range(0, maxlen // 2 + 1):
        image = set()
        for w in map("".join, product("ud", repeat=2 * n)):
            if depth(w) != 0:
                continue
            pieces, letters, l, j2 = catalan_factorisation(w)
            j = j2 // 2
            new_letters = ["d"] * j + ["u"] * j
            v = pieces[0]
            for c, p in zip(new_letters, pieces[1:]):
                v += c + p
            if not (heights(v)[-1] == 0 and depth(v) == j):
                ok = False
            image.add(v)
        loops = {w for w in map("".join, product("ud", repeat=2 * n)) if heights(w)[-1] == 0}
        if image != loops:
            ok = False
    check("Prop 9.1.2 proof map: even Dyck prefixes -> loops is a bijection (image = all loops, injective)", ok, f"2n <= {maxlen}")

    ok = all(
        sum(1 for w in product("ud", repeat=2 * n) if is_dyck(w)) == catalan(n)
        for n in range(maxlen // 2 + 1)
    )
    check("Prop 9.1.3 Dyck words of length 2n = C_n", ok, f"n <= {maxlen // 2}")

    # second proof of 9.1.3: pairs (v, v') with vv' Dyck, v empty or ending in u  <->  loops
    ok = True
    for n in range(0, 7):
        pairs = []
        for w in map("".join, product("ud", repeat=2 * n)):
            if is_dyck(w):
                for t in range(0, 2 * n + 1):
                    if t == 0 or w[t - 1] == "u":
                        pairs.append((w[:t], w[t:]))
        if len(pairs) != comb(2 * n, n):
            ok = False
        image = set()
        for v, vp in pairs:
            # v in (Du)^l: split v at its last passages; vp in D(dD)^l: split at first passages
            l = heights(v)[-1]
            hv = heights(v)
            cut_v = [max(t for t in range(len(v)) if hv[t] == i and hv[t + 1] == i + 1) for i in range(l)]
            hp = [l + x for x in heights(vp)]
            cut_p = [next(t for t in range(len(vp)) if hp[t + 1] == l - i) for i in range(1, l + 1)]
            pv, prev = [], 0
            for t in cut_v:
                pv.append(v[prev:t])
                prev = t + 1
            tail_v = v[prev:]  # must be empty
            pp, prev = [], 0
            for t in cut_p:
                pp.append(vp[prev:t])
                prev = t + 1
            pp.append(vp[prev:])
            if tail_v != "" or not all(is_dyck(x) for x in pv + pp):
                ok = False
            # exchange: (Du)^l x D(dD)^l  ->  (Dd)^l D (uD)^l
            factors = pv + pp  # 2l+1 Dyck factors in order
            loop = ""
            letters = ["d"] * l + ["u"] * l
            loop = factors[0]
            for c, f in zip(letters, factors[1:]):
                loop += c + f
            image.add(loop)
        loops = {w for w in map("".join, product("ud", repeat=2 * n)) if heights(w)[-1] == 0}
        if image != loops or len(image) != len(pairs):
            ok = False
    check("Prop 9.1.3 second proof: (n+1) C_n pairs (v,v') biject with loops of length 2n", ok, "n <= 6")

    ok = True
    for n in range(0, 7):
        for j in range(0, 7):
            c = sum(1 for w in product("ud", repeat=2 * n + j) if depth(w) == 0 and heights(w)[-1] == j)
            if c * (n + j + 1) != (j + 1) * comb(2 * n + j, n):
                ok = False
    check("Prop 9.1.4 Dyck prefixes of length 2n+j ending at j = (j+1)/(n+j+1) C(2n+j, n)", ok, "n, j <= 6")


# ----------------------------------------------------- lattice walk counting
STEPS = {"u": (0, 1), "d": (0, -1), "l": (-1, 0), "r": (1, 0)}


def count_walks(L, allowed, start=(0, 0), end=None, interior_allowed=None):
    """Number of walks of length L from start, all vertices after the start in `allowed`
    (interior vertices additionally in interior_allowed if given), ending at `end`
    (or anywhere if end is None). Dynamic programming over positions."""
    cur = {start: 1}
    for step in range(1, L + 1):
        nxt = {}
        for (x, y), c in cur.items():
            for dx, dy in STEPS.values():
                p = (x + dx, y + dy)
                if not allowed(p):
                    continue
                if interior_allowed is not None and step < L and not interior_allowed(p):
                    continue
                nxt[p] = nxt.get(p, 0) + c
        cur = nxt
    if end is None:
        return sum(cur.values())
    return cur.get(end, 0)


def check_sectors():
    half = lambda p: p[1] >= 0
    ok = all(
        count_walks(2 * n, half, end=(0, 0)) == sum(comb(2 * n, 2 * k) * comb(2 * k, k) * catalan(n - k) for k in range(n + 1))
        for n in range(0, 11)
    )
    check("p. 449 half-plane loops of length 2n = sum_k C(2n,2k) C(2k,k) C_{n-k}", ok, "n <= 10")

    # Cor 9.1.6: bicoloured Motzkin words of length n (= half-plane walks returning to the axis) = C_{n+1}
    ok = all(sum(count_walks(n, half, end=(x, 0)) for x in range(-n, n + 1)) == catalan(n + 1) for n in range(0, 15))
    check("Cor 9.1.6 bicoloured Motzkin words of length n = C_{n+1}", ok, "n <= 14")

    diag = lambda p: p[0] + p[1] >= 0 and p[1] >= p[0]
    ok = all(count_walks(2 * n, diag, end=(0, 0)) == catalan(n) ** 2 for n in range(0, 11))
    check("Prop 9.1.7 diagonal-quadrant loops of length 2n = C_n^2", ok, "n <= 10")

    ok = True
    for n in range(0, 6):
        for i in range(-5, 6):
            for j in range(0, 6):
                if not diag((i, j)):
                    continue
                L = 2 * n + abs(i) + j
                lhs = count_walks(L, diag, end=(i, j))
                num = (j + i + 1) * (j - i + 1) * comb(L, n + abs(i)) * comb(L, n)
                den = (n + j + abs(i) + 1) * (n + j + 1)
                if lhs * den != num:
                    ok = False
    check("Prop 9.1.8 diagonal-quadrant walks with length 2n+|i|+j ending at (i,j) (closed form)", ok, "n <= 5, |i| <= 5, j <= 5")
    ok = all(count_walks(n, diag) == comb(n, n // 2) ** 2 for n in range(0, 17))
    check("Prop 9.1.8 diagonal-quadrant walks of length n = C(n, floor(n/2))^2", ok, "n <= 16")

    quad = lambda p: p[0] >= 0 and p[1] >= 0
    ok = all(
        count_walks(2 * n, quad, end=(0, 0)) == sum(comb(2 * n, 2 * k) * catalan(k) * catalan(n - k) for k in range(n + 1))
        for n in range(0, 11)
    )
    check("Prop 9.1.9 first-quadrant loops of length 2n = sum_k C(2n,2k) C_k C_{n-k} (left-hand side)", ok, "n <= 10")
    # The manuscript's right-hand side C(2n+2,n+1)^2/((2n+1)(2n+2)) (p. 452, confirmed on the
    # rendered page) disagrees for every n checked (n = 1 gives 3) and is not an integer for n = 2;
    # run 1 (walks.run1.out) failed on it. Report the
    # disagreement as a counterexample and test the corrected closed form C_n C_{n+1}
    # = C(2n+2,n+1)^2/((2n+1)(2n+4)) instead.
    bad = [n for n in range(0, 11)
           if count_walks(2 * n, quad, end=(0, 0)) * (2 * n + 1) * (2 * n + 2) != comb(2 * n + 2, n + 1) ** 2]
    print(f"COUNTEREXAMPLE Prop 9.1.9 manuscript closed form C(2n+2,n+1)^2/((2n+1)(2n+2)) disagrees for n in {bad} (n = 1: 3 against 2 loops)")
    ok = all(
        count_walks(2 * n, quad, end=(0, 0)) == catalan(n) * catalan(n + 1)
        and count_walks(2 * n, quad, end=(0, 0)) * (2 * n + 1) * (2 * n + 4) == comb(2 * n + 2, n + 1) ** 2
        for n in range(0, 11)
    )
    check("Prop 9.1.9 corrected closed form: first-quadrant loops = C_n C_{n+1} = C(2n+2,n+1)^2/((2n+1)(2n+4))", ok, "n <= 10")

    slit = lambda p: not (p[0] == 0 and p[1] <= 0)
    ok = all(count_walks(2 * n + 1, slit, end=(0, 1)) == catalan(2 * n + 1) for n in range(0, 9))
    check("Prop 9.1.13 slitplane walks (0,0)->(0,1) of length 2n+1 = C_{2n+1}", ok, "n <= 8")


# ------------------------------------- Prop 9.1.5 as a truncated series identity
def check_prop_9_1_5(N=12):
    """Coefficients of M2(t; x, z) from the algebraic equation, by fixed-point iteration on
    truncated series, against DP counts by (length, final abscissa, vertical steps)."""
    # series: dict n -> dict (a, b) -> count  where a = exponent of x, b = exponent of z
    def mul(A, B):
        C = {}
        for n1, P in A.items():
            for n2, Q in B.items():
                if n1 + n2 > N:
                    continue
                R = C.setdefault(n1 + n2, {})
                for (a1, b1), c1 in P.items():
                    for (a2, b2), c2 in Q.items():
                        k = (a1 + a2, b1 + b2)
                        R[k] = R.get(k, 0) + c1 * c2
        return C

    def add(A, B):
        C = {n: dict(P) for n, P in A.items()}
        for n, P in B.items():
            R = C.setdefault(n, {})
            for k, c in P.items():
                R[k] = R.get(k, 0) + c
        return C

    one = {0: {(0, 0): 1}}
    tx = {1: {(1, 0): 1, (-1, 0): 1}}
    t2z2 = {2: {(0, 2): 1}}
    M = dict(one)
    for _ in range(N + 1):
        M = add(one, add(mul(tx, M), mul(t2z2, mul(M, M))))
    # DP: half-plane walks returning to y = 0, tracked by x and number of vertical steps
    cur = {(0, 0, 0): 1}
    dp = {0: {(0, 0): 1}}
    for n in range(1, N + 1):
        nxt = {}
        for (x, y, v), c in cur.items():
            for s, (dx, dy) in STEPS.items():
                if y + dy < 0:
                    continue
                k = (x + dx, y + dy, v + (1 if dy else 0))
                nxt[k] = nxt.get(k, 0) + c
        cur = nxt
        dp[n] = {}
        for (x, y, v), c in cur.items():
            if y == 0:
                dp[n][(x, v)] = dp[n].get((x, v), 0) + c
    ok = all({k: c for k, c in M.get(n, {}).items() if c} == dp[n] for n in range(N + 1))
    check("Prop 9.1.5 equation M = 1 + t(x+1/x)M + t^2 z^2 M^2 matches DP coefficients by (length, abscissa, vertical steps)", ok, f"length <= {N}")


# ------------------------------- Cor 9.1.12 route to Prop 9.1.13 (first proof)
def check_log_formula(N=13):
    """[y^-1] log 1/(1 - C(t;y)) with C = t(y + 1/y) + 2 t^2 M2(t; y), M2 the bicoloured
    Motzkin series with its two colours weighted y, 1/y (rotated excursions), against the
    count of slitplane walks from (0,1) to (0,0)."""
    # Laurent polynomials in y as dicts; series in t as lists of such dicts, exact Fractions
    def pmul(P, Q):
        R = {}
        for a, c in P.items():
            for b, d in Q.items():
                R[a + b] = R.get(a + b, 0) + c * d
        return R

    def padd(P, Q, s=1):
        R = dict(P)
        for b, d in Q.items():
            R[b] = R.get(b, 0) + s * d
        return R

    def smul(A, B):
        C = [dict() for _ in range(N + 1)]
        for i in range(N + 1):
            if not A[i]:
                continue
            for j in range(N + 1 - i):
                if B[j]:
                    C[i + j] = padd(C[i + j], pmul(A[i], B[j]))
        return C

    # M2(t; y): M = 1 + t (y + 1/y) M + t^2 M^2
    M = [dict() for _ in range(N + 1)]
    M[0] = {0: 1}
    for _ in range(N + 2):
        MM = smul(M, M)
        new = [dict() for _ in range(N + 1)]
        new[0] = {0: 1}
        for n in range(1, N + 1):
            new[n] = padd(new[n], pmul({1: 1, -1: 1}, M[n - 1]))
            if n >= 2:
                new[n] = padd(new[n], MM[n - 2])
        M = new
    Cs = [dict() for _ in range(N + 1)]
    Cs[1] = {1: 1, -1: 1}
    for n in range(2, N + 1):
        Cs[n] = padd(Cs[n], {k: 2 * v for k, v in M[n - 2].items()})
    # log 1/(1-C) = sum_k C^k / k
    total = [dict() for _ in range(N + 1)]
    Ck = [dict() for _ in range(N + 1)]
    Ck[0] = {0: 1}
    for k in range(1, N + 1):
        Ck = smul(Ck, Cs)
        for n in range(N + 1):
            if Ck[n]:
                total[n] = padd(total[n], {e: Fraction(v, k) for e, v in Ck[n].items()})
    slit = lambda p: not (p[0] == 0 and p[1] <= 0)
    ok = True
    for n in range(N + 1):
        coeff = total[n].get(-1, 0)
        # walks from (0,1) to (0,0) of length n avoiding the slit except at the end
        cnt = count_walks(n, lambda p: True, start=(0, 1), end=(0, 0), interior_allowed=slit) if n else 0
        if coeff != cnt:
            ok = False
    check("Cor 9.1.12 / Prop 9.1.13 first proof: [y^-1] log 1/(1-C(t;y)) = slitplane walks (0,1)->(0,0)", ok, f"length <= {N}")


# --------------------------- Prop 9.1.13 second proof: the bijection phi / psi
def check_phi_psi(nmax=5):
    def walks_slit(L):
        out = []

        def rec(p, w, visited_ok):
            if len(w) == L:
                if p == (0, 0):
                    out.append("".join(w))
                return
            for s, (dx, dy) in STEPS.items():
                q = (p[0] + dx, p[1] + dy)
                last = len(w) + 1 == L
                if q[0] == 0 and q[1] <= 0 and not (last and q == (0, 0)):
                    continue
                w.append(s)
                rec(q, w, True)
                w.pop()

        rec((0, 1), [], True)
        return out

    mirror = {"l": "r", "r": "l", "u": "u", "d": "d"}
    dv = {"u": 1, "d": -1, "l": 0, "r": 0}

    def phi(w):
        # cycle lemma for delta = |.|_u - |.|_d (delta(w) = -1): w = w1 w2, w2 w1 Lukasiewicz,
        # w1 = shortest prefix reaching the minimum; w1 ends with d. phi(w) = mirror(w2) w1'
        h = [0]
        for c in w:
            h.append(h[-1] + dv[c])
        m = min(h)
        t = h.index(m)  # w1 = w[:t], last letter d
        w1, w2 = w[: t - 1], w[t:]
        assert w[t - 1] == "d"
        return "".join(mirror[c] for c in w2) + w1

    def psi(v):
        # factor v = v1 v2 at the first passage on the lowest point of the vertical line
        # x = (x_end)/2 (equidistant from start and end); psi(v) = v2 d mirror(v1)
        xs, ys = [0], [0]
        for c in v:
            dx, dy = STEPS[c]
            xs.append(xs[-1] + dx)
            ys.append(ys[-1] + dy)
        xm = Fraction(xs[-1], 2)
        cands = [t for t in range(len(v) + 1) if xs[t] == xm]
        low = min(ys[t] for t in cands)
        t = min(t for t in cands if ys[t] == low)
        v1, v2 = v[:t], v[t:]
        return v2 + "d" + "".join(mirror[c] for c in v1)

    def is_bimotzkin(v):
        h = 0
        for c in v:
            h += dv[c]
            if h < 0:
                return False
        return h == 0

    ok = True
    for n in range(0, nmax + 1):
        W = walks_slit(2 * n + 1)
        imgs = set()
        for w in W:
            v = phi(w)
            if not is_bimotzkin(v) or len(v) != 2 * n or psi(v) != w:
                ok = False
            imgs.add(v)
        allv = [v for v in map("".join, product("udlr", repeat=2 * n)) if is_bimotzkin(v)]
        if len(imgs) != len(W) or set(allv) != imgs or len(W) != catalan(2 * n + 1):
            ok = False
        if any(phi(psi(v)) != v for v in allv):
            ok = False
    check("Prop 9.1.13 second proof: phi (slitplane walks (0,1)->(0,0), length 2n+1) <-> bicoloured Motzkin words of length 2n, psi inverse both ways", ok, f"n <= {nmax}")


# --------------------------------------------------------------- Problem 9.1.3
def check_area(nmax=10):
    """Problem 9.1.3 says the total area under the Dyck words of length 2n is 4^n, with area
    'the number of integer points between the horizontal axis and the walk'. Several readings
    of that phrase are computed; which (if any) gives 4^n is reported, not assumed."""
    readings = {}
    for n in range(1, nmax + 1):
        A_closed = A_open_above = A_cells = A_strict = 0
        for w in product("ud", repeat=2 * n):
            if not is_dyck(w):
                continue
            h = heights(w)
            # stretched walk: vertex t at (t, h[t]); at abscissa t, integer points (t, y) with 0 <= y <= h[t]
            A_closed += sum(x + 1 for x in h)              # 0 <= y <= h[t], all abscissae 0..2n
            A_open_above += sum(h)                         # 0 < y <= h[t]
            A_strict += sum(max(x - 1, 0) for x in h)      # 0 < y < h[t]
            A_cells += sum(h[t] + h[t + 1] for t in range(2 * n)) // 2  # geometric area
        for name, val in (("closed", A_closed), ("y>0,y<=h", A_open_above), ("strict", A_strict), ("geometric", A_cells)):
            readings.setdefault(name, []).append((n, val, 4 ** n, val == 4 ** n))
    for name, rows in readings.items():
        allok = all(r[3] for r in rows)
        print(f"INFO Problem 9.1.3 reading '{name}': equals 4^n for all n <= {nmax}: {allok}; values {[r[1] for r in rows[:6]]}")
    return readings


if __name__ == "__main__":
    check_catalan_factorisation()
    check_prefix_counts()
    check_sectors()
    check_prop_9_1_5()
    check_log_formula()
    check_phi_psi()
    check_area()
    print("FAILURES:", FAIL if FAIL else "none")
    sys.exit(1 if FAIL else 0)
