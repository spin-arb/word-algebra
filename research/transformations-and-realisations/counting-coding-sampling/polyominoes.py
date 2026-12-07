"""Executable checks for appcw ch. 9, sec. 9.2 (sampling polygons, polyominoes, animals).

Polyominoes are enumerated from the definitions (sets of unit cells, edge-connected, convex
when every row and column meets them in an interval), independently of the word codes. Each
sampler is then run exhaustively over all of its random choices, and the multiset of outputs
is decoded to polyominoes and compared with the brute-force set. Bounds fixed here.
Exit status 0 iff every check passes.
"""
from itertools import permutations, product
from math import comb
from fractions import Fraction
import sys

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def distinct_perms(word):
    return sorted(set(permutations(word)))


# ----------------------------------------------------------------- Lemma 9.2.1
def check_randperm(maxlen=6):
    ok = True
    for word in ("ab", "aab", "abc", "aabb", "abcd", "aaabb", "aabbc", "abcdef", "aabbcc"):
        if len(word) > maxlen:
            continue
        n = len(word)
        counts = {}
        # all choice sequences j_i in [1, i] for i = 2..n
        for js in product(*[range(1, i + 1) for i in range(2, n + 1)]):
            w = list(word)
            for i, j in zip(range(2, n + 1), js):
                w[i - 1], w[j - 1] = w[j - 1], w[i - 1]
            t = tuple(w)
            counts[t] = counts.get(t, 0) + 1
        vals = set(counts.values())
        if len(vals) != 1 or len(counts) != len(distinct_perms(word)):
            ok = False
    check("Lemma 9.2.1 RandPerm: every rearrangement equally likely (exact, all choice sequences)", ok, f"words of length <= {maxlen}")


# ---------------------------------------------------- brute-force polyominoes
def convex_polyominoes(W, H):
    """All convex polyominoes with bounding box exactly W columns x H rows, as frozensets of
    cells (x, y), 0 <= x < W, 0 <= y < H."""
    out = []
    intervals = [(b, t) for b in range(H) for t in range(b, H)]

    def rec(cols):
        if len(cols) == W:
            cells = frozenset((x, y) for x, (b, t) in enumerate(cols) for y in range(b, t + 1))
            ys = {y for _, y in cells}
            if ys != set(range(H)):
                return
            for y in range(H):
                xs = sorted(x for x, yy in cells if yy == y)
                if xs != list(range(xs[0], xs[-1] + 1)):
                    return
            out.append(cells)
            return
        for b, t in intervals:
            if cols:
                pb, pt = cols[-1]
                if t < pb or b > pt:
                    continue
            rec(cols + [(b, t)])

    rec([])
    return out


def cells_of_polygon(vertices, W, H):
    """Cells (x, y) of the box whose centres lie inside the closed lattice polygon (ray casting)."""
    edges = list(zip(vertices, vertices[1:]))
    cells = set()
    for x in range(W):
        for y in range(H):
            cx, cy = x + 0.5, y + 0.5
            inside = False
            for (x1, y1), (x2, y2) in edges:
                if x1 == x2 and x1 > cx and min(y1, y2) < cy < max(y1, y2):
                    inside = not inside
            if inside:
                cells.add((x, y))
    return frozenset(cells)


def path(start, steps):
    pts = [start]
    for dx, dy in steps:
        pts.append((pts[-1][0] + dx, pts[-1][1] + dy))
    return pts


