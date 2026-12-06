"""Run the frozen checks H1-H11 of log.md. Output: results.txt (deterministic)."""
import sys, time
from itertools import combinations, product
from math import gcd
from stats import *

OUT = []


def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line, flush=True)


T0 = time.time()

# ---------------- H1: examples ----------------
say("== H1 worked examples")
w = (1, 0, 2, 2, 0, 4, 7, 5, 1)
s9 = (6, 8, 4, 5, 9, 3, 1, 2, 7)
ok = []
ok.append(("11.2.1 shape", word_shape(w) == (2, 3, 1, 3)))
ok.append(("11.3.1 shape", perm_shape(s9) == (2, 3, 1, 3)))
ok.append(("11.3.3 phi", phi(w) == (s9, (7, 5, 4, 2, 2, 1, 1, 0, 0))))
BS = backsteps(s9)
ok.append(("11.3.6 BS", BS == {2, 3, 5, 7}))
s = (7, 5, 4, 2, 2, 1, 1, 0, 0)
d = [s[k - 1] - s[k] - (1 if k in BS else 0) for k in range(1, 9)] + [s[8]]
ok.append(("11.3.6 d", tuple(d) == (2, 0, 1, 0, 0, 0, 0, 0, 0)))
ok.append(("11.4.1 Lehmer", lehmer(s9) == (0, 0, 2, 2, 0, 5, 6, 6, 2)))
w2 = (2, 1, 0, 1, 2, 0, 1, 0, 1)
ok.append(("11.5.2 Lyndon", lyndon_factorisation(w2) == [(2,), (1,), (0, 1, 2), (0, 1), (0, 1)]
           and word_type(w2) == (3, 2, 2, 1, 1)))
t9 = (1, 4, 7, 3, 2, 8, 5, 9, 6)
ok.append(("11.5.3 tau->sigma", tau_to_sigma(t9) == (1, 7, 2, 4, 8, 9, 3, 5, 6)))
ok.append(("11.5.3 first fundamental inverts", first_fundamental((1, 7, 2, 4, 8, 9, 3, 5, 6)) == t9))
pi, sig, _ = gessel_normalisation(w2)
ok.append(("11.5.6 order", sorted(range(1, 10), key=lambda i: pi[i - 1]) == [1, 5, 4, 2, 7, 9, 3, 6, 8]))
ok.append(("11.5.6 pi/sigma", pi == t9 and sig == (1, 7, 2, 4, 8, 9, 3, 5, 6)))
ok.append(("11.6.2 s, DES", tuple(sorted(w2, reverse=True)) == (2, 2, 1, 1, 1, 1, 0, 0, 0) and des_set(sig) == {2, 6}))
for name, v in ok:
    say(f"  {name}: {'reproduced' if v else 'MISMATCH'}")

# ---------------- H2: Prop 11.2.2 determinant ----------------
say("== H2 Prop 11.2.2: S(a,X) = det M (exact multivariate polynomials)")


def mono_of(word, nvars):
    e = [0] * nvars
    for x in word:
        e[x] += 1
    return tuple(e)


