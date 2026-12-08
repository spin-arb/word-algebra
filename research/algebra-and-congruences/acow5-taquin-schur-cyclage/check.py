"""Exhaustive finite checks for acow ch. 5 secs. 5.4-5.6 (frozen rule in log.md).

Words are tuples over 1..n. A tableau is a tuple of rows, bottom row first
(French notation); its reading word lists the rows from the top row down.
Finite checks are computational evidence only, never proofs.
Run: python3 check.py  (prints one line per check; exits 1 on any failure)
"""
import itertools
import sys
from collections import Counter, defaultdict
from functools import lru_cache

FAIL = []


def report(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip(), flush=True)
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- tableaux

def insert(tab, x):
    tab = [list(r) for r in tab]
    r = 0
    while True:
        if r == len(tab):
            tab.append([x])
            return tab, r
        row = tab[r]
        for i, y in enumerate(row):
            if y > x:
                row[i], x = x, y
                break
        else:
            row.append(x)
            return tab, r
        r += 1


def freeze(tab):
    return tuple(tuple(r) for r in tab)


@lru_cache(maxsize=None)
def PQ(w):
    tab, rec = [], []
    for k, x in enumerate(w, 1):
        tab, r = insert(tab, x)
        while len(rec) <= r:
            rec.append([])
        rec[r].append(k)
    return freeze(tab), freeze(rec)


def P(w):
    return PQ(tuple(w))[0]


def Q(w):
    return PQ(tuple(w))[1]


def reading(t):
    return tuple(x for row in reversed(t) for x in row)


def shape(t):
    return tuple(len(r) for r in t)


def ev(w, n):
    c = [0] * n
    for x in w:
        c[x - 1] += 1
    return tuple(c)


def words(n, m):
    return itertools.product(range(1, n + 1), repeat=m)


def partitions(m, maxpart=None):
    if maxpart is None:
        maxpart = m
    if m == 0:
        yield ()
        return
    for k in range(min(m, maxpart), 0, -1):
        for rest in partitions(m - k, k):
            yield (k,) + rest


@lru_cache(maxsize=None)
def tableaux(lam, n):
    """All semistandard tableaux of shape lam over 1..n (rows bottom first)."""
    out = []
    cells = [(r, c) for r in range(len(lam)) for c in range(lam[r])]

    def rec(i, t):
        if i == len(cells):
            out.append(freeze(t))
            return
        r, c = cells[i]
        lo = 1
        if c > 0:
            lo = max(lo, t[r][c - 1])
        if r > 0:
            lo = max(lo, t[r - 1][c] + 1)
        for x in range(lo, n + 1):
            t[r].append(x)
            rec(i + 1, t)
            t[r].pop()

    rec(0, [[] for _ in lam])
    return tuple(out)


def std_tableaux(lam):
    m = sum(lam)
    return tuple(t for t in tableaux(lam, m) if sorted(reading(t)) == list(range(1, m + 1)))


def knuth_neighbours(w):
    w = list(w)
    for i in range(len(w) - 2):
        x, y, z = w[i], w[i + 1], w[i + 2]
        # K1: xzy <-> zxy for x <= y < z ; K2: yxz <-> yzx for x < y <= z
        for u, v in rewrites(x, y, z):
            yield tuple(w[:i] + list(v) + w[i + 3:])


def rewrites(p, q, r):
    """Knuth rewrites of the factor pqr."""
    out = []
    # xzy <-> zxy, x <= y < z
    if p <= r < q:  # pqr = x z y  -> z x y
        out.append(((p, q, r), (q, p, r)))
    if q <= r < p:  # pqr = z x y -> x z y
        out.append(((p, q, r), (q, p, r)))
    # yxz <-> yzx, x < y <= z
    if q < p <= r:  # pqr = y x z -> y z x
        out.append(((p, q, r), (p, r, q)))
    if r < p <= q:  # pqr = y z x -> y x z
        out.append(((p, q, r), (p, r, q)))
    return out


# ------------------------------------------------- crystal operators (p. 160)

def unpaired(w, i):
    """Positions of letters i, i+1 left after iterated bracketing of factors (i+1) i."""
    stack_b = []  # unmatched i+1 positions awaiting a later i
    free_a = []
    for k, x in enumerate(w):
        if x == i + 1:
            stack_b.append(k)
        elif x == i:
            if stack_b:
                stack_b.pop()
            else:
                free_a.append(k)
    return free_a, stack_b  # remaining word is i^r (i+1)^s, a's before b's


def e_op(w, i):
    a, b = unpaired(w, i)
    if not b:
        return None
    w = list(w)
    w[b[0]] = i
    return tuple(w)


