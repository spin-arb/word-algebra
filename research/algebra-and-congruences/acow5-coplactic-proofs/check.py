"""Frozen checks C1-C13 for acow ch. 5 proofs (rule in log.md, fixed before this script).

Imports the draws-on investigation's check.py read-only for insertion, crystal
operators and cocharge. C1 is an exhaustive check of the finite local lemma to
which the written proof of Theorem 5.5.1(ii) reduces; every other check is
computational evidence only.
Run: python3 check.py   (exits 1 on any failure)
"""
import importlib.util
import itertools
import os
import sys
import time
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import factorial

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "acow5-taquin-schur-cyclage", "check.py")
spec = importlib.util.spec_from_file_location("acow5base", BASE)
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

P, Q, reading, shape, ev, words, partitions = B.P, B.Q, B.reading, B.shape, B.ev, B.words, B.partitions
tableaux, all_tabs, std_tableaux = B.tableaux, B.all_tabs, B.std_tableaux
unpaired, e_op, f_op, sigma, gamma, rewrites = B.unpaired, B.e_op, B.f_op, B.sigma, B.gamma, B.rewrites
knuth_neighbours, is_yamanouchi = B.knuth_neighbours, B.is_yamanouchi
schur_poly, schur_expand, poly_mul = B.schur_poly, B.schur_expand, B.poly_mul

FAIL = []


def report(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip(), flush=True)
    if not ok:
        FAIL.append(name)


def rs(w, i):
    a, b = unpaired(w, i)
    return len(a), len(b)


# ------------------------------------------------------------------ C1

def C1():
    pairs = 0
    bad = []
    for T in itertools.product(range(1, 9), repeat=3):
        for _, T2 in rewrites(*T):
            for i in range(1, 8):
                pairs += 1
                if rs(T, i) != rs(T2, i):
                    bad.append(("rs", T, T2, i))
                for h in (e_op, f_op):
                    a, b = h(T, i), h(T2, i)
                    if (a is None) != (b is None):
                        bad.append((h.__name__, "nullity", T, T2, i))
                    elif a is not None and P(a) != P(b):
                        bad.append((h.__name__, T, T2, i))
    report("C1 local lemma: Knuth pairs of length 3 over {1..8}, all i", not bad,
           f"{pairs} (pair, i) instances; {len(bad)} exceptions {bad[:3]}")


# ------------------------------------------------------------------ C2

def C2():
    n_inst = 0
    bad = []
    for L in range(0, 9):
        for w in words(3, L):
            for k in range(0, L + 1):
                u, v = w[:k], w[k:]
                for i in (1, 2):
                    n_inst += 1
                    ru, su = rs(u, i)
                    rv, sv = rs(v, i)
                    mm = min(su, rv)
                    if rs(w, i) != (ru + rv - mm, su + sv - mm):
                        bad.append(("rs", u, v, i))
                    fw = f_op(w, i)
                    if rv > su:
                        exp = u + f_op(v, i)
                    else:
                        fu = f_op(u, i)
                        exp = None if fu is None else fu + v
                    if fw != exp:
                        bad.append(("f", u, v, i))
                    ew = e_op(w, i)
                    if su > rv:
                        exp = e_op(u, i) + v
                    else:
                        ev_ = e_op(v, i)
                        exp = None if ev_ is None else u + ev_
                    if ew != exp:
                        bad.append(("e", u, v, i))
    report("C2 tensor rule for f_i, e_i and (r,s) on concatenations", not bad,
           f"n<=3, |uv|<=8, {n_inst} splits; {len(bad)} exceptions {bad[:3]}")


# ------------------------------------------------------------------ C3

def is_tableau_word_of_shape(w, lam):
    rows = []
    pos = 0
    for L in reversed(lam):  # reading word lists top row first
        rows.append(w[pos:pos + L])
        pos += L
    rows = list(reversed(rows))
    for r in rows:
        if any(r[j] > r[j + 1] for j in range(len(r) - 1)):
            return False
    for k in range(1, len(rows)):
        for c in range(len(rows[k])):
            if not rows[k][c] > rows[k - 1][c]:
                return False
    return True


