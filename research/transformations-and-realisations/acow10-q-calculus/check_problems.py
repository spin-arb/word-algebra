"""H7-H12 of LOG.md: acow ch. 10 problems 10.1.1, 10.2.1-10.2.4, 10.3.1, 10.4.1-10.4.4, 10.5.1.
Prints one line per check; output in results_problems.txt."""
import sys, os, time
from itertools import product, permutations
from math import comb, factorial
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcalc import *

T0 = time.time()
OUT = []


def report(name, ok, detail=""):
    OUT.append(f"{name}: {'ok' if ok else 'FAIL'}{(' ' + detail) if detail else ''}")
    print(OUT[-1], flush=True)


def comps(r, nmax):
    for c in product(range(nmax + 1), repeat=r):
        if sum(c) <= nmax:
            yield c


def noninc(length, top, bottom=0):
    if length == 0:
        yield ()
        return
    for a in range(bottom, top + 1):
        for rest in noninc(length - 1, a, bottom):
            yield (a,) + rest


def strict(length, top, bottom=0):
    if length == 0:
        yield ()
        return
    for a in range(bottom, top + 1):
        for rest in strict(length - 1, a - 1, bottom):
            yield (a,) + rest


def gen(seqs):
    r = {}
    for a in seqs:
        r[sum(a)] = r.get(sum(a), 0) + 1
    return P(r)


# ---------------- truncated q-series ----------------
DQ = 24


def strunc(p, D=DQ):
    return P({k: v for k, v in p.items() if k <= D})


def smul(a, b, D=DQ):
    r = {}
    for x, u in a.items():
        for y, v in b.items():
            if x + y <= D:
                r[x + y] = r.get(x + y, 0) + u * v
    return P(r)


def sinv(a, D=DQ):
    """inverse of a q-series with constant term +-1"""
    a0 = a.get(0, 0)
    assert a0 in (1, -1)
    inv = {0: a0}
    for n in range(1, D + 1):
        s = sum(a.get(k, 0) * inv.get(n - k, 0) for k in range(1, n + 1))
        inv[n] = -s * a0
    return P(inv)


# ---------------- H7: Problem 10.1.1 ----------------
# trivariate check of the q-binomial theorem in Z[a][[u, q]]: polys keyed (ea, eq)
NUu = 7


def amul(x, y, D=DQ):
    r = {}
    for (a1, q1), v1 in x.items():
        for (a2, q2), v2 in y.items():
            if q1 + q2 <= D:
                k = (a1 + a2, q1 + q2)
                r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v}


# RHS (au;q)_inf/(u;q)_inf as series in u up to NUu: product over j<=DQ of (1 - a u q^j) * sum_b u^b q^{jb}
ser = [{(0, 0): 1}] + [{} for _ in range(NUu)]
for j in range(DQ + 1):
    num = [{(0, 0): 1}, {(1, j): -1}] + [{} for _ in range(NUu - 1)]
    den = [({(0, j * b): 1} if j * b <= DQ else {}) for b in range(NUu + 1)]
    for fac in (num, den):
        new = [{} for _ in range(NUu + 1)]
        for x in range(NUu + 1):
            if not ser[x]:
                continue
            for y in range(NUu + 1 - x):
                if fac[y]:
                    prod_ = amul(ser[x], fac[y])
                    for k, v in prod_.items():
                        new[x + y][k] = new[x + y].get(k, 0) + v
        ser = [{k: v for k, v in d.items() if v} for d in new]
bad = []
for n in range(NUu + 1):
    # (a;q)_n as poly in a,q ; 1/(q;q)_n as q-series
    an = {(0, 0): 1}
    for i in range(n):
        an = amul(an, {(0, 0): 1, (1, i): -1})
    invq = sinv(qpoch_q(n))
    lhs = amul(an, {(0, e): v for e, v in invq.items()})
    if lhs != ser[n]:
        bad.append(n)
report(f"H7 q-binomial theorem in Z[a][[u,q]], u-degree<={NUu}, q-degree<={DQ}", not bad, str(bad))