def f_op(w, i):
    a, b = unpaired(w, i)
    if not a:
        return None
    w = list(w)
    w[a[-1]] = i + 1
    return tuple(w)


def sigma(w, i):
    a, b = unpaired(w, i)
    pos = a + b
    r, s = len(a), len(b)
    w = list(w)
    for k, p in enumerate(pos):
        w[p] = i if k < s else i + 1
    return tuple(w)


def is_yamanouchi(w, n):
    c = [0] * (n + 2)
    for x in reversed(w):
        c[x] += 1
        if x > 1 and c[x] > c[x - 1]:
            return False
    return True


def gamma(w):
    return tuple(w[1:]) + tuple(w[:1]) if w else w


# ------------------------------------------------------------- cocharge

def to_dominant(w, n):
    """Apply sigma_i's (bubble sort on evaluation) until evaluation is a partition."""
    w = tuple(w)
    changed = True
    while changed:
        changed = False
        e = ev(w, n)
        for i in range(1, n):
            if e[i - 1] < e[i]:
                w = sigma(w, i)
                changed = True
                break
    return w


def to_dominant_alt(w, n):
    """A different sequence of sigma_i: largest index first."""
    w = tuple(w)
    changed = True
    while changed:
        changed = False
        e = ev(w, n)
        for i in range(n - 1, 0, -1):
            if e[i - 1] < e[i]:
                w = sigma(w, i)
                changed = True
                break
    return w


def coch_dominant(w, leftward=True):
    """Circular labelling of p. 165 on a word of partition evaluation.
    leftward=True scans from the point at infinity (after the last letter) towards the left."""
    m = len(w)
    labelled = [None] * m
    order = list(range(m - 1, -1, -1)) if leftward else list(range(m))
    while any(l is None for l in labelled):
        # step 1: first unlabelled 1 from infinity
        pos = next(p for p in order if labelled[p] is None and w[p] == 1)
        labelled[pos] = 0
        lab = 0
        letter = 1
        while True:
            letter += 1
            idx = order.index(pos)
            found = None
            crossed = False
            for k in range(1, m + 1):
                j = idx + k
                if j >= m:
                    crossed = True
                p = order[j % m]
                if labelled[p] is None and w[p] == letter:
                    found = p
                    break
            if found is None:
                break
            lab = lab if crossed else lab + 1
            labelled[found] = lab
            pos = found
    return sum(labelled)


def coch(w, n, leftward=True):
    return coch_dominant(to_dominant(w, n), leftward)


def n_of(mu):
    return sum(i * x for i, x in enumerate(sorted(mu, reverse=True)))


# ------------------------------------------- symmetric polynomials (independent)

def schur_poly(lam, N):
    poly = Counter()
    for t in tableaux(lam, N):
        poly[ev(reading(t), N)] += 1
    return poly


def poly_mul(a, b):
    out = Counter()
    for ea, ca in a.items():
        for eb, cb in b.items():
            out[tuple(x + y for x, y in zip(ea, eb))] += ca * cb
    return out


def schur_expand(poly, N):
    """Extract Schur coefficients from a symmetric polynomial in N variables."""
    poly = Counter({k: v for k, v in poly.items() if v})
    out = {}
    while poly:
        doms = [e for e in poly if all(e[i] >= e[i + 1] for i in range(N - 1))]
        top = max(doms)
        c = poly[top]
        lam = tuple(x for x in top if x)
        out[lam] = c
        for e, v in schur_poly(lam, N).items():
            poly[e] -= c * v
            if poly[e] == 0:
                del poly[e]
    return out


@lru_cache(maxsize=None)
def lr_independent(lam, mu):
    N = len(lam) + len(mu)
    if N == 0:
        return {(): 1}
    return schur_expand(poly_mul(schur_poly(lam, N), schur_poly(mu, N)), N)


# ------------------------------------------ Kostka-Foulkes via Lusztig formula

def kostant_q(gamma_vec):
    """q-Kostant partition function as dict {power: coeff} for vector in root lattice."""
    n = len(gamma_vec)
    roots = [(i, j) for i in range(n) for j in range(i + 1, n)]

    @lru_cache(maxsize=None)
    def rec(vec, k):
        if all(v == 0 for v in vec):
            return ((0, 1),)
        if k == len(roots):
            return ()
        i, j = roots[k]
        out = Counter()
        v = list(vec)
        c = 0
        while True:
            for p, cf in rec(tuple(v), k + 1):
                out[p + c] += cf
            v[i] -= 1
            v[j] += 1
            c += 1
            # feasibility: partial sums must stay nonnegative
            s = 0
            ok = True
            for x in v:
                s += x
                if s < 0:
                    ok = False
                    break
            if not ok:
                break
        return tuple(sorted(out.items()))

    s = 0
    for x in gamma_vec:
        s += x
        if s < 0:
            return Counter()
    if s != 0:
        return Counter()
    return Counter(dict(rec(tuple(gamma_vec), 0)))