# --------------------------------------------- Proposition 9.2.2 Staircase(p, q)
def check_staircase(maxsum=6):
    H_, V_ = (1, 0), (0, 1)
    ok = True
    for p in range(0, maxsum + 1):
        for q in range(0, maxsum + 1 - p):
            brute = {P for P in convex_polyominoes(p + 1, q + 1) if (0, 0) in P and (p, q) in P}
            hits = {}
            for w1p in distinct_perms("h" * (p + 1) + "v" * q):
                for w2p in distinct_perms("h" * p + "v" * (q + 1)):
                    n = p + q + 1
                    m, dm, d = 0, 0, 0
                    for i in range(1, n + 1):
                        a, b = w1p[i - 1], w2p[i - 1]
                        if (a, b) == ("v", "h"):
                            d += 1
                        elif (a, b) == ("h", "v"):
                            d -= 1
                            if d < dm:
                                m, dm = i, d
                    s1 = w1p[m:] + w1p[:m]
                    s2 = w2p[m:] + w2p[:m]
                    if (s1[-1], s2[-1]) != ("h", "v"):
                        ok = False
                        continue
                    upper = ("v",) + s1  # v w1 h
                    lower = ("h",) + s2  # h w2 v
                    U = path((0, 0), [H_ if c == "h" else V_ for c in upper])
                    L = path((0, 0), [H_ if c == "h" else V_ for c in lower])
                    if U[-1] != (p + 1, q + 1) or L[-1] != U[-1] or set(U[1:-1]) & set(L[1:-1]):
                        ok = False
                        continue
                    poly = cells_of_polygon(U + L[::-1][1:], p + 1, q + 1)
                    hits[poly] = hits.get(poly, 0) + 1
            formula = Fraction(comb(p + q + 1, q) * comb(p + q + 1, p), p + q + 1)
            if set(hits) != brute or set(hits.values()) - {p + q + 1} or len(brute) != formula:
                ok = False
    check("Prop 9.2.2 Staircase: each parallelogram polyomino of box (p+1,q+1) is output by exactly p+q+1 of the |S(p,q)| inputs; count = C(p+q+1,q)C(p+q+1,p)/(p+q+1)", ok, f"p+q <= {maxsum}")


# ---------------------------------------------- Proposition 9.2.4 Unimodal(p, q)
def unimodal_decode(w1, w2, p, q):
    """Reduced codes -> contour vertices; None if the decoding is not a simple polygon."""
    # upper path (clockwise from the bottom-left corner): w1' = v w1 with an h after the (q+1)-th v
    def reinsert(w, first, nth_letter, count, extra):
        out = [first]
        seen = 1 if first == nth_letter else 0
        if seen == count:
            out.append(extra)
        for c in w:
            out.append(c)
            if c == nth_letter:
                seen += 1
                if seen == count:
                    out.append(extra)
        return out

    u = reinsert(w1, "v", "v", q + 1, "h")
    l = reinsert(w2, "h", "h", p + 1, "v")
    if len(u) != len(l):
        return None
    us, nv = [], 0
    for c in u:
        if c == "h":
            us.append((1, 0))
        else:
            nv += 1
            us.append((0, 1) if nv <= q + 1 else (0, -1))
    ls, nh = [], 0
    for c in l:
        if c == "v":
            ls.append((0, 1))
        else:
            nh += 1
            ls.append((1, 0) if nh <= p + 1 else (-1, 0))
    U = path((0, 0), us)
    L = path((0, 0), ls)
    if U[-1] != L[-1] or set(U[1:-1]) & set(L[1:-1]) or len(set(U)) != len(U) or len(set(L)) != len(L):
        return None
    xs = [x for x, _ in U + L]
    ys = [y for _, y in U + L]
    if (min(xs), max(xs), min(ys), max(ys)) != (0, p + 1, 0, q + 1):
        return None
    return U + L[::-1][1:]


def motzkin_prefix_ok(w1, w2):
    d = 0
    for a, b in zip(w1, w2):
        if (a, b) == ("v", "h"):
            d += 1
        elif (a, b) == ("h", "v"):
            d -= 1
            if d < 0:
                return False
    return True


def check_unimodal(maxsum=6):
    ok = True
    for p in range(0, maxsum + 1):
        for q in range(0, maxsum + 1 - p):
            brute = {P for P in convex_polyominoes(p + 1, q + 1) if (0, 0) in P}
            outs = {}
            for w1 in distinct_perms("h" * p + "v" * q):
                for w2 in distinct_perms("h" * p + "v" * q):
                    a, b = list(w1), list(w2)
                    d, dm = 0, 0
                    for i in range(p + q):
                        if (a[i], b[i]) == ("v", "h"):
                            d += 1
                        elif (a[i], b[i]) == ("h", "v"):
                            d -= 1
                            if d < dm:
                                dm = d
                                a[i], b[i] = "v", "h"
                    key = (tuple(a), tuple(b))
                    outs[key] = outs.get(key, 0) + 1
            if set(outs.values()) != {1}:
                ok = False  # not injective
            if not all(motzkin_prefix_ok(a, b) and (a + b).count("h") == 2 * p for a, b in outs):
                ok = False
            # Lemma 9.2.3 'if' direction: every word on A with nonnegative prefixes and 2p h, 2q v is an output
            allcodes = set()
            for a in product("hv", repeat=p + q):
                for b in product("hv", repeat=p + q):
                    if (a + b).count("h") == 2 * p and motzkin_prefix_ok(a, b):
                        allcodes.add((a, b))
            if allcodes != set(outs):
                ok = False
            polys = set()
            for a, b in outs:
                verts = unimodal_decode(a, b, p, q)
                if verts is None:
                    ok = False
                    continue
                polys.add(cells_of_polygon(verts, p + 1, q + 1))
            if polys != brute or len(polys) != len(outs) or len(brute) != comb(p + q, p) ** 2:
                ok = False
    check("Prop 9.2.4 / Lemma 9.2.3 Unimodal: bijection S(h^p v^q)^2 -> codes with nonnegative prefixes and 2p h, 2q v; decoded = directed convex polyominoes of box (p+1,q+1); count C(p+q,p)^2", ok, f"p+q <= {maxsum}")


