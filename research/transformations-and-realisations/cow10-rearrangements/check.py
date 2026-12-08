"""Exhaustive checks of hypotheses H1-H8 of LOG.md (cow ch. 10). Output: check.out."""
import sys
from collections import Counter, defaultdict
from itertools import product, permutations
from math import comb, factorial

from rearr import *

T = lambda s: tuple(int(c) for c in s)
FAIL = []


def report(tag, ok, detail=""):
    print(f"{tag}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAIL.append(tag)
    sys.stdout.flush()


def words(alpha, maxlen, minlen=1):
    for m in range(minlen, maxlen + 1):
        yield from product(alpha, repeat=m)


def perms(n):
    return permutations(range(1, n + 1))


# ---------------- H1 ----------------
print("== H1 Lemma 10.2.1")
ok, cnt = True, 0
for w in list(words((1, 2, 3), 8)) + [p for n in range(1, 8) for p in perms(n)]:
    allf = all_increasing_factorisations(w)
    if allf != [increasing_factorisation(w)]:
        ok = False
        print("  counterexample", w, allf)
        break
    cnt += 1
report("H1 unique increasing factorisation", ok, f"{cnt} words")
report("H1 example p.186 (1)", increasing_factorisation(T("563182947")) == [(5,), (6, 3, 1), (8, 2), (9, 4, 7)])
report("H1 example p.186 (2)", increasing_factorisation(T("311264622665175")) == [T("3112"), T("64"), T("622"), T("6"), T("651"), T("75")])

# ---------------- H2 ----------------
print("== H2 first fundamental transformation on permutations")
w = T("386951427")
report("H2 Example 10.2.2 forward", fft_perm(w) == T("563182947"))
report("H2 Example 10.2.2 inverse", fft_perm_inverse(T("563182947")) == w)
for n in range(1, 9):
    P = list(perms(n))
    img = [fft_perm(p) for p in P]
    bij = len(set(img)) == len(P) and all(fft_perm_inverse(fft_perm(p)) == p for p in P)
    same = all(fft_perm(p) == fft_word(p) for p in P)
    law = all(nu(p, a, b) == xi(h, a, b) for p, h in zip(P, img) for a in range(1, n + 1) for b in range(a + 1, n + 1)) if n <= 7 else all(E(p) == D(h) for p, h in zip(P, img))
    dE = Counter(E(p) for p in P)
    dD = Counter(D(p) for p in P)
    report(f"H2 n={n} bijection, 10.5 restriction equal, nu=xi (E=D for n=8), E~D", bij and same and law and dE == dD, f"Eulerian {[dD[k] for k in range(n)]}")

# ---------------- H3 ----------------
print("== H3 flow monoid")


class UF:
    def __init__(self):
        self.p = {}

    def f(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def u(self, a, b):
        self.p[self.f(a)] = self.f(b)


alpha = (1, 2, 3)
for m in range(1, 6):
    uf = UF()
    mats = [(t, b) for t in product(alpha, repeat=m) for b in product(alpha, repeat=m)]
    for t, b in mats:
        uf.f((t, b))
        for i in range(m - 1):
            if t[i] != t[i + 1]:
                t2 = t[:i] + (t[i + 1], t[i]) + t[i + 2:]
                b2 = b[:i] + (b[i + 1], b[i]) + b[i + 2:]
                uf.u((t, b), (t2, b2))
    cls_uf = defaultdict(set)
    cls_nf = defaultdict(set)
    for M in mats:
        cls_uf[uf.f(M)].add(M)
        cls_nf[flow_nf(*M)].add(M)
    same = sorted(map(sorted, cls_uf.values())) == sorted(map(sorted, cls_nf.values()))
    inv_ok = all(
        all(W_sub(*M, a) == W_sub(*flow_nf(*M), a) for a in alpha) and Counter(M[0]) == Counter(flow_nf(*M)[0]) and Counter(M[1]) == Counter(flow_nf(*M)[1])
        for M in mats)
    report(f"H3 length {m}: adjacency classes = stable-sort normal-form classes; Lemma 10.3.1 invariants", same and inv_ok, f"{len(cls_nf)} flows")

nfs = sorted({flow_nf(t, b) for m in range(0, 4) for t in product(alpha, repeat=m) for b in product(alpha, repeat=m)})
okR = okL = True
for g in nfs:
    seenR, seenL = {}, {}
    for f in nfs:
        kR = flow_mul(f, g)
        kL = flow_mul(g, f)
        if kR in seenR and seenR[kR] != f:
            okR = False
        if kL in seenL and seenL[kL] != f:
            okL = False
        seenR[kR] = f
        seenL[kL] = f
report("H3 Corollary 10.3.3 right and left cancellation (|f|,|f'|,|f''| <= 3)", okR and okL, f"{len(nfs)} flows")

# ---------------- H4 ----------------
print("== H4 circuit monoid")
for alpha4, L in (((1, 2, 3, 4), 7), ((1, 2, 3), 8)):
    ok = True
    n = 0
    for m in range(1, L + 1):
        classes = defaultdict(list)
        for v in product(alpha4, repeat=m):
            classes[tuple(sorted(v))].append(v)
        for key, cls in classes.items():
            img = {Delta(v) for v in cls}
            circuits = {Gamma(v) for v in cls}
            if img != circuits or len(img) != len(cls):
                ok = False
            for v in cls:
                c = Gamma(v)
                fac = dominated_circuit_factorisation(c)
                prod_c = ((), ())
                for f in fac:
                    prod_c = flow_mul(prod_c, gamma_circ(f))
                if not (all(dominated(f) for f in fac) and all(fac[i][0] <= fac[i + 1][0] for i in range(len(fac) - 1)) and prod_c == c):
                    ok = False
                n += 1
    report(f"H4 Theorem 10.4.1 over {alpha4} length <= {L}: Delta bijective on each content class, peeling gives a dominated circuit factorisation", ok, f"{n} circuits")

# brute-force uniqueness independent of the peeling walk
from functools import lru_cache


def dom_words_from(content, M):
    """All dominated words with first letter M using a sub-multiset of content (content includes M)."""
    rest = Counter(content)
    rest[M] -= 1
    out = []

    def rec(pref, rem):
        out.append((M,) + pref)
        for x in list(rem):
            if rem[x] > 0 and x < M:
                rem[x] -= 1
                rec(pref + (x,), rem)
                rem[x] += 1

    rec((), rest)
    return out


def right_divide(c, d):
    """c = c' d in the flow monoid? Return c' or None (columns of d must be a suffix of each W^t)."""
    top, bot = c
    cols = defaultdict(list)
    for t, b in zip(top, bot):
        cols[t].append(b)
    dcols = defaultdict(list)
    for t, b in zip(*flow_nf(*d)):
        dcols[t].append(b)
    for t, l in dcols.items():
        if len(cols[t]) < len(l) or cols[t][len(cols[t]) - len(l):] != l:
            return None
        cols[t] = cols[t][:len(cols[t]) - len(l)]
    nt, nb = [], []
    for t in sorted(cols):
        for b in cols[t]:
            nt.append(t)
            nb.append(b)
    return tuple(nt), tuple(nb)


@lru_cache(maxsize=None)
def count_dcf(c, bound):
    if not c[0]:
        return 1
    tot = 0
    for M in set(c[1]):
        if M > bound:
            continue
        for x in dom_words_from(c[1], M):
            cp = right_divide(c, gamma_circ(x))
            if cp is not None and Counter(cp[0]) == Counter(cp[1]):
                tot += count_dcf(cp, M)
    return tot


ok = True
n = 0
for v in words((1, 2, 3, 4), 6):
    if count_dcf(Gamma(v), 10 ** 9) != 1:
        ok = False
        print("  non-unique", v, count_dcf(Gamma(v), 10 ** 9))
        break
    n += 1
report("H4 brute-force: exactly one dominated circuit factorisation (all candidate last factors searched), length <= 6 over 4 letters", ok, f"{n} circuits")

# Problem 10.4.1
w, wp = T("311454"), T("52243")
report("H4 Problem 10.4.1 example 311454 tau 52243 = 31521245443", intercalation(w, wp) == T("31521245443"))
ok = all(intercalation(a, b) == intercalation_formula(a, b) for a in words((1, 2, 3), 4, 0) for b in words((1, 2, 3), 4, 0))
report("H4 Problem 10.4.1 formula w_1 w'_1 ... w_n w'_n (lengths <= 4, 3 letters)", ok)

# Problem 10.4.2: circuits as traces of cycles, disjoint cycles commuting
cycles = []
for k in range(1, 4):
    for S in permutations((1, 2, 3), k):
        if S[0] == min(S):  # one rotation representative
            cycles.append(gamma_circ_c := (delta(S), S))
cycles = sorted({flow_nf(*c) for c in cycles})


def letters_of(c):
    return set(c[1])


def trace_key(seq):
    """Projection characterisation of trace equality: for each dependent pair (sharing a letter), the projected subsequence."""
    key = []
    for i, c in enumerate(cycles):
        for j, d in enumerate(cycles):
            if j >= i and letters_of(c) & letters_of(d):
                key.append((i, j, tuple(x for x in seq if x in (i, j))))
    return tuple(key)


ok = True
by_circuit = defaultdict(set)
for L in range(0, 6):
    def rec(seq, length):
        if length == L:
            prod_c = ((), ())
            for x in seq:
                prod_c = flow_mul(prod_c, cycles[x])
            by_circuit[prod_c].add(trace_key(seq))
            return
        for i, c in enumerate(cycles):
            if length + len(c[0]) <= L:
                rec(seq + (i,), length + len(c[0]))
    rec((), 0)
allc = {Gamma(v) for v in words((1, 2, 3), 5, 0)}
gen = set(by_circuit) == allc
inj = all(len(s) == 1 for s in by_circuit.values())
report("H4 Problem 10.4.2 (3 letters, length <= 5): cycles generate C(A); products equal iff trace-equivalent under disjoint commutation", gen and inj, f"{len(allc)} circuits, {len(cycles)} cycles")

# ---------------- H5 ----------------
print("== H5 first fundamental transformation on words")
w = T("31514226672615")
h = fft_word(w)
report("H5 Example 10.5.3", h == T("31126422665175") and increasing_factorisation(h) == [T("3112"), T("6422"), T("6"), T("651"), T("75")] and fft_word_inverse(h) == w and E(w) == 6 == D(h))
for alpha5, L in (((1, 2, 3), 8), ((1, 2, 3, 4), 7)):
    ok = True
    n = 0
    letters = alpha5
    for m in range(1, L + 1):
        img = set()
        for v in product(alpha5, repeat=m):
            hv = fft_word(v)
            img.add(hv)
            if sorted(hv) != sorted(v) or fft_word_inverse(hv) != v:
                ok = False
            if any(nu(v, a, b) != xi(hv, a, b) or nu(v, a, b) != eta(Delta(hv), a, b) for a in letters for b in letters if a < b):
                ok = False
            n += 1
        if len(img) != len(alpha5) ** m:
            ok = False
    report(f"H5 Theorems 10.5.1-10.5.2 over {alpha5} length <= {L}: bijective, rearrangement, nu_ab = eta_ab(Delta) = xi_ab(hat) for a<b", ok, f"{n} words")

# ---------------- H6 ----------------
print("== H6 second fundamental transformation")
w = T("442341323")
tr = []
Phi_algorithm(w, tr)
printed = [T(s) for s in ("4", "44", "442", "2443", "24434", "244341", "2344143", "32444132", "321444323")]
report("H6 worked example p. 200 (INV 20, DOWN {2,5,7}, MAJ 14)", INV(w) == 20 and DOWN(w) == {2, 5, 7} and MAJ(w) == 14)
report("H6 worked example p. 202 (every w'_i as printed, Phi = 321444323, INV Phi = 14)", tr == printed and Phi(w) == T("321444323") and INV(Phi(w)) == 14)
for alpha6, L in (((1, 2, 3), 8), ((1, 2), 12)):
    ok = aux = True
    n = 0
    for m in range(1, L + 1):
        img = set()
        for v in product(alpha6, repeat=m):
            f = Phi(v)
            img.add(f)
            if f != Phi_algorithm(v) or sorted(f) != sorted(v) or INV(f) != MAJ(v) or Phi_inverse_algorithm(f) != v:
                ok = False
            # the five relations of the proof of Theorem 10.6.2
            for a in alpha6:
                la = sum(1 for x in v if x <= a)
                ra = m - la
                if INV(v + (a,)) != INV(v) + ra:
                    aux = False
                if v[-1] <= a:
                    if INV(gamma_a(v, a)) != INV(v) - ra or MAJ(v + (a,)) != MAJ(v):
                        aux = False
                else:
                    if INV(gamma_a(v, a)) != INV(v) + la or MAJ(v + (a,)) != MAJ(v) + la + ra:
                        aux = False
            n += 1
        if len(img) != len(alpha6) ** m:
            ok = False
    report(f"H6 Theorem 10.6.2 over {alpha6} length <= {L}: recursion = Algorithm 10.6.1, bijective, rearrangement, INV Phi = MAJ, Problem 10.6.1 inverts", ok, f"{n} words")
    report(f"H6 proof relations (INV wa, INV gamma_a, MAJ wa) over {alpha6} length <= {L}", aux)

# Problem 10.6.2
import sympy as sp
q = sp.symbols("q")


def qint(m):
    return sum(q ** i for i in range(m)) if m > 0 else sp.Integer(1)


def qfact(m):
    r = sp.Integer(1)
    for i in range(1, m + 1):
        r *= qint(i)
    return r


ok = True
for ms in [(1, 1), (2, 1), (2, 2), (3, 1), (1, 1, 1), (2, 1, 1), (2, 2, 1), (3, 2), (2, 2, 2), (3, 2, 1), (1, 1, 1, 1, 1), (3, 3, 2)]:
    base = tuple(i + 1 for i, k in enumerate(ms) for _ in range(k))
    X = set(permutations(base))
    gi = sum(q ** INV(x) for x in X)
    gm = sum(q ** MAJ(x) for x in X)
    qm = sp.cancel(qfact(sum(ms)) / sp.prod([qfact(k) for k in ms]))
    ok &= sp.expand(gi - qm) == 0 and sp.expand(gm - qm) == 0
report("H6 Problem 10.6.2 q-multinomial = sum q^INV = sum q^MAJ (12 contents up to length 8)", ok)

# Problem 10.6.3
inv = inverse_perm
for n in range(1, 9):
    P = list(perms(n))
    Phid = {p: Phi(p) for p in P}
    Phiinv = {v: k for k, v in Phid.items()}
    idown = all(IDOWN(Phid[p]) == IDOWN(p) for p in P)
    Psi_rl = {p: inv(Phid[inv(Phiinv[inv(p)])]) for p in P}  # i Phi i Phi^-1 i applied right to left
    Psi_lr = {p: Phiinv[inv(Phid[inv(p)])] for p in P}  # same symbols applied left to right: i, Phi, i, Phi^-1, i -> Phi^-1(i(Phi(i(.)))) then i
    Psi_lr = {p: inv(Phiinv[inv(Phid[inv(p)])]) for p in P}
    rl = len(set(Psi_rl.values())) == len(P) and all(MAJ(Psi_rl[p]) == INV(p) and INV(Psi_rl[p]) == MAJ(p) for p in P)
    lr = len(set(Psi_lr.values())) == len(P) and all(MAJ(Psi_lr[p]) == INV(p) and INV(Psi_lr[p]) == MAJ(p) for p in P)
    stats = {"MAJ": MAJ, "INV": INV, "IMAJ": IMAJ}
    dists = {}
    for a, b in [("MAJ", "INV"), ("IMAJ", "INV"), ("IMAJ", "MAJ"), ("MAJ", "IMAJ"), ("INV", "IMAJ"), ("INV", "MAJ")]:
        dists[(a, b)] = Counter((stats[a](p), stats[b](p)) for p in P)
    six = len({tuple(sorted(d.items())) for d in dists.values()}) == 1
    report(f"H6 Problem 10.6.3 n={n}: IDOWN Phi = IDOWN", idown)
    report(f"H6 Problem 10.6.3 n={n}: Psi = i Phi i Phi^-1 i swaps (INV, MAJ) read right-to-left / left-to-right", rl or lr, f"right-to-left {rl}, left-to-right {lr}")
    report(f"H6 Problem 10.6.3 n={n}: six ordered pairs equidistributed", six)

# ---------------- H7 ----------------
print("== H7 Sparre-Andersen")
w = (1, -2, 0, 3, -1, 1, -2, 1)
report("H7 Figure 10.1 / p. 204: partial sums and Pi_{8,5} = 3", partial_sums(w) == [0, 1, -1, -1, 2, 1, 2, 0, 1] and Pi_mk(w, 5) == 3)
w1t = tuple(reversed(w[:5]))
ex = (rho(w1t) == (1, 0, 3, -1, -2) and rho(w[5:]) == (1, -2, 1) and RS(rho(w1t)) == ((1, 0, 3), (-1, -2)) and RS(rho(w[5:])) == ((1,), (-2, 1))
      and rho_inv((1,) + (-1, -2)) == (1, -1, -2) and rho_inv((1, 0, 3) + (-2, 1)) == (-2, 1, 3, 0, 1) and p_k(w, 5) == (-2, -1, 1, -2, 1, 3, 0, 1) and Pi_mk(p_k(w, 5), 3) == 5)
report("H7 Example 10.7.4 every printed intermediate", ex)
print("   rho^{-1}(r2 s1) and rho^{-1}(r1 s2) computed:", rho_inv((1, -1, -2)), rho_inv((1, 0, 3, -2, 1)))
alpha7 = (-2, -1, 0, 1, 2)
ok_rho = ok_105 = ok_rs = ok_pk = ok_thm = ok_109 = ok_L = True
n = 0
for m in range(1, 8):
    classes = defaultdict(list)
    for v in product(alpha7, repeat=m):
        classes[tuple(sorted(v))].append(v)
    for key, cls in classes.items():
        img = {rho(v) for v in cls}
        if img != set(cls):
            ok_rho = False
        for v in cls:
            n += 1
            j = Pi_mk(v, 0)
            if Pi_mk(rho(v), j) != 0:
                ok_105 = False
            # Pi_{m,j}(w') = 0 iff j is the first-max index
            fm = first_max_index(v)
            if any((Pi_mk(v, jj) == 0) != (jj == fm) for jj in range(m + 1)):
                ok_rs = False
            r, s = RS(v)
            if not (all(sum(r[i:]) > 0 for i in range(len(r))) and all(sum(s[:i]) <= 0 for i in range(1, len(s) + 1))):
                ok_rs = False
            for k in range(m + 1):
                if Pi_mk(v, k) != k - Pi_mk(tuple(reversed(v[:k])), 0) + Pi_mk(v[k:], 0):
                    ok_109 = False
        for k in range(m + 1):
            img = {}
            for v in cls:
                pv = p_k(v, k)
                img[pv] = v
                if Pi_mk(pv, Pi_mk(v, k)) != k:
                    ok_pk = False
            if len(img) != len(cls) or set(img) != set(cls):
                ok_pk = False
        for k in range(m + 1):
            for jj in range(m + 1):
                if sum(1 for v in cls if Pi_mk(v, k) == jj) != sum(1 for v in cls if Pi_mk(v, jj) == k):
                    ok_thm = False
report("H7 rho bijective on each rearrangement class (m <= 7, letters -2..2)", ok_rho, f"{n} words")
report("H7 (10.7.5) Pi_{m,0}(w) = j  =>  Pi_{m,j}(rho w) = 0", ok_105)
report("H7 (10.7.6) R,S factorisation and |r| = j iff Pi_{m,j} = 0", ok_rs)
report("H7 (10.7.9) decomposition of Pi_{m,k}", ok_109)
report("H7 Theorem 10.7.3: p_k bijective on each class with Pi_{m,j}(p_k w) = k where j = Pi_{m,k}(w)", ok_pk)
report("H7 Theorem 10.7.1 count symmetry", ok_thm)

# ---------------- H8 ----------------
print("== H8 Problems 10.2.1-10.2.3, 10.4.3-10.4.5")
A = {}
for n in range(1, 11):
    if n <= 8:
        c = Counter(D(p) for p in perms(n))
        A[n] = [c[k] for k in range(n)]
    else:
        A[n] = None
rec = {1: [1]}
for n in range(2, 11):
    prev = rec[n - 1] + [0]
    rec[n] = [(k + 1) * prev[k] + (n - k) * (prev[k - 1] if k >= 1 else 0) for k in range(n)]
report("H8 Problem 10.2.1 recurrence A_{n,k} = (k+1)A_{n-1,k} + (n-k)A_{n-1,k-1} (brute force n <= 8)", all(rec[n] == A[n] for n in range(1, 9)))


def R(w):
    return sum(1 for j in range(len(w)) if (0 if j == 0 else w[j - 1]) < w[j])


def E0(w):
    return sum(1 for j, a in enumerate(w, 1) if a >= j)


for n in range(1, 9):
    P = list(perms(n))
    m3, m23 = {}, {}
    ok = True
    for p in P:
        w1 = p[1:] + p[:1]
        w2 = fft_perm(w1)
        w3 = tuple(reversed(w2))
        m3[p] = w3
        m23[w2] = w3
        if not (E0(p) == R(w3) == 1 + D(w2)):
            ok = False
    report(f"H8 Problem 10.2.2 n={n}: w->w3 and w2->w3 bijections, E0(w) = R(w3) = (1+D)(w2)", ok and len(set(m3.values())) == len(P) and len(m23) == len(P))

t, u = sp.symbols("t u")
N = 9
An = {0: sp.Integer(1)}
for n in range(1, N + 1):
    An[n] = sp.expand(sum(c * t ** k for k, c in enumerate(rec[n])))
okA = all(sp.expand(An[n] - (An[n - 1] + t * sum(comb(n - 1, m) * An[m] * An[n - 1 - m] for m in range(0, n - 1)))) == 0 for n in range(2, N + 1))
report("H8 Problem 10.2.3 first recurrence with A_0 = 1 (n = 2..9)", okA)
# second recurrence: tA_n = sum_{0<=m<=n-1} C(n-1,m) tA_m * tA_{n-1-m}; test conventions for the m=0 / m=n-1 terms
for conv_name, tA0 in (("tA_0 = t (literal A_0 = 1)", t), ("tA_0 replaced by 1", sp.Integer(1))):
    tA = {0: tA0}
    for n in range(1, N + 1):
        tA[n] = t * An[n]
    ok2 = all(sp.expand(tA[n] - sum(comb(n - 1, m) * tA[m] * tA[n - 1 - m] for m in range(0, n))) == 0 for n in range(1, N + 1))
    print(f"H8 Problem 10.2.3 printed second recurrence, convention {conv_name}: INFO holds = {ok2}")


def ps_exp(g, N):
    """exp of a power series g (list of coefficients, g[0] = 0) truncated at degree N."""
    f = [sp.Integer(1)] + [0] * N
    for n in range(1, N + 1):
        f[n] = sp.expand(sum(k * g[k] * f[n - k] for k in range(1, n + 1)) / n)
    return f


def ps_recip(g, N):
    f = [sp.cancel(1 / g[0])] + [0] * N
    for n in range(1, N + 1):
        f[n] = sp.cancel(-sum(g[k] * f[n - k] for k in range(1, n + 1)) / g[0])
    return f


def ps_eq(a, b, N):
    return all(sp.simplify(a[n] - b[n]) == 0 for n in range(N + 1))


lhs1 = [sp.Integer(1)] + [An[n] / factorial(n) for n in range(1, N + 1)]
lhs2 = [sp.Integer(1)] + [t * An[n] / factorial(n) for n in range(1, N + 1)]
ex1 = [sp.Integer(0)] + [(t - 1) ** n / factorial(n) for n in range(1, N + 1)]  # exp(ut-u) - 1
den1 = [ex1[0] + 1 - t] + ex1[1:]  # -t + exp(ut-u)
g1 = ps_eq([sp.expand((1 - t) * x) for x in ps_recip(den1, N)], lhs1, N)
ex2 = [sp.Integer(1)] + [(1 - t) ** n / factorial(n) for n in range(1, N + 1)]  # exp(u-ut)
den2 = [1 - t * ex2[0]] + [-t * x for x in ex2[1:]]
g2 = ps_eq([sp.expand((1 - t) * x) for x in ps_recip(den2, N)], lhs2, N)
G1 = [0, sp.Integer(1)] + [t * An[m - 1] / factorial(m) for m in range(2, N + 1)]
e1 = ps_eq(ps_exp(G1, N), lhs1, N)
G2 = [0] + [t * An[n - 1] / factorial(n) for n in range(1, N + 1)]
e2 = ps_eq(ps_exp(G2, N), lhs2, N)
report("H8 Problem 10.2.3 closed EGF 1 + sum A_n u^n/n! = (1-t)/(-t+exp(ut-u)) to u^9", g1)
report("H8 Problem 10.2.3 closed EGF 1 + sum tA_n u^n/n! = (1-t)/(1-t exp(u-ut)) to u^9", g2)
report("H8 Problem 10.2.3 exponential form of the first recurrence (A_0 = 1)", e1)
report("H8 Problem 10.2.3 exponential form of the second recurrence, 1 + sum tA_n u^n/n! = exp sum_{n>=1} tA_{n-1} u^n/n! (tA_0 read as t A_0 = t)", e2)
# the convolution that does hold: left factor H_0 = 1 (u empty), right factor t A_0 = t (v empty)
Hc = {0: sp.Integer(1)}
for n in range(1, N + 1):
    Hc[n] = t * An[n]
okasym = all(sp.expand(t * An[n] - (sum(comb(n - 1, m) * Hc[m] * Hc[n - 1 - m] for m in range(0, n - 1)) + Hc[n - 1] * t)) == 0 for n in range(1, N + 1))
report("H8 Problem 10.2.3 repaired second recurrence: tA_n = sum_{m<=n-2} C(n-1,m) H_m H_{n-1-m} + t H_{n-1}, H_0 = 1, H_k = tA_k", okasym)
resid = [sp.factor(sp.expand(t * An[n] - sum(comb(n - 1, m) * (t * An[m]) * (t * An[n - 1 - m]) for m in range(0, n)))) for n in range(1, 5)]
print("   residual of the printed second recurrence with tA_0 = t, n = 1..4:", resid)
resid1 = [sp.factor(sp.expand(t * An[n] - sum(comb(n - 1, m) * Hc[m] * Hc[n - 1 - m] for m in range(0, n)))) for n in range(1, 5)]
print("   residual with tA_0 = 1 on both sides, n = 1..4:", resid1)

# 10.4.3: (sum mu(c) c)(sum c) = 1 in the circuit algebra over {1,2,3}, truncated at length 6
alphaM = (1, 2, 3)
Lmax = 6
allcirc = [Gamma(v) for v in words(alphaM, Lmax, 0)]


def mu(c):
    bot = c[1]
    if len(set(bot)) != len(bot):
        return 0
    # number of cycles of the partial permutation bottom -> top (columns)
    mp = dict(zip(c[1], c[0]))
    seen, k = set(), 0
    for x in mp:
        if x not in seen:
            k += 1
            y = x
            while y not in seen:
                seen.add(y)
                y = mp[y]
    return (-1) ** k


Mser = {c: mu(c) for c in allcirc if mu(c) != 0}
for side in ("mu*char", "char*mu"):
    prodd = defaultdict(int)
    for c, a in Mser.items():
        for d in allcirc:
            if len(c[0]) + len(d[0]) <= Lmax:
                x, y = (c, d) if side == "mu*char" else (d, c)
                prodd[flow_mul(x, y)] += a
    nz = {k: v for k, v in prodd.items() if v != 0}
    report(f"H8 Problem 10.4.3 ({side}) = 1 up to length {Lmax} over 3 letters", nz == {((), ()): 1}, f"{len(Mser)} circuits with mu != 0")

# 10.4.4 and 10.4.5 in commuting variables
for n in (2, 3):
    b = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"b{i+1}{j+1}"))
    det = sp.expand((sp.eye(n) - b).det())
    S = 0
    for c in allcirc if n == 3 else [Gamma(v) for v in words((1, 2), 6, 0)]:
        if mu(c) != 0:
            S += mu(c) * sp.prod([b[tt - 1, bb - 1] for tt, bb in zip(*c)])
    report(f"H8 Problem 10.4.4 det(I-B) = sum mu(c) beta(c), n={n} (commuting image)", sp.expand(S - det) == 0)
    deg = 4
    tot = sum(sp.prod([b[tt - 1, bb - 1] for tt, bb in zip(*c)]) for c in (Gamma(v) for v in words(tuple(range(1, n + 1)), deg, 0)))
    pr = sp.Poly(sp.expand(tot * det), *list(b))
    low = [m for m in pr.monoms() if sum(m) <= deg and pr.coeff_monomial(m) != 0]
    report(f"H8 Problem 10.4.4 det(I-B)^-1 = sum beta(c) through degree {deg}, n={n}", low == [tuple([0] * n * n)])
import random
random.seed(10)
for n in (2, 3):
    X = sp.symbols(f"X1:{n+1}")
    for trial in range(3):
        Bp = sp.Matrix(n, n, lambda i, j: random.randint(-3, 3))
        lhs = sp.expand(sp.Matrix(n, n, lambda i, j: (1 if i == j else 0) - Bp[i, j] * X[j]).det())
        deg = 6 if n == 2 else 5
        rhs = 0
        lin = [sum(Bp[i, j] * X[j] for j in range(n)) for i in range(n)]
        for ms in product(range(deg + 1), repeat=n):
            if sum(ms) <= deg:
                mon = sp.prod([X[i] ** ms[i] for i in range(n)])
                coef = sp.Poly(sp.expand(sp.prod([lin[i] ** ms[i] for i in range(n)])), *X).coeff_monomial(mon)
                rhs += coef * mon
        pr = sp.Poly(sp.expand(lhs * rhs), *X)
        low = [m for m in pr.monoms() if sum(m) <= deg and pr.coeff_monomial(m) != 0]
        report(f"H8 Problem 10.4.5 MacMahon Master Theorem n={n} trial {trial} through degree {deg}", low == [tuple([0] * n)])

print()
print("FAILURES:", FAIL if FAIL else "none")