def kostka_foulkes(lam, mu, n):
    lam = tuple(lam) + (0,) * (n - len(lam))
    mu = tuple(mu) + (0,) * (n - len(mu))
    rho = tuple(n - 1 - i for i in range(n))
    out = Counter()
    for perm in itertools.permutations(range(n)):
        sgn = 1
        for a in range(n):
            for b in range(a + 1, n):
                if perm[a] > perm[b]:
                    sgn = -sgn
        lr = [lam[i] + rho[i] for i in range(n)]
        wv = [lr[perm[i]] for i in range(n)]
        g = [wv[i] - mu[i] - rho[i] for i in range(n)]
        for p, c in kostant_q(g).items():
            out[p] += sgn * c
    return Counter({k: v for k, v in out.items() if v})


# ====================================================================== checks

def S1():
    ok = True
    cnt = 0
    for n in (1, 2, 3):
        for deg in range(0, 6):
            evs = [e for e in itertools.product(range(deg + 1), repeat=n) if sum(e) == deg]
            # Kostka numbers
            K = {}
            for lam in partitions(deg):
                if len(lam) > n:
                    continue
                c = Counter(ev(reading(t), n) for t in tableaux(lam, n))
                K[lam] = c
            for a in evs:
                for b in evs:
                    # count N-matrices with row sums a, column sums b
                    def mats(rows, cols):
                        if not rows:
                            return 1 if all(c == 0 for c in cols) else 0
                        r0 = rows[0]
                        tot = 0
                        for v in itertools.product(*[range(min(r0, c) + 1) for c in cols]):
                            if sum(v) == r0:
                                tot += mats(rows[1:], tuple(c - x for c, x in zip(cols, v)))
                        return tot
                    lhs = mats(tuple(a), tuple(b))
                    rhs = sum(K[l][a] * K[l][b] for l in K)
                    cnt += 1
                    ok &= lhs == rhs
    report("S1 Cauchy identity 5.4.2 (matrices vs pairs of tableaux)", ok, f"{cnt} evaluation pairs")


def S2():
    ok = True
    for n in range(1, 5):
        for m in range(0, 8):
            tot = 0
            for lam in partitions(m):
                if len(lam) <= n:
                    tot += len(std_tableaux(lam)) * len(tableaux(lam, n))
            ok &= tot == n ** m
    report("S2 n^m = sum f^lam #Tab(lam,n,m)", ok, "n<=4, m<=7")


def S3():
    ok = True
    cnt = 0
    for n in range(2, 5):
        for k in range(1, n):
            for m in range(0, 8 if n <= 3 else 7):
                classes = defaultdict(set)
                for w in words(n, m):
                    w1 = tuple(x for x in w if x <= k)
                    w2 = tuple(x for x in w if x > k)
                    classes[(P(w1), P(w2))].add(w)
                for key, S in classes.items():
                    for w in S:
                        for v in knuth_neighbours(w):
                            cnt += 1
                            if v not in S:
                                ok = False
                    # also: S is a union of P-fibres
                Pf = defaultdict(set)
                for key, S in classes.items():
                    for w in S:
                        Pf[P(w)].add(key)
                ok &= all(len(v) == 1 for v in Pf.values())
    report("S3 Theorem 5.4.3 shuffle of plactic classes is saturated", ok, f"{cnt} Knuth moves")


def S4():
    ok = True
    cnt = 0
    for n in range(1, 5):
        for tot in range(0, 7):
            for a in range(0, tot + 1):
                for lam in partitions(a):
                    for mu in partitions(tot - a):
                        TL = tableaux(lam, n) if len(lam) <= n else ()
                        TM = tableaux(mu, n) if len(mu) <= n else ()
                        prod1 = Counter(P(reading(t1) + reading(t2)) for t1 in TL for t2 in TM)
                        prod2 = Counter(P(reading(t2) + reading(t1)) for t1 in TL for t2 in TM)
                        ok &= prod1 == prod2
                        lr = lr_independent(lam, mu)
                        for nu in partitions(tot):
                            if len(nu) > n:
                                continue
                            for t in tableaux(nu, n):
                                cnt += 1
                                if prod1.get(t, 0) != lr.get(nu, 0):
                                    ok = False
                        # no tableau outside the predicted shapes
                        ok &= all(shape(t) in lr for t in prod1)
    report("S4 Theorem 5.4.5 plactic LR: commutation and factorisation counts = c (independent)", ok,
           f"{cnt} (lam,mu,t) instances")