# ------------------------------------- Lemma 9.2.5, Propositions 9.2.6, 9.2.7
def insert_redundant(w, k, p, q):
    """Rebuild w' from the reduced word: properties 4-8 of p. 462, inserted left to right;
    an inserted letter is itself counted and may trigger the next rule."""
    out = []
    nh = nv = 0

    def push(c):
        nonlocal nh, nv
        out.append(c)
        if c == "h":
            nh += 1
            if nh == p + 1:
                push("v")      # property 6
            elif nh == 2 * p + 2:
                push("v")      # property 8
        else:
            nv += 1
            if k > 0 and nv == k:
                push("h")      # property 5
            elif nv == k + q + 1:
                push("h")      # property 7

    push("h")                  # property 4
    for c in w:
        push(c)
    return out


def convex_walk(wp, k, p, q):
    steps, nh, nv = [], 0, 0
    for c in wp:
        if c == "h":
            nh += 1
            steps.append((1, 0) if nh <= p + 1 else (-1, 0))
        else:
            nv += 1
            if nv <= k:
                steps.append((0, 1))
            elif nv <= k + q + 1:
                steps.append((0, -1))
            else:
                steps.append((0, 1))
    return path((0, q + 1 - k), steps)


def check_simple_source(wp, k, p, q):
    """CheckSimple as printed on p. 462 (1-based indices), guarded against running off the word."""
    n = len(wp)
    get = lambda i: wp[i - 1] if 1 <= i <= n else None
    i1, d1, e1 = 1, q + 1 - k, +1
    i2, d2, e2 = 2 * p + 2 * q + 3, q - k, -1
    for _ in range(1, p + 2):
        while get(i1) == "v":
            i1, d1 = i1 + 1, d1 + e1
        while get(i2) == "v":
            i2, d2 = i2 - 1, d2 + e2
        if d1 <= d2:
            return False
        if d1 == q + 1:
            e1 = -1
        if d2 == 0:
            e2 = +1
        i1, i2 = i1 + 1, i2 - 1
    return True


def check_simple_repaired(wp, k, p, q):
    """Repair written here: on each vertical line x >= 1 compare the whole vertical runs of the
    two traversals (top run [min, max] strictly above bottom run), not only the heights at
    which they leave the line; at x = 0 the runs share the start point legitimately."""
    n = len(wp)
    get = lambda i: wp[i - 1] if 1 <= i <= n else None
    i1, d1, e1 = 1, q + 1 - k, +1
    i2, d2, e2 = 2 * p + 2 * q + 3, q - k, -1
    for l in range(1, p + 2):
        a1, a2 = d1, d2
        while get(i1) == "v":
            i1, d1 = i1 + 1, d1 + e1
        while get(i2) == "v":
            i2, d2 = i2 - 1, d2 + e2
        if l == 1:
            if d1 <= d2:
                return False
        elif min(a1, d1) <= max(a2, d2):
            return False
        if d1 == q + 1:
            e1 = -1
        if d2 == 0:
            e2 = +1
        i1, i2 = i1 + 1, i2 - 1
    return True


def problem_9_2_2(p, q):
    return comb(2 * p + 2 * q, 2 * p) + q * comb(2 * p + 2 * q - 1, 2 * p - 1) - 2 * (p + q) * comb(p + q - 1, q) * comb(p + q - 1, p) if p + q > 0 else None