bad = []
# a = 0: sum u^n/(q;q)_n = 1/(u;q)_inf  -> coefficient of u^n in 1/(u;q)_inf = sum over partitions with n parts... via product
for n in range(NUu + 1):
    lhs = sinv(qpoch_q(n))
    rhs = strunc(tq_coeff(DQ + 1, n))  # 1/(u;q)_{D+1} agrees with 1/(u;q)_inf to q-degree D
    if lhs != rhs:
        bad.append(("e_q", n))
    # E_q: sum q^{C(n,2)} u^n/(q;q)_n = (-u;q)_inf ; coefficient of u^n in prod_{j<=D}(1+u q^j)
    lhs = strunc(shift(sinv(qpoch_q(n)), n * (n - 1) // 2))
    rhs = {}
    for S in strict(n, DQ):
        e = sum(S)
        if e <= DQ:
            rhs[e] = rhs.get(e, 0) + 1
    if lhs != P(rhs):
        bad.append(("E_q", n))
for k in range(10):
    for n in range(10):
        # sum [k+n,n] u^n = 1/(u;q)_{k+1}
        if gauss(k + n, n) != tq_coeff(k + 1, n):
            bad.append(("a=q^{k+1}", k, n))
        # sum q^{C(n,2)} [k,n] u^n = (-u;q)_k : coefficient of u^n in prod_{j<k}(1+u q^j) = e_n(1,q,..,q^{k-1})
        en = gen(strict(n, k - 1)) if k >= 1 else (ONE if n == 0 else {})
        if shift(gauss(k, n), n * (n - 1) // 2) != P(en):
            bad.append(("a=q^-k", k, n))
        if gauss(k + n, k) != gen(noninc(n, k)):
            bad.append(("extract1", k, n))
report("H7 the four special cases (e_q, E_q to q-degree 24; a=q^{k+1}, a=q^{-k} exactly for k,n<=9) and both extractions", not bad, str(bad[:4]))

# ---------------- H8: Problem 10.2.1 (Bender-Knuth) ----------------


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def ssyt(shape, r, lo=1):
    """all semistandard tableaux (English: rows weakly increase, columns strictly increase) with entries lo..r"""
    cells = [(i, j) for i, l in enumerate(shape) for j in range(l)]
    out = []
    T = {}

    def rec(k):
        if k == len(cells):
            out.append(tuple(tuple(T[(i, j)] for j in range(shape[i])) for i in range(len(shape))))
            return
        i, j = cells[k]
        low = lo
        if j > 0:
            low = max(low, T[(i, j - 1)])
        if i > 0:
            low = max(low, T[(i - 1, j)] + 1)
        for v in range(low, r + 1):
            T[(i, j)] = v
            rec(k + 1)
        T.pop((i, j), None)

    rec(0)
    return out


def bender_knuth(T, i):
    rows = [list(r) for r in T]
    nrow = len(rows)
    bold = set()
    for a in range(nrow - 1):
        for j in range(len(rows[a + 1])):
            if rows[a][j] == i and rows[a + 1][j] == i + 1:
                bold.add((a, j)); bold.add((a + 1, j))
    for a in range(nrow):
        free = [j for j in range(len(rows[a])) if rows[a][j] in (i, i + 1) and (a, j) not in bold]
        if not free:
            continue
        # free cells of one row are contiguous
        assert free == list(range(free[0], free[-1] + 1)), (T, i)
        x = sum(1 for j in free if rows[a][j] == i)
        y = len(free) - x
        for k, j in enumerate(free):
            rows[a][j] = i if k < y else i + 1
    return tuple(tuple(r) for r in rows)


def is_ssyt(T):
    for a, row in enumerate(T):
        if any(row[j] > row[j + 1] for j in range(len(row) - 1)):
            return False
        if a > 0 and any(T[a - 1][j] >= row[j] for j in range(len(row))):
            return False
    return True


def content(T, r):
    c = [0] * r
    for row in T:
        for v in row:
            c[v - 1] += 1
    return tuple(c)


bad = []
cnt = 0
for n in range(1, 8):
    for lam in partitions(n):
        for r in range(2, 5):
            if len(lam) > r:
                continue
            for T in ssyt(lam, r):
                c = content(T, r)
                for i in range(1, r):
                    cnt += 1
                    U = bender_knuth(T, i)
                    c2 = list(c); c2[i - 1], c2[i] = c2[i], c2[i - 1]
                    if not is_ssyt(U) or content(U, r) != tuple(c2) or bender_knuth(U, i) != T:
                        bad.append((T, i, U))
report(f"H8 Problem 10.2.1 block-swap map on SSYT: semistandard, content swapped, involution; |lambda|<=7, r<=4 ({cnt} tableau-transposition pairs)", not bad, str(bad[:2]))

# ---------------- H9: Problems 10.2.2-10.2.4 ----------------


def U_partitions(r):
    """(h, kinds) with kinds[i] in {'S<','S<=','L<','L<='} for letter i+1, small letters 1..h."""
    for h in range(r + 1):
        for strictness in product((False, True), repeat=r):
            kinds = []
            for i in range(r):
                if i < h:
                    kinds.append('S<=' if strictness[i] else 'S<')
                else:
                    kinds.append('L<=' if strictness[i] else 'L<')
            yield h, tuple(kinds)


def U_desset(w, h, kinds):
    m = len(w)
    x = list(w) + [Fraction(2 * h + 1, 2)]
    out = []
    for i in range(1, m + 1):
        a, b = x[i - 1], x[i]
        if a > b or (a == b and kinds[a - 1] in ('S<=', 'L<=')):
            out.append(i)
    return out


def AU(c, h, kinds):
    r = {}
    for w in rearrangements(c):
        D = U_desset(w, h, kinds)
        s, e = len(D), sum(D)
        r.setdefault(s, {})
        r[s][e] = r[s].get(e, 0) + 1
    return {s: P(p) for s, p in r.items()}


def gauss_conv(n, k, convention):
    """(10.1.1) gives 0 outside 0<=k<=n; 'count' takes [k-1, k]... as the generating count (1 when k = 0)."""
    if convention == "count" and k == 0:
        return ONE
    return gauss(n, k)


def U_factor(kind, ci, s, convention):
    if kind == 'S<':
        return gauss_conv(ci + s, ci, convention)
    if kind == 'S<=':
        return shift(gauss_conv(s + 1, ci, convention), ci * (ci - 1) // 2)
    if kind == 'L<':
        return shift(gauss_conv(ci + s - 1, ci, convention), ci)
    return shift(gauss_conv(s, ci, convention), ci * (ci + 1) // 2)


def U_seq_count(kind, ci, s):
    """direct generating count of the sequences in the 10.2.2 proof sketch"""
    if kind == 'S<':
        return gen(noninc(ci, s, 0))
    if kind == 'S<=':
        return gen(strict(ci, s, 0))
    if kind == 'L<':
        return gen(noninc(ci, s, 1))
    return gen(strict(ci, s, 1))


bad = {"printed": [], "count": []}
bad_seq = []
cases = 0
for r in range(1, 4):
    for h, kinds in U_partitions(r):
        for c in comps(r, 6):
            n = sum(c)
            A = AU(c, h, kinds)
            for s in range(7):
                cases += 1
                lhs = {}
                for d, p in A.items():
                    if d <= s:
                        lhs = padd(lhs, pmul(p, tq_coeff(1 + n, s - d)))
                for conv in ("printed", "count"):
                    rhs = pmul(*[U_factor(kinds[i], c[i], s, conv) for i in range(r)])
                    if lhs != rhs:
                        bad[conv].append((h, kinds, c, s))
                seqs = pmul(*[U_seq_count(kinds[i], c[i], s) for i in range(r)])
                if lhs != seqs:
                    bad_seq.append((h, kinds, c, s))
report(f"H9 Problem 10.2.2 identity with the sequence counts of its proof sketch; r<=3, every U, |c|<=6, s<=6 ({cases} cases)", not bad_seq, str(bad_seq[:3]))
report(f"H9 Problem 10.2.2 identity as printed with (10.1.1) (Gaussian binomial 0 outside 0<=k<=n): {len(bad['printed'])} failures of {cases}", not bad["printed"],
       ("all failures have s = 0 and c_i = 0 for some i in L< : " + str(all(x[3] == 0 and any(x[1][i] == 'L<' and x[2][i] == 0 for i in range(len(x[2]))) for x in bad["printed"])) + "; first " + str(bad["printed"][:2])) if bad["printed"] else "")
report(f"H9 Problem 10.2.2 identity with [-1, 0] read as 1 (empty sequence counted once)", not bad["count"], str(bad["count"][:3]))

# 10.2.3: factorial form, coefficientwise: coefficient of u^c in the product of q-Pochhammer factors


def poch_series(kind, s, NU):
    """coefficients (as q-polys) of u^n, n<=NU, in the per-letter factor of 10.2.3"""
    if kind == 'S<':      # 1/(u;q)_{s+1}
        return [tq_coeff(s + 1, n) for n in range(NU + 1)]
    if kind == 'S<=':     # (-u;q)_{s+1}
        return [shift(gauss(s + 1, n), n * (n - 1) // 2) for n in range(NU + 1)]
    if kind == 'L<':      # 1/(qu;q)_s
        return [shift(tq_coeff(s, n), n) for n in range(NU + 1)]
    return [shift(gauss(s, n), n * (n - 1) // 2 + n) for n in range(NU + 1)]  # (-qu;q)_s


bad = []
for r in range(1, 4):
    for h, kinds in U_partitions(r):
        for s in range(6):
            fac = [poch_series(kinds[i], s, 6) for i in range(r)]
            for c in comps(r, 6):
                n = sum(c)
                A = AU(c, h, kinds)
                lhs = {}
                for d, p in A.items():
                    if d <= s:
                        lhs = padd(lhs, pmul(p, tq_coeff(1 + n, s - d)))
                rhs = pmul(*[fac[i][c[i]] for i in range(r)])
                if lhs != rhs:
                    bad.append((h, kinds, c, s))
report("H9 Problem 10.2.3 (factorial q-series form), r<=3, every U, |c|<=6, s<=5", not bad, str(bad[:3]))

bad = []
for r in range(1, 3):
    for h, kinds in U_partitions(r):
        # a_inf per letter as q-series to degree DQ, u-degree<=6
        fac = []
        for i in range(r):
            k = kinds[i]
            if k == 'S<':
                f = [sinv(qpoch_q(n)) for n in range(7)]                       # 1/(u;q)_inf
            elif k == 'S<=':
                f = [strunc(shift(sinv(qpoch_q(n)), n * (n - 1) // 2)) for n in range(7)]  # (-u;q)_inf
            elif k == 'L<':
                f = [strunc(shift(sinv(qpoch_q(n)), n)) for n in range(7)]      # 1/(qu;q)_inf
            else:
                f = [strunc(shift(sinv(qpoch_q(n)), n * (n + 1) // 2)) for n in range(7)]  # (-qu;q)_inf
            fac.append(f)
        for c in comps(r, 6):
            n = sum(c)
            A = AU(c, h, kinds)
            A1 = padd(*A.values()) if A else {}
            lhs = smul(A1, sinv(qpoch_q(n)))
            rhs = ONE
            for i in range(r):
                rhs = smul(rhs, fac[i][c[i]])
            if lhs != rhs:
                bad.append((h, kinds, c))
report(f"H9 Problem 10.2.4 (t = 1 limit), r<=2, every U, |c|<=6, q-degree<={DQ}", not bad, str(bad[:3]))

# ---------------- H10: Problems 10.3.1, 10.4.1, 10.4.2 ----------------


def tmul(a, b):
    r = {}
    for s1, p1 in a.items():
        for s2, p2 in b.items():
            r[s1 + s2] = padd(r.get(s1 + s2, {}), pmul(p1, p2))
    return {k: v for k, v in r.items() if v}


def tadd(*xs):
    r = {}
    for a in xs:
        for s, p in a.items():
            r[s] = padd(r.get(s, {}), p)
    return {k: v for k, v in r.items() if v}


def tscale(a, p):
    return {s: pmul(v, p) for s, v in a.items() if pmul(v, p)}


def Atq(A):
    return {s: shift(p, s) for s, p in A.items()}


bad1, bad2, bad2alt = [], [], []
for r in range(2, 5):
    for h in range(1, r):
        kinds = tuple(['S<'] * h + ['L<='] * (r - h))
        for c in comps(r, 6):
            n = sum(c)
            A = AU(c, h, kinds)
            ch = list(c); ch[h - 1] += 1
            B = AU(tuple(ch), h, kinds)
            lhs = tscale(B, padd(ONE, mono(c[h - 1] + 1, -1)))
            rhs = tadd(tmul({0: ONE, 1: mono(1 + n, -1)}, A), tscale(tmul({0: ONE, 1: mono(0, -1)}, Atq(A)), mono(c[h - 1] + 1, -1)))
            if lhs != rhs:
                bad1.append((h, c))
            cr = list(c); cr[r - 1] += 1
            B = AU(tuple(cr), h, kinds)
            k = c[r - 1]
            lhs = tscale(B, padd(ONE, mono(-k - 1, -1)))
            rhs = tadd(tscale(tmul({0: ONE, 1: mono(1 + n, -1)}, A), mono(0, -1)),
                       tscale(tmul({0: ONE, 1: mono(0, -1)}, Atq(A)), mono(-k, -1)))
            if lhs != rhs:
                bad2.append((h, c))
            rhs_fix = tadd(tscale(tmul({0: ONE, 1: mono(1 + n, -1)}, A), mono(0, -1)),
                           tscale(tmul({0: ONE, 1: mono(0, -1)}, Atq(A)), mono(-k, 1)))
            if lhs != rhs_fix:
                bad2alt.append((h, c))
report("H10 Problem 10.3.1 first recurrence (letter h), 2<=r<=4, 1<=h<r, |c|<=6", not bad1, str(bad1[:3]))
report("H10 Problem 10.3.1 second recurrence as printed (letter r, negative powers), 2<=r<=4, 1<=h<r, |c|<=6", not bad2, str(bad2[:3]))
report(f"H10 Problem 10.3.1 second recurrence as printed fails in {len(bad2)} cases; with the last term's sign changed to +q^(-c_r)(1-t)A(tq,q) it holds in all cases", not bad2alt, str(bad2alt[:3]))

bad = []
for r in range(2, 5):
    for h in range(1, r):
        kinds = tuple(['S<'] * h + ['L<='] * (r - h))
        for s in range(6):
            fac = [poch_series(kinds[i], s, 6) for i in range(r)]
            for c in comps(r, 6):
                n = sum(c)
                A = AU(c, h, kinds)
                lhs = {}
                for d, p in A.items():
                    if d <= s:
                        lhs = padd(lhs, pmul(p, tq_coeff(1 + n, s - d)))
                if lhs != pmul(*[fac[i][c[i]] for i in range(r)]):
                    bad.append((h, c, s))
report("H10 Problem 10.4.1, 2<=r<=4, 1<=h<r, |c|<=6, s<=5", not bad, str(bad[:3]))

bad = []
Ahr = {}
for r in range(1, 8):
    for h in range(0, r + 1):
        kinds = tuple(['S<'] * h + ['L<='] * (r - h))
        A = AU((1,) * r, h, kinds)
        Ahr[h, r] = A
        for s in range(8):
            lhs = {}
            for d, p in A.items():
                if d <= s:
                    lhs = padd(lhs, pmul(p, tq_coeff(1 + r, s - d)))
            rhs = pmul(*([qint(s + 1)] * h + [shift(qint(s), 1)] * (r - h)))
            if lhs != rhs:
                bad.append((r, h, s))
    # h = r is the q-Eulerian polynomial by (des, maj)
    if not tpoly_eq(Ahr[r, r], A_desmaj((1,) * r)):
        bad.append(("eulerian", r))
# EGF: coefficient of u^r t^s x^{r-h} y^h: binom(r,h) [t^s] A^h_r/(t;q)_{r+1} == binom(r,h) (q[s])^{r-h} [s+1]^h
for r in range(1, 8):
    for s in range(6):
        for h in range(r + 1):
            lhs = {}
            for d, p in Ahr[h, r].items():
                if d <= s:
                    lhs = padd(lhs, pmul(p, tq_coeff(1 + r, s - d)))
            lhs = {k: v * comb(r, h) for k, v in lhs.items()}
            # coefficient of x^{r-h} y^h in (x q[s] + y [s+1])^r
            rhs = {k: v * comb(r, h) for k, v in pmul(*([shift(qint(s), 1)] * (r - h) + [qint(s + 1)] * h)).items()}
            if P(lhs) != P(rhs):
                bad.append(("egf", r, s, h))
report("H10 Problem 10.4.2 for r<=7 (all h), A^r_r = q-Eulerian (des, maj), and the exponential generating function to u-degree 7", not bad, str(bad[:3]))

# ---------------- H11: Problems 10.4.3, 10.4.4 ----------------


def rsk(w):
    P_, Q_ = [], []
    for k, x in enumerate(w, 1):
        row = 0
        while True:
            if row == len(P_):
                P_.append([x]); Q_.append([k]); break
            R = P_[row]
            pos = next((j for j, y in enumerate(R) if y > x), None)
            if pos is None:
                R.append(x); Q_[row].append(k); break
            R[pos], x = x, R[pos]
            row += 1
    return tuple(map(tuple, P_)), tuple(map(tuple, Q_))


def syt_desset(Q):
    rowof = {}
    for a, row in enumerate(Q):
        for v in row:
            rowof[v] = a
    n = len(rowof)
    return [i for i in range(1, n) if rowof[i + 1] > rowof[i]]


bad = []
cnt = 0
for r in range(1, 4):
    for c in comps(r, 7):
        for w in rearrangements(c):
            cnt += 1
            Pt, Qt = rsk(w)
            if syt_desset(Qt) != desset(w):
                bad.append(w)
report(f"H11 RSK: Des(w) = Des(Q) with i a descent of Q iff i+1 lies in a strictly lower row (English); all words r<=3, |c|<=7 ({cnt})", not bad, str(bad[:3]))


def syt(shape):
    return ssyt_standard(shape)


def ssyt_standard(shape):
    n = sum(shape)
    out = []
    rows = [[] for _ in shape]

    def rec(k):
        if k > n:
            out.append(tuple(tuple(r) for r in rows))
            return
        for a in range(len(shape)):
            if len(rows[a]) < shape[a] and (a == 0 or len(rows[a - 1]) > len(rows[a])):
                rows[a].append(k)
                rec(k + 1)
                rows[a].pop()

    rec(1)
    return out


def principal(lam, k):
    """s_lambda(1, q, ..., q^k) by enumerating SSYT with entries 0..k"""
    r = {}
    for T in ssyt(lam, k, lo=0):
        e = sum(sum(row) for row in T)
        r[e] = r.get(e, 0) + 1
    return P(r)


bad = []
for n in range(1, 7):
    for lam in partitions(n):
        L = {}
        for Q in ssyt_standard(lam):
            D = syt_desset(Q)
            L.setdefault(len(D), {})
            L[len(D)][sum(D)] = L[len(D)].get(sum(D), 0) + 1
        L = {s: P(p) for s, p in L.items()}
        # (t;q)_{n+1} = sum_j (-1)^j q^{C(j,2)} [n+1, j] t^j
        tq = {j: shift({k: v * (-1) ** j for k, v in gauss(n + 1, j).items()}, j * (j - 1) // 2) for j in range(n + 2)}
        S = {k: principal(lam, k) if len(lam) <= k + 1 else {} for k in range(n + 2)}
        for s in range(n + 2):
            rhs = {}
            for j in range(0, s + 1):
                rhs = padd(rhs, pmul(tq[j], S.get(s - j, {})))
            if P(L.get(s, {})) != rhs:
                bad.append((lam, s))
report("H11 Problem 10.4.3 (t-extension) with that descent convention, all lambda with |lambda|<=6, every t-degree", not bad, str(bad[:3]))

# 10.4.4 chain: sum_lambda K_{lambda,c} [t^s] sum_k t^k s_lambda(1..q^k) == prod_i [c_i+s, s]
bad = []
for r in range(1, 4):
    for c in comps(r, 5):
        n = sum(c)
        for s in range(5):
            acc = {}
            for lam in partitions(n) if n else [()]:
                if len(lam) > r:
                    continue
                K = sum(1 for T in ssyt(lam, r) if content(T, r) == c) if n else 1
                if K and (len(lam) <= s + 1):
                    acc = padd(acc, {k: v * K for k, v in (principal(lam, s) if n else ONE).items()})
            if acc != pmul(*[gauss(ci + s, s) for ci in c]):
                bad.append((c, s))
report("H11 Problem 10.4.4 chain: sum_lambda K_{lambda,c} s_lambda(1,...,q^s) = prod_i [c_i+s, s] (Cauchy), r<=3, |c|<=5, s<=4", not bad, str(bad[:3]))

# ---------------- H12: Problem 10.5.1 ----------------
table = {(0, 0): ONE, (1, 0): ONE, (2, 0): ONE, (2, 1): {1: 1}, (3, 0): ONE, (3, 1): {1: 2, 2: 2}, (3, 2): {3: 1},
         (4, 0): ONE, (4, 1): {1: 3, 2: 5, 3: 3}, (4, 2): {3: 3, 4: 5, 5: 3}, (4, 3): {6: 1}}
ok = True
for r in range(0, 5):
    A = A_desmaj((1,) * r) if r else {0: ONE}
    for s in range(0, 4):
        if P(A.get(s, {})) != P(table.get((r, s), {})):
            ok = False
report("H12 Problem 10.5.1 table of A^r_{r,s}(q), r<=4", ok)

Ar = {r: A_desmaj((1,) * r) for r in range(1, 10)}
Ar[0] = {0: ONE}
bad = []
for r in range(2, 10):
    for s in range(1, r):
        rhs = padd(pmul(qint(1 + s), Ar[r - 1].get(s, {})), shift(pmul(qint(r - s), Ar[r - 1].get(s - 1, {})), s))
        if P(Ar[r].get(s, {})) != rhs:
            bad.append((r, s))
    if Ar[r].get(0) != ONE or any(s >= r for s in Ar[r]):
        bad.append(("init", r))
report("H12 recurrence (*) and its initial conditions, r<=9", not bad, str(bad[:3]))


def eul(x):
    e = 0
    for k in range(1, len(x)):
        if x[k] >= e + 1:
            e += 1
    return e


def SE(r):
    return list(product(*[range(i) for i in range(1, r + 1)]))


bad = []
for r in range(1, 9):
    dist = {}
    for x in SE(r):
        dist.setdefault(eul(x), {})
        dist[eul(x)][sum(x)] = dist[eul(x)].get(sum(x), 0) + 1
    if not tpoly_eq({s: P(p) for s, p in dist.items()}, Ar[r]):
        bad.append(r)
report("H12 (eul as Eulerian f, sum as Mahonian g) on SE_r has the (des, maj) distribution, r<=8", not bad, str(bad))


def check_EM(name, E, f, g, psi, rmax):
    """(**) with psi: (w', j) -> w a bijection E_{r-1} x [0, r-1] -> E_r"""
    badl = []
    for r in range(2, rmax + 1):
        imgs = set()
        for wp in E(r - 1):
            for j in range(r):
                w = psi(wp, j, r)
                imgs.add(w)
                fp = f(wp)
                if g(w) != g(wp) + j:
                    badl.append(("g", r, wp, j, w))
                if f(w) != (fp if j <= fp else fp + 1):
                    badl.append(("f", r, wp, j, w))
        if imgs != set(E(r)):
            badl.append(("bij", r))
    return badl


def psi_SE(wp, j, r):
    return tuple(wp) + (j,)


badSE = check_EM("SE", SE, eul, sum, psi_SE, 8)
report("H12 question 2): (**) for f = eul, g = sum, psi = append j; bijection; r<=8", not badSE, str(badSE[:2]))
# the printed order (f, g) = (sum, eul)
bad_rev = check_EM("SE rev", SE, sum, eul, psi_SE, 5)
report(f"H12 question 2) read literally as (f, g) = (sum, eul): {len(bad_rev)} violations of (**) for r<=5", not bad_rev)

# question 1) literal reading: A_{r,s}(q) = sum_l #{f = l, g = s} q^l with (f,g) = (des, maj)
lit_ok = True
for r in range(1, 6):
    lit = {}
    for w in permutations(range(1, r + 1)):
        lit.setdefault(maj(w), {})
        lit[maj(w)][des(w)] = lit[maj(w)].get(des(w), 0) + 1
    if not tpoly_eq({s: P(p) for s, p in lit.items()}, Ar[r]):
        lit_ok = False
report("H12 question 1) read literally (f indexes the q-exponent l, g the index s) reproduces the table", lit_ok)


def Sr(r):
    return list(permutations(range(1, r + 1)))


def psi_desmaj(wp, j, r):
    x = [0] + list(wp) + [INF]
    m = r - 1
    s_ = [i for i in range(1, m) if x[i] > x[i + 1]]   # descent slots i (between x_i, x_{i+1}), 1<=i<=r-2
    lab = {m: 0}
    for k, i in enumerate(sorted(s_, reverse=True), 1):
        lab[i] = k
    nd = [i for i in range(0, m) if x[i] < x[i + 1]]
    for k, i in enumerate(nd, len(s_) + 1):
        lab[i] = k
    assert sorted(lab.values()) == list(range(r))
    i = [k for k, v in lab.items() if v == j][0]
    return tuple(wp[:i]) + (r,) + tuple(wp[i:])


INF = 10 ** 9


def exc(w):
    return sum(1 for k, x in enumerate(w, 1) if x > k)


def den(w):
    """(10.11.3) for permutations: excedance index + imv(Ex) + inv(Nex); imv counts weak inversions x_i >= x_j, i < j (10.11.2)."""
    E = [k for k, x in enumerate(w, 1) if x > k]
    Ex = [w[k - 1] for k in E]
    Nex = [x for k, x in enumerate(w, 1) if x <= k]
    imv = sum(1 for a in range(len(Ex)) for b in range(a + 1, len(Ex)) if Ex[a] >= Ex[b])
    return sum(E) + imv + inv(Nex)


def psi_excden(wp, j, r):
    w = list(wp)
    m = r - 1
    exc_pos = sorted([k for k in range(1, m + 1) if w[k - 1] > k], key=lambda k: -w[k - 1])
    non_pos = sorted([k for k in range(1, m + 1) if w[k - 1] <= k], key=lambda k: w[k - 1])
    idx = [None] + exc_pos + non_pos          # idx[1..m] = i_1..i_{r-1}
    s = len(exc_pos)
    val = lambda mm: r if mm == 0 else wp[idx[mm] - 1]
    if j == 0:
        return tuple(wp) + (r,)
    new = list(wp)
    top = j if j <= s else s
    for mm in range(1, top + 1):
        new[idx[mm] - 1] = val(mm - 1)
    ins = val(j) if j <= s else val(s)
    p = idx[j]
    return tuple(new[:p - 1]) + (ins,) + tuple(new[p - 1:])


# worked examples of question 4)
wp = (3, 2, 5, 4, 1)
ex_ok = psi_excden(wp, 1, 6) == (3, 2, 5, 6, 4, 1) and psi_excden(wp, 3, 6) == (5, 2, 6, 4, 3, 1)
report("H12 question 4) worked examples psi_6(32541, 1) = 325641 and psi_6(32541, 3) = 526431", ex_ok,
       f"{psi_excden(wp, 1, 6)} {psi_excden(wp, 3, 6)}")
b3 = check_EM("desmaj", Sr, des, maj, psi_desmaj, 7)
report("H12 question 3): (**) for (des, maj) with the slot labelling; bijection; r<=7", not b3, str(b3[:2]))
def coding(psi, r):
    """Psi: E_r -> SE_r by inverting psi recursively"""
    table_ = {}
    for rr in range(1, r + 1):
        if rr == 1:
            table_[(1,)] = (0,)
            continue
        inv_ = {}
        for wp in Sr(rr - 1):
            for j in range(rr):
                inv_[psi(wp, j, rr)] = (wp, j)
        for w in Sr(rr):
            wp, j = inv_[w]
            table_[w] = table_[wp] + (j,)
    return table_


b4 = check_EM("excden", Sr, exc, den, psi_excden, 7)
report(f"H12 question 4): (**) for (exc, den) with the printed insertion map (which reproduces both worked examples): {len(b4)} violations for r<=7; first {b4[:1]}", not b4)
from collections import defaultdict
inj = {}
for r in range(2, 8):
    seen = defaultdict(list)
    for wp_ in Sr(r - 1):
        for j in range(r):
            seen[psi_excden(wp_, j, r)].append((wp_, j))
    inj[r] = len(seen)
coll = [(k, v) for k, v in defaultdict(list, {}).items()]
seen4 = defaultdict(list)
for wp_ in Sr(3):
    for j in range(4):
        seen4[psi_excden(wp_, j, 4)].append((wp_, j))
witness = next((k, v) for k, v in seen4.items() if len(v) > 1)
report(f"H12 question 4) printed map is not injective: images {[(r, inj[r], factorial(r)) for r in inj]} (distinct images, |S_r|); witness psi_4{witness[1][0]} = psi_4{witness[1][1]} = {witness[0]}", False)
jd = True
for r in range(1, 8):
    d1, d2 = {}, {}
    for w in Sr(r):
        d1[exc(w), den(w)] = d1.get((exc(w), den(w)), 0) + 1
        d2[des(w), maj(w)] = d2.get((des(w), maj(w)), 0) + 1
    jd = jd and d1 == d2
report("H12 question 4) conclusion: (exc, den) and (des, maj) have the same joint distribution on S_r, r<=7, so some psi with (**) exists (match statistic classes through the (des, maj) psi); the printed psi is not one", jd)
bad = []
for r in range(1, 8):
    Cd = coding(psi_desmaj, r)
    if any((des(w), maj(w)) != (eul(Cd[w]), sum(Cd[w])) for w in Sr(r)) or len(set(Cd[w] for w in Sr(r))) != factorial(r):
        bad.append(r)
report("H12 question 5) the (des, maj)-coding is a bijection S_r -> SE_r with des = eul, maj = sum (f = eul, g = sum; printed 'f = sum, g = eul' is the swap); r<=7. Theta needs the (exc, den)-coding, which the printed psi does not provide", not bad, str(bad))

print(f"elapsed {time.time() - T0:.1f}s")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_problems.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