def S5():
    ok = True
    m_checked = 0
    for p in range(0, 4):
        for q in range(0, 4):
            if p + q > 6:
                continue
            for n in (2, 3):
                cls = defaultdict(set)
                for w in words(n, p + q):
                    cls[Q(w)].add(w)
                for lam in partitions(p):
                    for t1 in std_tableaux(lam):
                        for mu in partitions(q):
                            for t2 in std_tableaux(mu):
                                S = {w for w in words(n, p + q) if Q(w[:p]) == t1 and Q(w[p:]) == t2}
                                # predicted index set
                                shifted = tuple(tuple(x + p for x in r) for r in t2)
                                pred = set()
                                for nu in partitions(p + q):
                                    for t in std_tableaux(nu):
                                        r1 = tuple(tuple(x for x in r if x <= p) for r in t)
                                        r1 = tuple(r for r in r1 if r)
                                        w2 = tuple(x for x in reading(t) if x > p)
                                        if r1 == t1 and P(w2) == shifted:
                                            pred.add(t)
                                U = set()
                                for t in pred:
                                    U |= cls.get(t, set())
                                m_checked += 1
                                ok &= S == U
    # illustration: t' = t'' = rows (1 2),(3)
    t1 = ((1, 2), (3,))
    shifted = ((4, 5), (6,))
    cnt = 0
    for nu in partitions(6):
        for t in std_tableaux(nu):
            r1 = tuple(r for r in (tuple(x for x in r if x <= 3) for r in t) if r)
            if r1 == t1 and P(tuple(x for x in reading(t) if x > 3)) == shifted:
                cnt += 1
    report("S5 (5.4.2) product of coplactic classes is a union of coplactic classes", ok and cnt == 8,
           f"{m_checked} products; illustration count {cnt} (source lists 8)")


def add_box_shapes(lam, k, rowwise):
    out = set()
    lam = list(lam)

    def rec(cur, k, used):
        if k == 0:
            out.add(tuple(x for x in cur if x))
            return
        for r in range(len(cur) + 1):
            new = cur + [0] if r == len(cur) else list(cur)
            new[r] += 1
            if r > 0 and new[r] > new[r - 1]:
                continue
            col = new[r] - 1
            key = col if rowwise else r
            if key in used:
                continue
            rec([x for x in new], k - 1, used | {key})
    rec(lam, k, frozenset())
    return out


def S6():
    ok = True
    cnt = 0
    for n in range(1, 5):
        for a in range(0, 6):
            for lam in partitions(a):
                for k in range(1, 8 - a):
                    for mu, rowwise in [((k,), True), ((1,) * k, False)]:
                        if len(lam) > n or len(mu) > n:
                            continue
                        prod = Counter(P(reading(t1) + reading(t2))
                                       for t1 in tableaux(lam, n) for t2 in tableaux(mu, n))
                        shapes = {nu for nu in add_box_shapes(lam, k, rowwise) if len(nu) <= n}
                        exp = Counter({t: 1 for nu in shapes for t in tableaux(nu, n)})
                        cnt += 1
                        ok &= prod == exp
    report("S6 Corollary 5.4.6 Pieri rules in Z[Pl(A)]", ok, f"{cnt} products")


def yam_tab(lam):
    return tuple(tuple([i + 1] * x) for i, x in enumerate(lam))


def S7():
    ok = True
    for m in range(0, 9):
        n = m if m else 1
        for lam in partitions(m):
            nn = len(lam) if lam else 1
            ys = [w for w in itertools.permutations(sum(([i + 1] * x for i, x in enumerate(lam)), []))]
            ys = set(w for w in ys if is_yamanouchi(w, nn))
            ok &= all(P(w) == yam_tab(lam) for w in ys)
            # the whole plactic class of y_lam is Yamanouchi
            frontier = [reading(yam_tab(lam))]
            seen = set(frontier)
            while frontier:
                w = frontier.pop()
                for v in knuth_neighbours(w):
                    if v not in seen:
                        seen.add(v)
                        frontier.append(v)
            ok &= seen == ys
    report("S7 Lemma 5.4.7 Yamanouchi words of evaluation lam = plactic class of y_lam", ok, "|lam|<=8")