def C3():
    n_inst = 0
    bad = []
    for m in range(0, 9):
        for t in all_tabs(5, m):
            lam = shape(t)
            rw = reading(t)
            # map position in reading word -> (row, col)
            cell = []
            for r in range(len(t) - 1, -1, -1):
                for c in range(len(t[r])):
                    cell.append((r, c))
            for i in range(1, 5):
                for h, kind in ((f_op, "f"), (e_op, "e")):
                    x = h(rw, i)
                    if x is None:
                        continue
                    n_inst += 1
                    if not is_tableau_word_of_shape(x, lam):
                        bad.append((kind, t, i))
                        continue
                    p = next(j for j in range(len(rw)) if rw[j] != x[j])
                    r, c = cell[p]
                    row = t[r]
                    if kind == "f" and not (c == len(row) - 1 or row[c + 1] != i):
                        bad.append(("f-not-last", t, i))
                    if kind == "e" and not (c == 0 or row[c - 1] != i + 1):
                        bad.append(("e-not-first", t, i))
    report("C3 tableau lemma: e_i, f_i send tableau words to tableau words of the same shape", not bad,
           f"n<=5, |t|<=8, {n_inst} nonzero applications; {len(bad)} exceptions {bad[:3]}")


# ------------------------------------------------------------------ C4

def C4():
    n_inst = 0
    bad = []
    for m in range(0, 9):
        for w in words(3, m):
            nb = list(knuth_neighbours(w))
            for i in (1, 2):
                for h in (e_op, f_op, sigma):
                    x = h(w, i)
                    n_inst += 1
                    if x is not None and Q(x) != Q(w):
                        bad.append(("Q", w, i, h.__name__))
                    for w2 in nb:
                        y = h(w2, i)
                        if (x is None) != (y is None) or (x is not None and P(x) != P(y)):
                            bad.append(("P", w, w2, i, h.__name__))
    report("C4 Theorem 5.5.1 (i) and (ii) rechecked", not bad,
           f"n<=3, m<=8, {n_inst} applications; {len(bad)} exceptions {bad[:3]}")


# ------------------------------------------------------------------ C5

def kappa(t):
    v = t[0]
    u = reading(t[1:])
    return P(tuple(v) + tuple(u))


def xi_word(w, i):
    for _ in range(3):
        w = sigma(w, i)
        w = sigma(w, i + 1)
    return w


def xi_tab(t, i):
    return P(xi_word(reading(t), i))


def C5():
    n_t = 0
    bad = []
    for m in range(1, 9):
        for t in all_tabs(5, m):
            n_t += 1
            cur = t
            tot = Counter(reading(t))
            for k in range(0, 5):
                bottom = Counter(cur[0])
                if any(bottom[x] != tot[x] for x in range(1, k + 2)):
                    bad.append(("bottom", t, k))
                    break
                if k < 4:
                    cur = kappa(cur)
            if len(cur) > 1:
                bad.append(("not-row", t))
    report("C5a braid proof: kappa^k puts letters <= k+1 in the bottom row; kappa^(n-1) is a row", not bad,
           f"n=5, |t|<=8, {n_t} tableaux; {len(bad)} exceptions {bad[:3]}")
    bad = []
    n_inst = 0
    for m in range(1, 8):
        for w in words(4, m):
            for i in (1, 2):
                fixed = xi_word(w, i) == w
                g = w
                for j in range(0, m + 1):
                    n_inst += 1
                    pt = P(g)
                    if (xi_tab(pt, i) == pt) != fixed:
                        bad.append((w, i, j))
                    g = gamma(g)
    report("C5b Lemma 5.6.2 in word form, for xi = (sigma_i sigma_(i+1))^3", not bad,
           f"n=4, m<=7, {n_inst} (w, i, j); {len(bad)} exceptions {bad[:3]}")
    # literal braid relation on the same range (sanity)
    bad = [w for m in range(0, 8) for w in words(4, m) for i in (1, 2) if xi_word(w, i) != w]
    report("C5c (sigma_i sigma_(i+1))^3 = 1 on words", not bad, f"n=4, m<=7; {len(bad)} exceptions")


# ------------------------------------------------------------------ C6, C7