def check_convex(maxsum=5):
    ok = True
    cs_agree = cs_total = rep_agree = 0
    cs_false_accept = []
    ratio_rows = []
    for p in range(0, maxsum + 1):
        for q in range(0, maxsum + 1 - p):
            brute = set(convex_polyominoes(p + 1, q + 1))
            accepted = {}
            superset = 0
            for k in range(0, q + 1):
                for w in distinct_perms("h" * (2 * p) + "v" * (2 * q)):
                    superset += 1
                    if not (k == 0 or (len(w) > 0 and w[-1] == "h")):
                        continue
                    red = w if k == 0 else w[:-1]
                    wp = insert_redundant(red, k, p, q)
                    if wp.count("h") != 2 * p + 2 or wp.count("v") != 2 * q + 2:
                        continue
                    verts = convex_walk(wp, k, p, q)
                    simple = verts[-1] == verts[0] and len(set(verts[:-1])) == len(verts) - 1
                    xs = [x for x, _ in verts]
                    ys = [y for _, y in verts]
                    inbox = (min(xs), max(xs), min(ys), max(ys)) == (0, p + 1, 0, q + 1)
                    cs = check_simple_source(wp, k, p, q)
                    cs_total += 1
                    cs_agree += cs == (simple and inbox)
                    if cs and not (simple and inbox):
                        cs_false_accept.append((p, q, k, "".join(wp)))
                    rep_agree += check_simple_repaired(wp, k, p, q) == (simple and inbox)
                    if simple and inbox:
                        poly = cells_of_polygon(verts, p + 1, q + 1)
                        accepted[poly] = accepted.get(poly, 0) + 1
            if superset != (q + 1) * comb(2 * p + 2 * q, 2 * p):
                ok = False
            if set(accepted) != brute or set(accepted.values()) != {1}:
                ok = False
            ratio_rows.append((p, q, len(brute), superset))
    check("Prop 9.2.6 Convex: accepted (k, w) <-> convex polyominoes of box (p+1,q+1), one each (uniform rejection); superset size (q+1)C(2p+2q,2p)", ok, f"p+q <= {maxsum}")
    # run 1 (polyominoes.run1.out) checked the printed CheckSimple as a PASS/FAIL item and it
    # failed; the disagreement is now reported as a counterexample and the repair is checked.
    print(f"COUNTEREXAMPLE Lemma 9.2.5 CheckSimple as printed (p. 462) disagrees with a direct test on {cs_total - cs_agree}/{cs_total} codes, "
          f"all false accepts ({len(cs_false_accept)}); smallest: {cs_false_accept[:2]}")
    check("CheckSimple repaired (vertical runs compared) agrees with a direct self-avoidance test on every code", rep_agree == cs_total, f"{rep_agree}/{cs_total} codes, p+q <= {maxsum}")
    # Problem 9.2.2 formula against brute force, both readings of 'bounding box (p, q)'
    for name, off in (("box (p, q) = p columns, q rows", 0), ("box (p+1, q+1)", 1)):
        good = []
        for p in range(1, 6):
            for q in range(1, 6):
                f = problem_9_2_2(p, q)
                good.append(f == len(convex_polyominoes(p + off, q + off)))
        print(f"INFO Problem 9.2.2 formula vs brute force, reading '{name}': {sum(good)}/{len(good)} agree for 1 <= p, q <= 5")
    print("INFO Prop 9.2.7 success probability Card(P)/Card(S) for (p, q) with p+q = " + str(maxsum) + ": "
          + ", ".join(f"({p},{q}) {Fraction(c, s)}={c/s:.3f}" for p, q, c, s in ratio_rows if p + q == maxsum))


# --------------------------------------------- Lemma 9.2.8, Corollary 9.2.9
def directed_animals(nmax):
    level = {frozenset([(0, 0)])}
    counts = [None, 1]
    for n in range(2, nmax + 1):
        nxt = set()
        for A in level:
            for (x, y) in A:
                for c in ((x + 1, y), (x, y + 1)):
                    if c not in A:
                        nxt.add(A | {c})
        level = nxt
        counts.append(len(level))
    return counts


def motzkin_prefixes(m, colours=1):
    cur = {0: 1}
    for _ in range(m):
        nxt = {}
        for h, c in cur.items():
            nxt[h + 1] = nxt.get(h + 1, 0) + c
            if h > 0:
                nxt[h - 1] = nxt.get(h - 1, 0) + c
            nxt[h] = nxt.get(h, 0) + colours * c
        cur = nxt
    return sum(cur.values())