def S8():
    ok = True
    cnt = 0
    for tot in range(0, 7):
        for a in range(0, tot + 1):
            for lam in partitions(a):
                for mu in partitions(tot - a):
                    lr = lr_independent(lam, mu)
                    n = tot if tot else 1
                    y = reading(yam_tab(mu))
                    c = Counter()
                    for t in tableaux(lam, n):
                        w = reading(t) + y
                        if is_yamanouchi(w, n):
                            c[tuple(x for x in ev(w, n) if x)] += 1
                    cnt += 1
                    ok &= dict(c) == {k: v for k, v in lr.items() if v}
    # example
    lam, mu, nu = (3, 2), (2, 1), (4, 3, 1)
    y = reading(yam_tab(mu))
    ts = [t for t in tableaux(lam, 3) if is_yamanouchi(reading(t) + y, 3)
          and ev(reading(t) + y, 3) == nu]
    exp = {((1, 1, 2), (2, 3)), ((1, 1, 3), (2, 2))}
    report("S8 Corollary 5.4.8 and example c^431_{32,21}=2", ok and set(ts) == exp and
           lr_independent(lam, mu)[nu] == 2, f"{cnt} (lam,mu) pairs; example tableaux {sorted(ts)}")


def ranges():
    for n in range(1, 5):
        m = 0
        while n ** m <= 70000 and m <= 14:
            yield n, m
            m += 1


def S9():
    ok_i = ok_ii = True
    cnt = 0
    for n, m in ranges():
        for w in words(n, m):
            for i in range(1, n):
                for h in (e_op, f_op, sigma):
                    v = h(w, i)
                    if v is None:
                        continue
                    cnt += 1
                    if Q(v) != Q(w):
                        ok_i = False
                    # (ii): Knuth-compatibility via P: P(h(w)) depends only on P(w)
                    for u in knuth_neighbours(w):
                        hu = h(u, i)
                        if hu is None or P(hu) != P(v):
                            ok_ii = False
                        # also h(u) = None iff h(w) = None
                for h in (e_op, f_op):
                    if h(w, i) is None:
                        for u in knuth_neighbours(w):
                            if h(u, i) is not None:
                                ok_ii = False
    # worked example (p. 160)
    a1, a2 = 1, 2
    w = (2, 1, 1, 1, 2, 2, 1, 1, 1, 1, 2)
    ex = (e_op(w, 1) == (2, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1) and
          f_op(w, 1) == (2, 1, 1, 1, 2, 2, 1, 1, 1, 2, 2) and
          sigma(w, 1) == (2, 1, 1, 2, 2, 2, 1, 1, 2, 2, 2))
    report("S9(i) Theorem 5.5.1(i) Q(h(w)) = Q(w)", ok_i, f"{cnt} (w,i,h) applications")
    report("S9(ii) Theorem 5.5.1(ii) h(w) congruent h(w') for w congruent w'", ok_ii, "")
    report("S9(ex) worked example p. 160 for e_1, f_1, sigma_1", ex)


def S10():
    ok = True
    cnt = 0
    for n, m in ranges():
        if n ** m > 20000:
            continue
        ws = list(words(n, m))
        for w in ws:
            hw = all(e_op(w, i) is None for i in range(1, n))
            ok &= hw == is_yamanouchi(w, n)
            if hw:
                e = ev(w, n)
                for i in range(1, n):
                    p = 0
                    v = w
                    while True:
                        v = f_op(v, i)
                        if v is None:
                            break
                        p += 1
                    ok &= p == e[i - 1] - e[i]
        # components = coplactic classes
        parent = {w: w for w in ws}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for w in ws:
            for i in range(1, n):
                v = f_op(w, i)
                if v is not None:
                    parent[find(v)] = find(w)
        comp = defaultdict(set)
        for w in ws:
            comp[find(w)].add(w)
        qcl = defaultdict(set)
        for w in ws:
            qcl[Q(w)].add(w)
        ok &= sorted(map(frozenset, comp.values()), key=sorted) == sorted(map(frozenset, qcl.values()), key=sorted)
        # isomorphism by (P,t) -> (P,t~) for same shape
        bysh = defaultdict(list)
        for t in qcl:
            bysh[shape(t)].append(t)
        inv = {PQ(w): w for w in ws}
        for sh, ts in bysh.items():
            t0 = ts[0]
            for t1 in ts[1:]:
                for w in qcl[t0]:
                    phi_w = inv[(P(w), t1)]
                    for i in range(1, n):
                        v = f_op(w, i)
                        pv = f_op(phi_w, i)
                        cnt += 1
                        if (v is None) != (pv is None):
                            ok = False
                        elif v is not None and inv[(P(v), t1)] != pv:
                            ok = False
    report("S10 Proposition 5.5.2 (highest weights, string lengths, components, isomorphisms)", ok,
           f"{cnt} isomorphism edge checks")