def labels_dominant(w):
    """Leftward circular labelling (p. 165); returns (labels, round index) per position."""
    m = len(w)
    lab = [None] * m
    rnd = [None] * m
    order = list(range(m - 1, -1, -1))
    where = {p: k for k, p in enumerate(order)}
    r = 0
    while any(l is None for l in lab):
        pos = next(p for p in order if lab[p] is None and w[p] == 1)
        lab[pos] = 0
        rnd[pos] = r
        cur = 0
        letter = 1
        while True:
            letter += 1
            idx = where[pos]
            found = None
            crossed = False
            for k in range(1, m + 1):
                j = idx + k
                if j >= m:
                    crossed = True
                p = order[j % m]
                if lab[p] is None and w[p] == letter:
                    found = p
                    break
            if found is None:
                break
            cur = cur if crossed else cur + 1
            lab[found] = cur
            rnd[found] = r
            pos = found
        r += 1
    return lab, rnd


def is_partition_ev(w, n):
    e = ev(w, n)
    return all(e[k] >= e[k + 1] for k in range(n - 1))


def C6():
    cnt = Counter()
    bad = []
    for m in range(0, 10):
        for w in words(4, m):
            if not is_partition_ev(w, 4):
                continue
            lw, _ = labels_dominant(w)
            if sum(lw) != B.coch_dominant(w):
                bad.append(("sum", w))
            wl = list(w)
            for p in range(m - 2):
                for _, T2 in rewrites(*w[p:p + 3]):
                    w2 = tuple(wl[:p] + list(T2) + wl[p + 3:])
                    l2, _ = labels_dominant(w2)
                    diff = [q for q in range(p, p + 3) if w[q] != w2[q]]
                    x, y = w[diff[0]], w[diff[1]]
                    if abs(x - y) >= 2:
                        cnt["far"] += 1
                        perm = list(range(m))
                        perm[diff[0]], perm[diff[1]] = diff[1], diff[0]
                        if any(l2[perm[q]] != lw[q] for q in range(m)):
                            bad.append(("far", w, w2))
                    else:
                        cnt["adjacent"] += 1
                        outside_ok = all(lw[q] == l2[q] for q in range(m) if not p <= q < p + 3)
                        if not outside_ok or sorted(lw[p:p + 3]) != sorted(l2[p:p + 3]):
                            bad.append(("adj", w, w2))
    report("C6 cocharge labels under Knuth moves (partition evaluations)", not bad,
           f"n<=4, m<=9, {cnt['far']} far swaps, {cnt['adjacent']} adjacent-value moves; {len(bad)} exceptions {bad[:3]}")


def multiset_perms(mu):
    base = [k + 1 for k, c in enumerate(mu) for _ in range(c)]
    return set(itertools.permutations(base))


def conj(mu):
    mu = [x for x in mu if x]
    return tuple(sum(1 for x in mu if x > j) for j in range(mu[0])) if mu else ()


def C7():
    bad = []
    n_mu = 0
    for m in range(1, 10):
        for mu in partitions(m):
            if len(mu) > 4:
                continue
            n_mu += 1
            nmu = sum(k * x for k, x in enumerate(mu))
            best = -1
            for w in multiset_perms(mu):
                lab, rnd = labels_dominant(w)
                c = sum(lab)
                best = max(best, c)
                lens = Counter(rnd)
                if tuple(lens[r] for r in range(len(lens))) != conj(mu):
                    bad.append(("rounds", w))
                    break
            if best != nmu:
                bad.append(("max", mu, best, nmu))
            n_ = len(mu)
            tabs = [t for lam in partitions(m) if len(lam) <= n_ for t in tableaux(lam, n_)
                    if ev(reading(t), n_) == mu]
            arg = [t for t in tabs if sum(labels_dominant(reading(t))[0]) == nmu]
            y = tuple(tuple([k + 1] * x) for k, x in enumerate(mu))
            if arg != [y]:
                bad.append(("argmax", mu, arg))
    report("C7 max cocharge = n(mu), attained among tableaux only by y_mu; round lengths = mu'", not bad,
           f"{n_mu} partitions, n<=4, m<=9; {len(bad)} exceptions {bad[:3]}")


# ------------------------------------------------------------------ C8

def Cyc(t):
    return P(gamma(reading(t)))