def madd(a, b, sgn=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + sgn * v
        if out[k] == 0:
            del out[k]
    return out


def mmul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            out[k] = out.get(k, 0) + v1 * v2
            if out[k] == 0:
                del out[k]
    return out


def h_complete(m, maxletter, nvars):
    """S_m(X_b): sum of monomials of nonincreasing words of length m over {0..b}."""
    from itertools import combinations_with_replacement
    out = {}
    for c in combinations_with_replacement(range(maxletter + 1), m):
        k = mono_of(c, nvars)
        out[k] = out.get(k, 0) + 1
    return out


def det_poly(M, nvars):
    k = len(M)
    one = {tuple([0] * nvars): 1}
    if k == 0:
        return one
    # Laplace along first column (entries M[i][0] nonzero only for i in {0,1})
    total = {}
    for i in range(k):
        e = M[i][0]
        if not e:
            continue
        minor = [row[1:] for r, row in enumerate(M) if r != i]
        term = mmul(e, det_poly(minor, nvars))
        total = madd(total, term, 1 if i % 2 == 0 else -1)
    return total


def shape_series(a, b, nvars):
    """Generating series of W(a, N): words u1...uk of shape a, ui over N_{b_i} (enumerated)."""
    n = sum(a)
    out = {}
    # build blocks: each block a nonincreasing word over {0..b_i}; consecutive blocks with last(u_i) < first(u_{i+1})
    from itertools import combinations_with_replacement
    blocks = [[tuple(sorted(c, reverse=True)) for c in combinations_with_replacement(range(bi + 1), ai)]
              for ai, bi in zip(a, b)]

    def rec(i, last, acc):
        if i == len(a):
            k = mono_of(acc, nvars)
            out[k] = out.get(k, 0) + 1
            return
        for u in blocks[i]:
            if i == 0 or last < u[0]:
                rec(i + 1, u[-1], acc + u)
    rec(0, None, ())
    return out


cnt = bad = 0
for n in range(1, 6):
    for a in compositions(n):
        k = len(a)
        for b in product(range(3), repeat=k):
            if any(b[i] > b[i + 1] for i in range(k - 1)):
                continue
            nv = max(b) + 1
            M = [[None] * k for _ in range(k)]
            for i in range(k):
                for j in range(k):
                    if i <= j:
                        M[i][j] = h_complete(sum(a[i:j + 1]), b[i], nv)
                    elif i == j + 1:
                        M[i][j] = {tuple([0] * nv): 1}
                    else:
                        M[i][j] = {}
            cnt += 1
            if det_poly(M, nv) != shape_series(a, b, nv):
                bad += 1
                say("  counterexample", a, b)
say(f"  compositions n<=5, nondecreasing b with b_k<=2: {cnt} cases, {bad} failures")

# ---------------- H3: Thm 11.3.2 ----------------
say("== H3 Thm 11.3.2: phi bijection onto (sigma of shape a, s compatible with BS sigma)")
from itertools import combinations_with_replacement
for k in (1, 2):
    tot_words = tot_bad = 0
    for n in range(1, 7):
        W = words(n, k)
        images = {}
        bad = 0
        for w in W:
            sig, s = phi(w)
            if perm_shape(sig) != word_shape(w) or not compatible(s, backsteps(sig)):
                bad += 1
            images[(sig, s)] = images.get((sig, s), 0) + 1
        inj = all(v == 1 for v in images.values())
        # count admissible pairs
        P = all_perms(n)
        S = [tuple(sorted(c, reverse=True)) for c in combinations_with_replacement(range(k + 1), n)]
        adm = sum(1 for sg in P for ss in S if compatible(ss, backsteps(sg)))
        tot_words += len(W)
        tot_bad += bad + (0 if inj else 1) + (0 if adm == len(images) else 1)
        say(f"  k={k} n={n}: words {len(W)}, injective {inj}, condition failures {bad}, admissible pairs {adm}, image {len(images)}")
    say(f"  k={k}: total failures {tot_bad}")

# ---------------- H4: Cor 11.3.5 / Prop 11.3.7 ----------------
say("== H4 Prop 11.3.7: sum q^imaj over shape a = (q)_n det N, exact")


def qn_det_N(a):
    """(q)_n det N with N_ij = 1/(q)_{a_i+..+a_j} (i<=j), 1 (i=j+1), 0 else.
    Expand det over permutations; each nonzero term is a product of 1/(q)_m whose m sum to n."""
    k = len(a)
    n = sum(a)
    total = []
    from itertools import permutations as perms_
    for p in perms_(range(k)):
        ms, ok_, sign = [], True, 1
        for i in range(k):
            j = p[i]
            if i <= j:
                ms.append(sum(a[i:j + 1]))
            elif i == j + 1:
                pass
            else:
                ok_ = False
                break
        if not ok_:
            continue
        inv_ = sum(1 for x in range(k) for y in range(x + 1, k) if p[x] > p[y])
        sign = -1 if inv_ % 2 else 1
        assert sum(ms) == n
        den = [1]
        for m in ms:
            den = pmul(den, list(qpoch(m)))
        total = padd(total, pscale(pdiv_exact(list(qpoch(n)), den), sign))
    return total


cases = bad = 0
for n in range(1, 8):
    P = all_perms(n)
    byshape = {}
    for sg in P:
        byshape.setdefault(perm_shape(sg), []).append(sg)
    for a in compositions(n):
        lhs = dist(byshape.get(a, []), imaj)
        rhs = qn_det_N(a)
        cases += 1
        if trim(lhs) != trim(rhs):
            bad += 1
            say("  mismatch", a, lhs, rhs)
say(f"  compositions of n<=7: {cases} cases, {bad} mismatches")

# ---------------- H5: Lehmer ----------------
say("== H5 Props 11.4.2-11.4.3: Lehmer encoding")
bad = 0
for n in range(1, 8):
    P = all_perms(n)
    codes = set()
    for sg in P:
        c = lehmer(sg)
        codes.add(c)
        if not all(0 <= c[i] <= i for i in range(n)):
            bad += 1
        if word_shape(c) != perm_shape(sg) or sum(c) != inv(sg) or lehmer_inverse(c) != sg:
            bad += 1
        # W(a, N): block i over N_{a1+..+a_{i-1}}
        a = perm_shape(sg)
        start = 0
        for ai in a:
            blk = c[start:start + ai]
            if max(blk) > start:
                bad += 1
            start += ai
    if len(codes) != len(P):
        bad += 1
    # surjectivity onto W(a,N) per shape: count of W(a,N) words = count of perms of shape a
    for a in compositions(n):
        b = []
        acc = 0
        for ai in a:
            b.append(acc)
            acc += ai
        # count words of shape a with block i over {0..b_i}
        nv = max(b) + 1
        cntW = sum(shape_series(a, tuple(b), nv).values())
        cntP = sum(1 for sg in P if perm_shape(sg) == a)
        if cntW != cntP:
            bad += 1
            say("  W(a,N) count mismatch", a, cntW, cntP)
say(f"  all permutations n<=7: {bad} failures")

# ---------------- H6: Thm 11.4.4 ----------------
say("== H6 Thm 11.4.4: inv and imaj equidistributed on each shape class")
cases = bad = 0
for n in range(1, 9):
    P = all_perms(n)
    byshape = {}
    for sg in P:
        byshape.setdefault(perm_shape(sg), []).append(sg)
    for a, cls in byshape.items():
        cases += 1
        if dist(cls, inv) != dist(cls, imaj):
            bad += 1
            say("  counterexample shape", a)
    say(f"  n={n}: {len(byshape)} shapes checked")
say(f"  total {cases} shape classes, {bad} failures")

# ---------------- H7: Prop 11.5.5, Thm 11.6.1 ----------------
say("== H7 Prop 11.5.5 / Thm 11.6.1: Gessel normalisation")
for k in (1, 2):
    for n in range(1, 7):
        W = words(n, k)
        images = {}
        badtype = badcomp = 0
        for w in W:
            sig, s = Phi(w)
            if cycle_type(sig) != word_type(w):
                badtype += 1
            if not compatible(s, des_set(sig)):
                badcomp += 1
            images[(sig, s)] = images.get((sig, s), 0) + 1
        inj = all(v == 1 for v in images.values())
        P = all_perms(n)
        S = [tuple(sorted(c, reverse=True)) for c in combinations_with_replacement(range(k + 1), n)]
        adm = sum(1 for sg in P for ss in S if compatible(ss, des_set(sg)))
        say(f"  k={k} n={n}: words {len(W)}, type failures {badtype}, compatibility failures {badcomp}, injective {inj}, admissible {adm}, image {len(images)}")

# ---------------- H8: Cor 11.6.4 ----------------
say("== H8 Cor 11.6.4: sum q^maj = sum q^imaj = (q)_n L(lambda,{1,q,..}) over type lambda")


def words_bounded_sum(n, D):
    """All words of length n over N with letter sum <= D."""
    def rec(i, rem, acc):
        if i == n:
            yield tuple(acc)
            return
        for x in range(rem + 1):
            acc.append(x)
            yield from rec(i + 1, rem - x, acc)
            acc.pop()
    yield from rec(0, D, [])


for n in range(1, 7):
    D = n * (n - 1) // 2 + n
    L = {}
    for w in words_bounded_sum(n, D):
        lam = word_type(w)
        L.setdefault(lam, [0] * (D + 1))[sum(w)] += 1
    P = all_perms(n)
    bytype = {}
    for sg in P:
        bytype.setdefault(cycle_type(sg), []).append(sg)
    res = []
    for lam in partitions(n):
        prod_ = pmul(list(qpoch(n)), L.get(lam, []))[:D + 1]
        dm, di = dist(bytype[lam], maj), dist(bytype[lam], imaj)
        okk = trim(prod_) == trim(dm) and dm == di
        res.append(okk)
        if not okk:
            say("  mismatch", lam, dm, di, prod_)
    say(f"  n={n}: {len(res)} partitions, all equal up to degree {D}: {all(res)}")

# ---------------- H9: inv vs maj on types ----------------
say("== H9 inv vs maj on cycle types")
first = None
for n in range(1, 8):
    P = all_perms(n)
    bytype = {}
    for sg in P:
        bytype.setdefault(cycle_type(sg), []).append(sg)
    eq, ne = [], []
    for lam in partitions(n):
        (eq if dist(bytype[lam], inv) == dist(bytype[lam], maj) else ne).append(lam)
    say(f"  n={n}: equidistributed on {eq}; differ on {ne}")
    if ne and first is None:
        first = (n, ne[0], dist(bytype[ne[0]], inv), dist(bytype[ne[0]], maj))
say(f"  smallest counterexample: n={first[0]} type {first[1]}: inv {first[2]} maj {first[3]}")

# ---------------- H10: problems ----------------
say("== H10 problems")
# 11.2.1: S((k,n-k)) = S_k S_{n-k} - S_n
bad = 0
for n in range(2, 7):
    for kk in range(1, n):
        for b in range(3):
            nv = b + 1
            lhs = shape_series((kk, n - kk), (b, b), nv)
            rhs = madd(mmul(h_complete(kk, b, nv), h_complete(n - kk, b, nv)), h_complete(n, b, nv), -1)
            bad += lhs != rhs
say(f"  11.2.1 two-part shape, n<=6, one alphabet N_b b<=2: failures {bad}")
# 11.3.1: one descent at k: imaj distribution = [n,k]_q - 1
bad = 0
for n in range(2, 9):
    P = all_perms(n)
    for kk in range(1, n):
        cls = [sg for sg in P if des_set(sg) == {kk}]
        rhs = padd(qbinom(n, kk), [-1])
        bad += trim(dist(cls, imaj)) != trim(rhs)
say(f"  11.3.1 one descent at k gives [n,k]_q - 1, n<=8: failures {bad}")
# 11.6.1: Lyndon words of length n over {0..b}: (1/n) sum_{d|n} mu(d) (sum_i x_i^d)^{n/d}
def mobius(d):
    r, p, x = 1, 2, d
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            r = -r
        p += 1
    return -r if x > 1 else r
def is_lyndon(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))
bad = 0
for b in range(1, 4):
    nv = b + 1
    for n in range(1, 7):
        lhs = {}
        for w in words(n, b):
            if is_lyndon(w):
                kx = mono_of(w, nv)
                lhs[kx] = lhs.get(kx, 0) + 1
        rhs = {}
        for d in range(1, n + 1):
            if n % d:
                continue
            p = {tuple([0] * nv): 1}
            pd = {}
            for i in range(nv):
                e = [0] * nv
                e[i] = d
                pd[tuple(e)] = 1
            for _ in range(n // d):
                p = mmul(p, pd)
            rhs = madd(rhs, {kx: mobius(d) * v for kx, v in p.items()})
        rhs = {kx: v // n for kx, v in rhs.items() if v}
        bad += lhs != rhs
say(f"  11.6.1 Lyndon series by Moebius, letters<=4, n<=6: failures {bad}")
# 11.6.1 q-cycles: C_n(q) = ((q)_n/n) sum_{d|n} mu(d)/(1-q^d)^{n/d}  vs n-cycles by imaj
bad = 0
for n in range(1, 8):
    cyc = [sg for sg in all_perms(n) if cycle_type(sg) == (n,)]
    lhs = dist(cyc, imaj)
    # (q)_n/(1-q^d)^{n/d} is a polynomial? compute exactly: sum of polys then divide by n
    tot = []
    for d in range(1, n + 1):
        if n % d:
            continue
        den = [1]
        f = [0] * (d + 1)
        f[0], f[d] = 1, -1
        for _ in range(n // d):
            den = pmul(den, f)
        # (q)_n / (1-q^d)^{n/d}: may not be a polynomial; use power series truncated
        num = list(qpoch(n))
        D = n * n
        ser = [0] * (D + 1)
        r = num + [0] * (D + 1)
        for i in range(D + 1):
            c = r[i]
            ser[i] = c
            for j, y in enumerate(den):
                if i + j < len(r):
                    r[i + j] -= c * y
        tot = padd(tot, pscale(ser, mobius(d)))
    tot = [x // n if x % n == 0 else None for x in tot]
    bad += trim(tot) != trim(lhs)
say(f"  11.6.1 n-cycles by imaj = C_n(q), n<=7 (series to degree n^2): failures {bad}")
# 11.6.2 derangements vs desarrangements: same backstep-set counts; d_n(q) formula
def first_ascent_even(sg):
    n = len(sg)
    for i in range(n - 1):
        if sg[i] < sg[i + 1]:
            return (i + 1) % 2 == 0
    return n % 2 == 0  # no ascent: convention sigma(n+1)=infinity? recorded as an assumption
bad = 0
for n in range(1, 8):
    P = all_perms(n)
    der = [sg for sg in P if all(sg[i] != i + 1 for i in range(n))]
    desr = [sg for sg in P if first_ascent_even(sg)]
    cd, cs = {}, {}
    for sg in der:
        kx = frozenset(backsteps(sg)); cd[kx] = cd.get(kx, 0) + 1
    for sg in desr:
        kx = frozenset(backsteps(sg)); cs[kx] = cs.get(kx, 0) + 1
    same = cd == cs
    # d_n(q) = [n]! sum_k (-1)^k q^{k(k-1)/2}/[k]!, [n]! = (q)_n/(1-q)^n
    def qfact(m):
        return pdiv_exact(list(qpoch(m)), pmul([1], [1]) if m == 0 else _pow1(m))
    def _pow1(m):
        out = [1]
        for _ in range(m):
            out = pmul(out, [1, -1])
        return out
    tot = []
    for kk in range(n + 1):
        term = pdiv_exact(qfact(n), qfact(kk))
        sh = [0] * (kk * (kk - 1) // 2) + term
        tot = padd(tot, pscale(sh, (-1) ** kk))
    okd = trim(tot) == trim(dist(der, imaj))
    bad += (not same) + (not okd)
    say(f"  11.6.2 n={n}: derangements {len(der)}, desarrangements {len(desr)}, same backstep-set counts {same}, d_n(q) matches {okd}")
# 11.6.4 symmetry: #perms of shape a (or type lambda) with BS subset of A(c) independent of order of parts of c
def setof(c):
    acc, out = 0, set()
    for x in c[:-1]:
        acc += x
        out.add(acc)
    return out
bad = 0
for n in range(1, 7):
    P = all_perms(n)
    for kind, key in (("shape", perm_shape), ("type", cycle_type)):
        groups = {}
        for sg in P:
            groups.setdefault(key(sg), []).append(sg)
        for g, cls in groups.items():
            for lam in partitions(n):
                from itertools import permutations as pp
                vals = set()
                for c in set(pp(lam)):
                    A = setof(c)
                    vals.add(sum(1 for sg in cls if backsteps(sg) <= A))
                bad += len(vals) > 1
say(f"  11.6.4 symmetry (shape and type classes, n<=6): failures {bad}")
P4 = [sg for sg in all_perms(4) if perm_shape(sg) == (2, 2)]
say("  11.6.4 example: shape (2,2) perms", ["".join(map(str, sg)) + str(sorted(backsteps(sg))) for sg in P4],
    "counts", [sum(1 for sg in P4 if backsteps(sg) <= A) for A in ({2, 3}, {1, 3}, {1, 2})])
# 11.3.3 q-Eulerian and 11.3.2/11.4.1 q-Euler: compare against series definitions
def series_inv(a, D):
    """1/a as power series to degree D (a[0] must be +-1)."""
    out = [0] * (D + 1)
    r = [1] + [0] * D
    for i in range(D + 1):
        c = r[i] // a[0]
        out[i] = c
        for j, y in enumerate(a):
            if i + j <= D:
                r[i + j] -= c * y
    return out
say("  11.3.3, 11.3.2, 11.4.1: see appended run notes (checked in check_problems.py)")

say(f"== elapsed {time.time() - T0:.1f}s")
open("results.txt", "w").write("\n".join(OUT) + "\n")