def S11():
    ok61 = okcox = ok64 = True
    for n, m in ranges():
        for w in words(n, m):
            for i in range(1, n):
                ok61 &= sigma(gamma(w), i) == gamma(sigma(w, i))
                okcox &= sigma(sigma(w, i), i) == w
                if i + 1 < n:
                    okcox &= sigma(sigma(sigma(w, i), i + 1), i) == sigma(sigma(sigma(w, i + 1), i), i + 1)
                for j in range(i + 2, n):
                    okcox &= sigma(sigma(w, i), j) == sigma(sigma(w, j), i)
    for n, m in ranges():
        if n ** m > 20000:
            continue
        qcl = defaultdict(set)
        for w in words(n, m):
            qcl[Q(w)].add(w)
        for t, S in qcl.items():
            for i in range(1, n):
                ok64 &= {sigma(w, i) for w in S} == S
    report("S11a Proposition 5.6.1 sigma_i commutes with cyclic shift", ok61)
    report("S11b Theorem 5.6.3 Coxeter relations for sigma_i", okcox)
    report("S11c Corollary 5.6.4 free Schur functions S_t are S_n-invariant", ok64)


def all_tabs(n, m):
    for lam in partitions(m):
        if len(lam) <= n:
            for t in tableaux(lam, n):
                yield t


def C(t):
    return P(gamma(reading(t)))


def is_row(t):
    return len(t) <= 1


def S12():
    w = (2, 3, 1, 4, 1, 2, 1, 3, 1, 4, 2)
    left = coch_dominant(w, True)
    right = coch_dominant(w, False)
    rows_left = all(coch_dominant(tuple(sorted(sum(([i + 1] * x for i, x in enumerate(mu)), []))), True) == 0
                    for m in range(1, 8) for mu in partitions(m))
    report("S12a cocharge direction: leftward scan gives 9 on 23141213142 and 0 on rows", left == 9 and rows_left,
           f"leftward={left}, rightward={right}")
    okb = okii = okiii = okiv = oki = okd = True
    for n, m in ranges():
        if n ** m > 20000:
            continue
        maxc = defaultdict(int)
        for wd in words(n, m):
            c1 = coch_dominant(to_dominant(wd, n))
            c2 = coch_dominant(to_dominant_alt(wd, n))
            okb &= c1 == c2
            for u in knuth_neighbours(wd):
                okii &= coch(u, n) == c1
            e = ev(wd, n)
            maxc[e] = max(maxc[e], c1)
        for e, mx in maxc.items():
            okd &= mx == n_of(e)
    for n in range(1, 5):
        for m in range(0, 8):
            if n ** m > 20000:
                continue
            tabs = list(all_tabs(n, m))
            img = defaultdict(list)
            for t in tabs:
                if is_row(t):
                    continue
                ct = C(t)
                okiii &= coch(reading(ct), n) == coch(reading(t), n) - 1
                okiv &= ev(reading(ct), n) == ev(reading(t), n)
                img[ct].append(t)
                for i in range(1, n):
                    st = P(sigma(reading(t), i))
                    if not is_row(st):
                        oki &= C(st) == P(sigma(reading(ct), i))
            for ct, pre in img.items():
                shs = [shape(t) for t in pre]
                okiv &= len(shs) == len(set(shs))
    report("S12b cocharge independent of the dominating permutation", okb)
    report("S12c Lemma 5.6.6 (i) cyclage commutes with sigma_i", oki)
    report("S12c Lemma 5.6.6 (ii) cocharge is a plactic invariant", okii)
    report("S12c Lemma 5.6.6 (iii) coch(C(t)) = coch(t) - 1", okiii)
    report("S12c Lemma 5.6.6 (iv) distinct preimages of a cyclage have distinct shapes", okiv)
    report("S12d max cocharge on an evaluation equals n(mu)", okd)


def cyc_tree(mu, n):
    m = sum(mu)
    tabs = [t for t in all_tabs(n, m) if ev(reading(t), n) == tuple(mu)]
    return tabs


def embed(src_mu, dst_mu, n):
    """Shape-preserving C-commuting map, built from roots; None if impossible."""
    src = cyc_tree(src_mu, n)
    dst = cyc_tree(dst_mu, n)
    children = defaultdict(list)
    for t in dst:
        if not is_row(t):
            children[C(t)].append(t)
    I = {}
    order = sorted(src, key=lambda t: coch(reading(t), n))
    for t in order:
        if is_row(t):
            cand = [s for s in dst if is_row(s)]
        else:
            parent = I.get(C(t))
            if parent is None:
                return None
            cand = [s for s in children[parent] if shape(s) == shape(t)]
        if len(cand) != 1:
            return None
        I[t] = cand[0]
    if len(set(I.values())) != len(I):
        return None
    return I