def C8():
    bad = []
    n_t = 0
    for m in range(2, 9):
        for t in all_tabs(4, m):
            if len(t) <= 1:
                continue
            e = ev(reading(t), 4)
            if not e[0] > e[1]:
                continue
            n_t += 1
            rw = reading(t)
            a = f_op(gamma(rw), 1)
            b = f_op(rw, 1)
            if a is None or b is None or a != gamma(b):
                bad.append(("comm", t))
                continue
            ft = P(b)
            if shape(ft) != shape(t) or Cyc(ft) != P(f_op(reading(Cyc(t)), 1)):
                bad.append(("C", t))
    witness = None
    for L in range(1, 8):
        for w in words(2, L):
            if f_op(gamma(w), 1) != (None if f_op(w, 1) is None else gamma(f_op(w, 1))):
                witness = w
                break
        if witness:
            break
    report("C8 Theorem 5.6.7(ii): f_1 commutes with gamma and with cyclage on non-row tableaux, mu_1 > mu_2", not bad,
           f"n<=4, m<=8, {n_t} tableaux; {len(bad)} exceptions; smallest word with f_1 gamma != gamma f_1: {''.join(map(str, witness))}")


# ------------------------------------------------------------------ C9, C10

def descents(w):
    return frozenset(k + 1 for k in range(len(w) - 1) if w[k] > w[k + 1])


def recoils(t):
    row = {}
    for r, rw in enumerate(t):
        for x in rw:
            row[x] = r
    m = len(row)
    return frozenset(i for i in range(1, m) if row[i + 1] > row[i])


def compositions(m):
    if m == 0:
        yield ()
        return
    for k in range(1, m + 1):
        for rest in compositions(m - k):
            yield (k,) + rest


def des_of_comp(I):
    s = 0
    out = []
    for x in I[:-1]:
        s += x
        out.append(s)
    return frozenset(out)


def C9():
    bad = []
    n_I = 0
    for m in range(1, 8):
        W = list(words(3, m))
        for I in compositions(m):
            n_I += 1
            D = des_of_comp(I)
            lhs = {w for w in W if descents(w) == D}
            rhs = {w for w in W if recoils(Q(w)) == D}
            if lhs != rhs:
                bad.append(I)
    report("C9 Problem 5.5.1(2a): R_I is the sum of S_t over Rec(t) = Des(I)", not bad,
           f"n=3, m<=7, {n_I} compositions; {len(bad)} exceptions {bad[:3]}")


def C10():
    bad = []
    n_pairs = 0
    for m in range(1, 7):
        N = m
        comps = list(compositions(m))
        polys = {I: Counter() for I in comps}
        Dmap = {des_of_comp(I): I for I in comps}
        for w in words(N, m):
            polys[Dmap[descents(w)]][ev(w, N)] += 1
        for I in comps:
            coeff = schur_expand(polys[I], N)
            for lam in partitions(m):
                n_pairs += 1
                yam = [y for y in multiset_perms(lam) if is_yamanouchi(y, len(lam))
                       and descents(y) == des_of_comp(I)]
                if coeff.get(lam, 0) != len(yam):
                    bad.append((I, lam, coeff.get(lam, 0), len(yam)))
    report("C10 Problem 5.5.1(2c): <r_I, s_lambda> = #Yamanouchi words of ev lambda with descent composition I", not bad,
           f"m<=6, {n_pairs} (I, lambda); {len(bad)} exceptions {bad[:3]}")


# ------------------------------------------------------------------ C11

D11, M11, N11 = 12, 5, 3