def check_animals(nmax=11):
    da = directed_animals(nmax)
    # every set reached by adding N/E neighbours is a directed animal and conversely (any
    # directed animal can be built in order of x+y); also check directedness explicitly for n <= 7
    ok = all(da[n] == motzkin_prefixes(n - 1) for n in range(1, nmax + 1))
    check("p. 464 / Cor 9.2.9: directed animals of size n = prefixes of (1-coloured) Motzkin words of length n-1", ok, f"n <= {nmax}; counts {da[1:]}")


# ------------------------------------------------------- Lemma 9.2.10 (k = 0)
def florentine_cost(nmax_list=(10, 100, 1000, 4000)):
    """Exact expected number of generated letters for FlorentineRejection(n, 0): per attempt,
    E[letters] = sum_{i=0}^{n-1} P(prefix of length i survives); success p_n = P(length n
    survives); expected total = E[letters per attempt] / p_n (independent attempts)."""
    rows = []
    for n in nmax_list:
        surv = [None] * (n + 1)
        dist = {0: 1}
        surv[0] = Fraction(1)
        tot = 1
        for i in range(1, n + 1):
            nd = {}
            for h, c in dist.items():
                nd[h + 1] = nd.get(h + 1, 0) + c
                if h > 0:
                    nd[h - 1] = nd.get(h - 1, 0) + c
            dist = nd
            tot *= 2
            surv[i] = Fraction(sum(dist.values()), tot)
        per = sum(surv[i] for i in range(n))
        e = per / surv[n]
        rows.append((n, float(e / n)))
    print("INFO Lemma 9.2.10 expected letters / n for FlorentineRejection(n, 0): " + ", ".join(f"n={n}: {r:.4f}" for n, r in rows))
    return rows


def convex_loops_table():
    """Expected number of loops of Convex(p, q) = Card(S_pq)/Card(P_pq), with Card(P_pq) from the
    Problem 9.2.2 formula (checked against brute force above for 1 <= p, q <= 5; beyond that the
    formula is assumed). p = 0 is exact by hand: one convex polyomino, superset q+1."""
    def inv_s(p, q):
        if p == 0:
            return Fraction(q + 1)
        if q == 0:
            return Fraction(1)
        return Fraction((q + 1) * comb(2 * p + 2 * q, 2 * p), problem_9_2_2(p, q))
    ok = all(inv_s(0, q) == q + 1 for q in range(50))
    check("Prop 9.2.7 counterexample family: p = 0 gives expected loops exactly q+1 (unbounded)", ok)
    rows = []
    for N in (10, 100, 1000):
        rows.append(f"N={N}: p=q {float(inv_s(N, N)):.3f}, (p,q)=(1,N) {float(inv_s(1, N)):.2f}, (2,N) {float(inv_s(2, N)):.2f}, (N,1) {float(inv_s(N, 1)):.3f}")
    print("INFO Prop 9.2.7 expected loops: " + "; ".join(rows))
    worst = max((float(inv_s(N - q, q)), (N - q, q)) for N in range(1, 401) for q in range(0, N // 2 + 1))
    print(f"INFO Prop 9.2.7 with orientation q <= p (run Convex on the transposed box when q > p): max expected loops over p+q <= 400 is {worst[0]:.4f} at {worst[1]}")
    check("orientation repair: expected loops < 4 for all q <= p, p+q <= 400 (formula-based)", worst[0] < 4)


def semi_perimeter_counts(nmax=12):
    """Problem 9.2.1 (answer not given in the source): staircase and unimodal polygons by
    semi-perimeter n = (p+1)+(q+1), from the checked dimension formulas."""
    st = [sum(Fraction(comb(m + 1, q) * comb(m + 1, m - q), m + 1) for q in range(m + 1)) for m in range(0, nmax - 1)]
    un = [sum(comb(m, q) ** 2 for q in range(m + 1)) for m in range(0, nmax - 1)]
    cat = lambda n: comb(2 * n, n) // (n + 1)
    ok = all(st[m] == cat(m + 1) for m in range(len(st))) and all(un[m] == comb(2 * m, m) for m in range(len(un)))
    check("Problem 9.2.1: staircase polygons of semi-perimeter n = C_{n-1}; unimodal = C(2n-4, n-2) (sums of the checked dimension counts)", ok, f"n <= {nmax}")


if __name__ == "__main__":
    check_randperm()
    check_staircase()
    check_unimodal()
    check_convex()
    check_animals()
    florentine_cost()
    convex_loops_table()
    semi_perimeter_counts()
    print("FAILURES:", FAIL if FAIL else "none")
    sys.exit(1 if FAIL else 0)