def S13():
    ok_tree = ok_iso = ok_emb = ok_std = True
    cnt = 0
    for m in range(1, 8):
        for n in range(1, 5):
            evs = [e for e in itertools.product(range(m + 1), repeat=n) if sum(e) == m]
            for e in evs:
                if n ** m > 70000 and m > 6:
                    continue
                T = cyc_tree(e, n)
                roots = [t for t in T if is_row(t)]
                ok_tree &= len(roots) == 1
                # every non-row reaches the root by iterating C, and no cycles (coch strictly decreasing)
                for t in T:
                    s, steps = t, 0
                    while not is_row(s) and steps <= m * m:
                        s = C(s)
                        steps += 1
                    ok_tree &= is_row(s)
                # isomorphic to the tree of the sorted evaluation, via crystal sigma
                dom = tuple(sorted(e, reverse=True))
                Td = set(cyc_tree(dom, n))
                phi = {t: P(to_dominant(reading(t), n)) for t in T}
                ok_iso &= set(phi.values()) == Td and len(set(phi.values())) == len(T)
                for t in T:
                    if not is_row(t):
                        ok_iso &= phi[C(t)] == C(phi[t])
                cnt += 1
    # (ii): every evaluation mu over n <= 4 letters (|mu| <= 6), every i, j with mu_i > mu_j
    for n in range(2, 5):
        for m in range(1, 7 if n < 4 else 6):
            for mu_p in itertools.product(range(m + 1), repeat=n):
                if sum(mu_p) != m:
                    continue
                for i in range(n):
                    for j in range(n):
                        if mu_p[i] > mu_p[j]:
                            nu = list(mu_p)
                            nu[i] -= 1
                            nu[j] += 1
                            I = embed(mu_p, tuple(nu), n)
                            ok_emb &= I is not None
    # (iii): into standard tableaux
    for m in range(1, 7):
        for mu in partitions(m):
            n = m
            mu_p = tuple(mu) + (0,) * (n - len(mu))
            I = embed(mu_p, (1,) * m, n)
            ok_std &= I is not None
    report("S13 Theorem 5.6.7(i) cyclage graph is a tree rooted at the row; sigma-isomorphic trees",
           ok_tree and ok_iso, f"{cnt} evaluations")
    report("S13 Theorem 5.6.7(ii) unique shape-preserving C-commuting embedding, all evaluations, mu_i > mu_j", ok_emb)
    report("S13 Theorem 5.6.7(iii) unique embedding into standard tableaux", ok_std, "m<=6")
    return


def S13_boundary():
    """Hypothesis check for 5.6.7(ii): what happens when mu_i = mu_j + 1 (then nu is a permutation of mu)."""
    res = []
    for m in range(2, 7):
        for mu in partitions(m):
            n = len(mu) + 1
            mu_p = tuple(mu) + (0,) * (n - len(mu))
            for i in range(n):
                for j in range(n):
                    if mu_p[i] == mu_p[j] + 1:
                        nu = list(mu_p)
                        nu[i] -= 1
                        nu[j] += 1
                        res.append(embed(mu_p, tuple(nu), n) is not None)
    report("S13b boundary mu_i = mu_j + 1 (nu a permutation of mu): embedding exists", all(res),
           f"{len(res)} cases")


def S14():
    ok = True
    cnt = 0
    bad = []
    for m in range(1, 8):
        for mu in partitions(m):
            n = len(mu)
            nm = n_of(mu)
            for lam in partitions(m):
                if len(lam) > n:
                    continue
                gen = Counter()
                for t in tableaux(lam, n):
                    if ev(reading(t), n) == mu:
                        gen[nm - coch(reading(t), n)] += 1
                kf = kostka_foulkes(lam, mu, n)
                cnt += 1
                if Counter({k: v for k, v in gen.items() if v}) != kf:
                    ok = False
                    bad.append((lam, mu))
    report("S14 Theorem 5.6.8 sum q^charge over Tab(lam,mu) = Kostka-Foulkes (Lusztig formula)", ok,
           f"{cnt} (lam,mu) pairs; mismatches {bad[:3]}")