def qmul(a, b):
    out = [0] * (D11 + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j > D11:
                    break
                out[i + j] += x * y
    return out


def ser_mul(A, Bs):
    out = {}
    for u, pu in A.items():
        for v, pv in Bs.items():
            if len(u) + len(v) > M11:
                continue
            pr = qmul(pu, pv)
            w = u + v
            if w in out:
                out[w] = [x + y for x, y in zip(out[w], pr)]
            else:
                out[w] = pr
    return out


def factor(k, i):
    F = {}
    for j in range(0, M11 + 1):
        if k * j > D11:
            break
        p = [0] * (D11 + 1)
        p[k * j] = 1
        F[(i,) * j] = p
    return F


def qinv_poch(m):
    # 1/(q)_m truncated
    s = [0] * (D11 + 1)
    s[0] = 1
    for j in range(1, m + 1):
        geo = [1 if (d % j == 0) else 0 for d in range(D11 + 1)]
        s = qmul(s, geo)
    return s


def C11():
    rhs_maj, rhs_comaj = {}, {}
    for m in range(0, M11 + 1):
        inv = qinv_poch(m)
        for w in words(N11, m):
            d = descents(w)
            for target, stat in ((rhs_maj, sum(d)), (rhs_comaj, sum(m - p for p in d))):
                p = [0] * (D11 + 1)
                if stat <= D11:
                    p[stat] = 1
                target[w] = qmul(p, inv)
    results = {}
    for kdir in ("k increasing", "k decreasing"):
        for idir in ("i increasing", "i decreasing"):
            ks = list(range(0, D11 + 1))
            if kdir == "k decreasing":
                ks.reverse()
            is_ = list(range(1, N11 + 1))
            if idir == "i decreasing":
                is_.reverse()
            S = {(): [1] + [0] * D11}
            for k in ks:
                for i in is_:
                    S = ser_mul(S, factor(k, i))
            zero = [0] * (D11 + 1)
            allw = [w for m in range(0, M11 + 1) for w in words(N11, m)]
            results[(kdir, idir)] = (
                all(S.get(w, zero) == rhs_maj[w] for w in allw),
                all(S.get(w, zero) == rhs_comaj[w] for w in allw))
    printed = results[("k increasing", "i increasing")]
    detail = "; ".join(f"{k}, {i}: maj {'=' if a else '!='}, comaj {'=' if b else '!='}" for (k, i), (a, b) in results.items())
    # frozen expectation: report whether the printed order (k increasing) matches maj
    print(f"INFO C11 Problem 5.5.1(3): printed order (k increasing left to right) matches the maj series: {printed[0]}"
          f" | n=3, m<=5, q-degree<=12 | {detail}", flush=True)
    w = (2, 1, 3)
    print(f"  witness w=213: maj={sum(descents(w))}, comaj={sum(3 - p for p in descents(w))}")
    return results


# ------------------------------------------------------------------ C12

def hcomplete(k, n):
    out = Counter()
    for c in itertools.combinations_with_replacement(range(n), k):
        e = [0] * n
        for x in c:
            e[x] += 1
        out[tuple(e)] += 1
    return out


def eelem(k, n):
    out = Counter()
    for c in itertools.combinations(range(n), k):
        e = [0] * n
        for x in c:
            e[x] = 1
        out[tuple(e)] += 1
    return out


def psum(k, n):
    out = Counter()
    for x in range(n):
        e = [0] * n
        e[x] = k
        out[tuple(e)] += 1
    return out


def padd(a, b, c=1):
    out = Counter(a)
    for k, v in b.items():
        out[k] += c * v
    return Counter({k: v for k, v in out.items() if v})


@lru_cache(maxsize=None)
def lr_tableau(lam, mu, nu):
    """c^nu_{lam,mu} as the number of factorisations y_nu = P(t' t''), shapes lam, mu (Thm 5.4.5)."""
    if sum(lam) + sum(mu) != sum(nu):
        return 0
    n = len(nu)
    target = tuple(tuple([k + 1] * x) for k, x in enumerate(nu))
    evnu = tuple(nu)
    c = 0
    for t1 in tableaux(lam, n):
        e1 = ev(reading(t1), n)
        if any(e1[k] > evnu[k] for k in range(n)):
            continue
        for t2 in tableaux(mu, n):
            e2 = ev(reading(t2), n)
            if any(e1[k] + e2[k] != evnu[k] for k in range(n)):
                continue
            if P(reading(t1) + reading(t2)) == target:
                c += 1
    return c


def schur_basis_mul(X, Y):
    out = Counter()
    for a, ca in X.items():
        for b, cb in Y.items():
            m = sum(a) + sum(b)
            for nu in partitions(m):
                c = lr_tableau(a, b, nu)
                if c:
                    out[nu] += ca * cb * c
    return Counter({k: v for k, v in out.items() if v})


def hook(m, k):
    return (m - k,) + (1,) * k


def p_in_schur(k):
    return Counter({hook(k, j): (-1) ** j for j in range(k)})


def vandermonde(n):
    out = Counter()
    for perm in itertools.permutations(range(n)):
        sgn = 1
        for a in range(n):
            for b in range(a + 1, n):
                if perm[a] > perm[b]:
                    sgn = -sgn
        e = [0] * n
        for pos, val in enumerate(perm):
            e[pos] = n - 1 - val
        out[tuple(e)] += sgn
    return out


def C12():
    # (1) and (2)
    bad = []
    for n in range(1, 7):
        for k in range(1, 9):
            lhs = psum(k, n)
            rhs = Counter()
            for j in range(0, k):
                rhs = padd(rhs, poly_mul(hcomplete(k - j, n), eelem(j, n)), (k - j) * (-1) ** j)
            if lhs != rhs:
                bad.append(("1", n, k))
            rhs2 = Counter()
            for j in range(0, k):
                lam = hook(k, j)
                if len(lam) <= n:
                    rhs2 = padd(rhs2, schur_poly(lam, n), (-1) ** j)
            if lhs != rhs2:
                bad.append(("2", n, k))
    report("C12a Problem 5.4.3(1)-(2): sum p_k t^(k-1) = H'(t)E(-t) and p_m = sum (-1)^k s_(m-k,1^k)", not bad,
           f"n<=6 variables, degree<=8; {len(bad)} exceptions {bad[:3]}")
    # (3)
    bad = []
    orth_bad = []
    for n in range(1, 7):
        parts = list(partitions(n))
        chi_lr, chi_fr = {}, {}
        V = vandermonde(n)
        for rho in parts:
            X = Counter({(): 1})
            for k in rho:
                X = schur_basis_mul(X, p_in_schur(k))
            pr = Counter({(0,) * n: 1})
            for k in rho:
                pr = poly_mul(pr, psum(k, n))
            F = poly_mul(V, pr)
            for lam in parts:
                chi_lr[(lam, rho)] = X.get(lam, 0)
                lam_full = list(lam) + [0] * (n - len(lam))
                key = tuple(lam_full[j] + n - 1 - j for j in range(n))
                chi_fr[(lam, rho)] = F.get(key, 0)
        if chi_lr != chi_fr:
            bad.append(n)
        for r1 in parts:
            for r2 in parts:
                s = sum(chi_lr[(lam, r1)] * chi_lr[(lam, r2)] for lam in parts)
                z = 1
                for k, c in Counter(r1).items():
                    z *= k ** c * factorial(c)
                if s != (z if r1 == r2 else 0):
                    orth_bad.append((n, r1, r2))
        if n == 6:
            C12.table6 = (parts, chi_lr)
    report("C12b Problem 5.4.3(3): character tables of S_n, n<=6, hooks + tableau LR = Frobenius", not bad,
           f"{len(bad)} mismatching n {bad}")
    report("C12c column orthogonality of the computed tables", not orth_bad, f"n<=6; {len(orth_bad)} exceptions")


# ------------------------------------------------------------------ C13

def C13():
    bad = []
    n_inst = 0
    for m in range(0, 7):
        for u in words(3, m):
            for v in words(3, m):
                n_inst += 1
                bi = list(zip(u, v))
                top = sorted(bi)
                bot = sorted(bi, key=lambda p: (p[1], p[0]))
                v1 = tuple(p[1] for p in top)
                u2 = tuple(p[0] for p in bot)
                if shape(P(v1)) != shape(P(u2)):
                    bad.append((u, v))
    report("C13 Lemma 5.3.4: P(v') and P(u'') have the same shape", not bad,
           f"{{1..3}}^m x {{1..3}}^m, m<=6, {n_inst} biwords; {len(bad)} exceptions {bad[:3]}")


if __name__ == "__main__":
    only = sys.argv[1:]
    for f in (C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12, C13):
        if only and f.__name__ not in only:
            continue
        t0 = time.time()
        f()
        print(f"  ({f.__name__} {time.time() - t0:.1f}s)", flush=True)
    if not only and hasattr(C12, "table6"):
        parts, chi = C12.table6
        print("  S_6 character table (rows lambda, columns rho in the order listed):")
        print("  rho: " + " ".join("".join(map(str, r)) for r in parts))
        for lam in parts:
            print("  " + "".join(map(str, lam)).ljust(7) + " ".join(f"{chi[(lam, r)]:>3}" for r in parts))
    print("FAILED: " + ", ".join(FAIL) if FAIL else "ALL PASS")
    sys.exit(1 if FAIL else 0)