def S15():
    # 5.4.1 rectangles
    ok1 = True
    for k in range(1, 4):
        for l in range(1, 4):
            for r in range(1, 4):
                for s in range(1, 4):
                    if k * l + r * s > 9:
                        continue
                    lr = lr_independent((k,) * l, (r,) * s)
                    ok1 &= all(v in (0, 1) for v in lr.values())
    report("S15 Problem 5.4.1 rectangle products multiplicity-free", ok1, "k*l + r*s <= 9")
    # 5.4.2 Kostka numbers
    ok2 = True
    for m in range(1, 7):
        for mu in partitions(m):
            N = m
            h = Counter({(0,) * N: 1})
            for part in mu:
                h = poly_mul(h, schur_poly((part,), N))
            exp = schur_expand(h, N)
            for lam in partitions(m):
                K = sum(1 for t in tableaux(lam, len(mu)) if ev(reading(t), len(mu)) == mu) if len(lam) <= len(mu) else 0
                ok2 &= exp.get(lam, 0) == K
    report("S15 Problem 5.4.2 h_mu = sum K_{lam mu} s_lam", ok2, "m<=6")
    # 5.5.1 (1) Des(w) = Rec(Q(w)); (2b) Q bijection Yamanouchi(lam) -> STab(lam)
    ok3 = ok4 = True
    for n, m in ranges():
        if n ** m > 20000:
            continue
        for w in words(n, m):
            des = {i for i in range(1, m) if w[i - 1] > w[i]}
            q = Q(w)
            row_of = {x: r for r, row in enumerate(q) for x in row}
            rec = {i for i in range(1, m) if row_of[i + 1] > row_of[i]}
            ok3 &= des == rec
    for m in range(0, 8):
        for lam in partitions(m):
            letters = sum(([i + 1] * x for i, x in enumerate(lam)), [])
            ys = set(w for w in itertools.permutations(letters) if is_yamanouchi(w, max(1, len(lam))))
            ok4 &= sorted(Q(w) for w in ys) == sorted(std_tableaux(lam))
    report("S15 Problem 5.5.1(1) Des(w) = Rec(Q(w))", ok3)
    report("S15 Problem 5.5.1(2b) Q: Yamanouchi words of evaluation lam -> STab(lam) bijective", ok4)
    # 5.5.1 (4): sum q^{ind t} over STab(lam) vs K_{lam,1^m}(q) (charge) and q^{n(1^m)} K(1/q) (cocharge)
    eq_charge = eq_cocharge = True
    first_bad = None
    for m in range(1, 8):
        for lam in partitions(m):
            g = Counter()
            for t in std_tableaux(lam):
                row_of = {x: r for r, row in enumerate(t) for x in row}
                g[sum(i for i in range(1, m) if row_of[i + 1] > row_of[i])] += 1
            kf = kostka_foulkes(lam, (1,) * m, m)
            nm = m * (m - 1) // 2
            kfrev = Counter({nm - k: v for k, v in kf.items()})
            if g != kf:
                eq_charge = False
                if first_bad is None:
                    first_bad = (lam, dict(g), dict(kf))
            eq_cocharge &= g == kfrev
    report("S15 Problem 5.5.1(4) sum q^ind over STab(lam) = q^{n(1^m)} K_{lam,1^m}(1/q) (cocharge form)",
           eq_cocharge, "m<=7")
    print(f"INFO Problem 5.5.1(4) literal 'equal to K_{{lam,1^m}}(q)' with K from Theorem 5.6.8 (charge): "
          f"{'holds' if eq_charge else 'fails'}; first instance {first_bad}")
    # 5.6.1 catabolism
    def k_map(t):
        if len(t) <= 1:
            return t
        v = t[0]
        rest = reading(t[1:])
        return P(tuple(v) + rest)

    def phi(t, steps):
        out = []
        for _ in range(steps):
            out.append(shape(t))
            t = k_map(t)
        return tuple(out)
    ok5 = ok6 = ok7 = True
    for m in range(1, 8):
        steps = m + 2
        seen = {}
        for lam in partitions(m):
            for t in std_tableaux(lam):
                f = phi(t, steps)
                if f in seen:
                    ok5 = False
                seen[f] = t
    for n in range(2, 5):
        for m in range(1, 7):
            for t in all_tabs(n, m):
                for i in range(1, n):
                    ok6 &= phi(P(sigma(reading(t), i)), m + 2) == phi(t, m + 2)
    for m in range(1, 7):
        for mu in partitions(m):
            mu_p = tuple(mu) + (0,) * (m - len(mu))
            I = embed(mu_p, (1,) * m, m)
            if I is None:
                ok7 = False
                continue
            for t, s in I.items():
                ok7 &= phi(t, m + 2) == phi(s, m + 2)
    report("S15 Problem 5.6.1(1) catabolism shape sequence injective on STab", ok5, "m<=7, m+2 steps")
    report("S15 Problem 5.6.1(2) catabolism sequence invariant under sigma_i", ok6, "n<=4, m<=6")
    report("S15 Problem 5.6.1(3) catabolism sequence invariant under canonical embeddings", ok7, "m<=6")


if __name__ == "__main__":
    import time
    for f in (S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S13_boundary, S14, S15):
        t0 = time.time()
        f()
        print(f"  ({f.__name__} {time.time() - t0:.1f}s)", flush=True)
    print("FAILED: " + ", ".join(FAIL) if FAIL else "ALL PASS")
    sys.exit(1 if FAIL else 0)
