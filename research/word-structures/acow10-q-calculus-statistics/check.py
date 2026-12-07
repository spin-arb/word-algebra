"""Exhaustive checks for acow ch. 10, sections 10.1-10.4 and problems 10.1.1-10.4.2.

Run from the repository root:  python3 research/word-structures/acow10-q-calculus-statistics/check.py
Prints one line per hypothesis (see LOG.md section 0) and exits nonzero on any failure.
Standard library only; exact integer arithmetic.
"""
import os
import sys
from itertools import combinations, product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qpoly import (ONE, A, add, compositions, des, descents, maj, mul, neg, norm, qbinom, qdiv_exact,
                   qint, qmono, qmultinom, qpoch, scale, t_coeff, vectors_upto, _multiset_perms)

FAIL = []


def report(tag, ok, detail):
    print(f"{tag}: {'PASS' if ok else 'FAIL'} - {detail}")
    if not ok:
        FAIL.append(tag)


def RC():
    for r in range(1, 5):
        yield from (c for c in vectors_upto(8, r))
    yield from (c for c in vectors_upto(6, 5))


def tq_sub(P):
    """P(t, q) -> P(tq, q)."""
    return norm({(a, b + a): v for (a, b), v in P.items()})


def lift(qp, texp=0):
    return {(texp, e): v for e, v in qp.items()}


# ---------------- Q1-Q3: Gaussian polynomials ----------------

def box_count(k, n):
    """sum of q^{|a|} over k >= a_1 >= ... >= a_n >= 0 (direct enumeration)."""
    out = {}

    def rec(i, bound, tot):
        if i == n:
            out[tot] = out.get(tot, 0) + 1
            return
        for x in range(bound + 1):
            rec(i + 1, x, tot + x)
    rec(0, k, 0)
    return out


def strict_count(k, n):
    out = {}
    for a in combinations(range(k), n):
        e = sum(a)
        out[e] = out.get(e, 0) + 1
    return out


def check_Q():
    n_inst = 0
    ok = True
    for n in range(0, 11):
        for k in range(0, n + 1):
            b = qbinom(n, k)
            # definition (10.1.1): (q;q)_n / ((q;q)_k (q;q)_{n-k})
            ok &= qdiv_exact(qpoch(1, n), mul(qpoch(1, k), qpoch(1, n - k))) == b
            ok &= qbinom(n, 0) == ONE and qbinom(n, n) == ONE and qbinom(n, n - k) == b
            if n >= 1 and k >= 1:
                ok &= b == add(qbinom(n - 1, k - 1), mul(qmono(k), qbinom(n - 1, k)))  # (10.1.4)
            from math import comb
            ok &= sum(b.values()) == comb(n, k)  # (10.1.5)
            n_inst += 1
    report("Q1 (10.1.1)-(10.1.5)", ok, f"{n_inst} pairs 0<=k<=n<=10; (10.1.3) is the construction, (10.1.4) and the quotient definition checked")
    ok = True
    n_inst = 0
    for k in range(0, 11):
        for n in range(0, 11):
            b = qbinom(k + n, k)
            ok &= box_count(k, n) == b and box_count(n, k) == b
            ok &= mul(qmono(n * (n - 1) // 2), qbinom(k, n)) == strict_count(k, n)
            n_inst += 1
    report("Q2 Prop 10.1.1 (10.1.6) + Problem 10.1.1 strict form", ok, f"{n_inst} pairs 0<=k,n<=10")
    ok = True
    for n in range(0, 9):
        # 1/(t;q)_{1+n} = prod_{i=0}^{n} 1/(1 - t q^i), expanded directly to t^8
        series = {0: ONE}
        for i in range(n + 1):
            new = {}
            for s in range(9):
                acc = {}
                for j in range(s + 1):
                    if s - j in series:
                        acc = add(acc, mul(series[s - j], qmono(i * j)))
                new[s] = acc
            series = new
        for s in range(9):
            ok &= series[s] == qbinom(n + s, s) == box_count(n, s)
    report("Q3 (10.1.7)-(10.1.9)", ok, "n<=8, s<=8; series of 1/(t;q)_{1+n} expanded by direct product")


def inv_tq_series(n, smax):
    """t-coefficients 0..smax of 1/(t;q)_{1+n}, computed by direct product (independent of qbinom)."""
    series = {0: ONE}
    for i in range(n + 1):
        new = {}
        for s in range(smax + 1):
            acc = {}
            for j in range(s + 1):
                if s - j in series:
                    acc = add(acc, mul(series[s - j], qmono(i * j)))
            new[s] = acc
        series = new
    return series


# ---------------- V1: symmetry bijection (Theorem 10.2.1) ----------------

def swap_map(w, i):
    """The bold-face swap of Theorem 10.2.1 for letters i, i+1."""
    w = list(w)
    m = len(w)
    bold = [False] * m
    for k in range(m - 1):
        if w[k] == i + 1 and w[k + 1] == i:
            bold[k] = bold[k + 1] = True
    out = list(w)
    k = 0
    while k < m:
        if w[k] in (i, i + 1) and not bold[k]:
            e = k
            while e < m and w[e] in (i, i + 1) and not bold[e]:
                e += 1
            block = w[k:e]
            a = block.count(i)
            b = block.count(i + 1)
            assert block == [i] * a + [i + 1] * b, (w, block)
            out[k:e] = [i] * b + [i + 1] * a
            k = e
        else:
            k += 1
    return tuple(out)


def check_V1():
    ok = True
    nwords = 0
    for c in RC():
        r = len(c)
        for i in range(1, r):
            cc = list(c)
            cc[i - 1], cc[i] = cc[i], cc[i - 1]
            src = list(_multiset_perms([j + 1 for j, cj in enumerate(c) for _ in range(cj)]))
            img = [swap_map(w, i) for w in src]
            target = set(_multiset_perms([j + 1 for j, cj in enumerate(cc) for _ in range(cj)]))
            ok &= set(img) == target and len(set(img)) == len(src)
            ok &= all(descents(w) == descents(v) for w, v in zip(src, img))  # descent set, hence (des, maj)
            ok &= all(swap_map(v, i) == w for w, v in zip(src, img))  # involution
            nwords += len(src)
        if r >= 2:
            base = A(c)
            for perm in __import__("itertools").permutations(range(r)):
                ok &= A(tuple(c[p] for p in perm)) == base
    report("V1 Thm 10.2.1 symmetry + swap bijection (involutive, descent-set preserving)", ok, f"{nwords} word-instances over range RC")


# ---------------- V2: identity (10.2.1) ----------------

def check_V2():
    ok = True
    n = 0
    for c in RC():
        m = sum(c)
        P = A(c)
        smax = m + 3
        ser = inv_tq_series(m, smax)
        for s in range(smax + 1):
            lhs = {}
            for k in range(s + 1):
                lhs = add(lhs, mul(t_coeff(P, k), ser[s - k]))
            rhs = ONE
            for ci in c:
                rhs = mul(rhs, qbinom(ci + s, s))
            ok &= lhs == rhs
            n += 1
    report("V2 (10.2.1)", ok, f"{n} (c, s) instances, s <= ||c||+3, over range RC")


# ---------------- V3: the Verfahren bijection ----------------

def nonincreasing(length, top, bottom=0, strict=False):
    if length == 0:
        yield ()
        return
    for x in range(bottom, top + 1):
        for rest in nonincreasing(length - 1, x - 1 if strict else x, bottom, strict):
            yield (x,) + rest


def suffix_descents(w):
    m = len(w)
    z = [0] * m
    for k in range(m - 2, -1, -1):
        z[k] = z[k + 1] + (1 if w[k] > w[k + 1] else 0)
    return z


def verfahren(s, blocks):
    cols = [(x, i + 1) for i, blk in enumerate(blocks) for x in blk]
    cols.sort(key=lambda col: -col[0])  # stable: equal tops keep bottom order
    y = [col[0] for col in cols]
    w = tuple(col[1] for col in cols)
    z = suffix_descents(w)
    a = tuple(yi - zi for yi, zi in zip(y, z))
    return s - des(w), a, w


def verfahren_inv(sp, a, w, r):
    z = suffix_descents(w)
    y = [ai + zi for ai, zi in zip(a, z)]
    blocks = [tuple(y[k] for k in range(len(w)) if w[k] == i) for i in range(1, r + 1)]
    return sp + des(w), tuple(blocks)


def check_V3():
    ok = True
    total = 0
    for r in range(1, 4):
        for c in vectors_upto(6, r):
            m = sum(c)
            words = list(_multiset_perms([j + 1 for j, cj in enumerate(c) for _ in range(cj)]))
            for s in range(0, 5):
                dom = list(product(*[list(nonincreasing(ci, s)) for ci in c]))
                cod = set()
                for w in words:
                    sp = s - des(w)
                    if sp < 0:
                        continue
                    for a in nonincreasing(m, sp):
                        cod.add((sp, a, w))
                imgs = set()
                for blocks in dom:
                    sp, a, w = verfahren(s, blocks)
                    lhs_weight = sum(map(sum, blocks))
                    good = (sp, a, w) in cod and lhs_weight == sum(a) + maj(w)
                    good &= verfahren_inv(sp, a, w, r) == (s, tuple(blocks))
                    ok &= good
                    imgs.add((sp, a, w))
                ok &= imgs == cod
                for (sp, a, w) in cod:
                    ok &= verfahren(*verfahren_inv(sp, a, w, r)) == (sp, a, w)
                total += len(dom)
    # Example 10.2.2
    sp, a, w = verfahren(7, [(6, 5, 1, 1, 0, 0), (5, 4, 1, 1), (3, 1)])
    ex = (w == (1, 1, 2, 2, 3, 1, 1, 2, 2, 3, 1, 1) and a == (4, 3, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0)
          and des(w) == 2 and sp == 5 and sum(a) + maj(w) == 28
          and suffix_descents(w) == [2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 0, 0])
    report("V3 Verfahren bijection, (10.2.2), (10.2.4), Example 10.2.2", ok and ex,
           f"{total} domain elements (r<=3, ||c||<=6, s<=4) mapped onto the codomain and inverted; example {'reproduced' if ex else 'NOT reproduced'}")


# ---------------- I1: Proposition 10.3.1 ----------------

def check_I1():
    ok2 = ok3 = True
    n = 0
    neg_bracket_used = 0
    for c in RC():
        m = sum(c)
        P = A(c)
        for j in range(len(c)):
            c1 = list(c)
            c1[j] += 1
            if sum(c1) > 8:
                continue
            P1 = A(tuple(c1))
            cj = c[j]
            lhs = mul({(0, 0): 1, (0, cj + 1): -1}, P1)
            rhs = add(mul({(0, 0): 1, (1, 1 + m): -1}, P), neg(mul({(0, cj + 1): 1, (1, cj + 1): -1}, tq_sub(P))))
            ok2 &= lhs == rhs
            for s in range(0, m + 2):
                L = mul(qint(cj + 1), t_coeff(P1, s))
                prev = t_coeff(P, s - 1) if s >= 1 else {}
                br = 1 + m - s - cj
                if br < 0 and prev:
                    neg_bracket_used += 1
                R = add(mul(qint(cj + 1 + s), t_coeff(P, s)), mul(mul(qmono(s + cj), qint(br)), prev))
                ok3 &= L == R
            n += 1
    report("I1a (10.3.2)", ok2, f"{n} (c, j) instances, ||c + 1_j|| <= 8")
    report("I1b (10.3.3)", ok3, f"all s; the bracket [1+||c||-s-c_j] was negative with nonzero A_(c,s-1) in {neg_bracket_used} instances")


def green_labels(w):
    """Slot labels of p. 299: slot k lies between x_k and x_{k+1}, x_0 = 0, x_{m+1} = infinity."""
    m = len(w)
    x = [0] + list(w) + [float("inf")]
    green = [k for k in range(m + 1) if k == 0 or x[k] == 1 or x[k] > x[k + 1]]
    red = [k for k in range(m + 1) if k not in green]
    label = {}
    for idx, k in enumerate(reversed(green)):
        label[k] = idx
    for idx, k in enumerate(red):
        label[k] = len(green) + idx
    return label, len(green)


def check_slots():
    ok = True
    n = 0
    for c in RC():
        if not c or sum(c) > 7:
            continue
        m = sum(c)
        seen = set()
        for w in _multiset_perms([j + 1 for j, cj in enumerate(c) for _ in range(cj)]):
            label, ng = green_labels(w)
            s = des(w)
            ok &= ng == 1 + s + c[0]
            for k, i in label.items():
                v = w[:k] + (1,) + w[k:]
                n1 = sum(1 for x in w[k:] if x == 1)
                majstar = maj(v) + n1
                ok &= des(v) == (s if i <= c[0] + s else s + 1)
                ok &= majstar == maj(w) + i
                key = (v, k - sum(1 for x in w[:k] if x == 1))  # marked word: (word, index of marked 1 among its 1s)
                seen.add((v, sum(1 for x in w[:k] if x == 1)))
                n += 1
        # bijection onto 1-marked words of R(c + 1_1)
        c1 = (c[0] + 1,) + tuple(c[1:])
        marked = {(v, t) for v in _multiset_perms([j + 1 for j, cj in enumerate(c1) for _ in range(cj)]) for t in range(c1[0])}
        ok &= seen == marked
    w = (2, 2, 1, 3, 2, 1, 2, 3, 3)
    label, _ = green_labels(w)
    ex = [label[k] for k in range(10)] == [5, 6, 4, 3, 2, 1, 0, 7, 8, 9]
    rows = []
    for i in range(10):
        k = [k for k, l in label.items() if l == i][0]
        v = w[:k] + (1,) + w[k:]
        rows.append((des(v), maj(v) + sum(1 for x in w[k:] if x == 1)))
    ex &= rows == [(3, 11 + i) if i <= 5 else (4, 11 + i) for i in range(10)]
    report("I1c slot lemma (10.3.5)-(10.3.6) with maj*, bijection onto marked words, Example 10.3.2", ok and ex,
           f"{n} (word, slot) instances with ||c|| <= 7; example labels and table {'reproduced' if ex else 'NOT reproduced'}")


# ---------------- U: problems 10.2.2-10.4.2 ----------------

def U_stats(w, kinds, h):
    """(des_U, maj_U); kinds[i-1] in {'S<','S<=','L<','L<='}; x_{m+1} = h + 1/2."""
    x = list(w) + [h + 0.5]
    d = []
    for k in range(len(w)):
        if x[k] > x[k + 1] or (x[k] == x[k + 1] and kinds[x[k] - 1] in ("S<=", "L<=")):
            d.append(k + 1)
    return len(d), sum(d)


def AU(c, kinds, h):
    return A(c, stat=lambda w: U_stats(w, kinds, h))


def all_U(r):
    for h in range(0, r + 1):
        for small in product(("S<", "S<="), repeat=h):
            for large in product(("L<", "L<="), repeat=r - h):
                yield h, small + large


def RU():
    for r in range(1, 4):
        for c in vectors_upto(6, r):
            yield c
    for c in vectors_upto(5, 4):
        yield c


def check_U():
    ok1 = ok2 = True
    n = 0
    for c in RU():
        r = len(c)
        m = sum(c)
        for h, kinds in all_U(r):
            P = AU(c, kinds, h)
            smax = m + 2
            ser = inv_tq_series(m, smax)
            for s in range(smax + 1):
                lhs = {}
                for k in range(s + 1):
                    lhs = add(lhs, mul(t_coeff(P, k), ser[s - k]))
                rhs = ONE
                for ci, kind in zip(c, kinds):
                    if kind == "S<":
                        f = qbinom(ci + s, ci)
                    elif kind == "S<=":
                        f = mul(qmono(ci * (ci - 1) // 2), qbinom(s + 1, ci))
                    elif kind == "L<":
                        f = mul(qmono(ci), qbinom(ci + s - 1, ci)) if ci + s - 1 >= 0 else ({} if ci else ONE)
                    else:
                        f = mul(qmono(ci * (ci + 1) // 2), qbinom(s, ci))
                    rhs = mul(rhs, f)
                ok1 &= lhs == rhs
            # U2: t = 1
            at1 = {}
            for (a, b), v in P.items():
                at1[b] = at1.get(b, 0) + v
            E = sum(ci * (ci - 1) // 2 if k == "S<=" else ci * (ci + 1) // 2 if k == "L<=" else ci if k == "L<" else 0
                    for ci, k in zip(c, kinds))
            ok2 &= norm(at1) == mul(qmultinom(c), qmono(E))
            n += 1
    report("U1 Problem 10.2.2 (U-Verfahren identity)", ok1, f"{n} (c, U) instances over range RU, all s <= ||c||+2")
    report("U2 Problem 10.2.4 at t = 1 (coefficient form)", ok2, f"{n} (c, U) instances")

    # Problem 10.3.1. The first recurrence (small letter h) is tested as printed. The second (large
    # letter r) is tested as printed and in the corrected form derived in LOG.md section 2, which
    # changes the sign of the last term: +q^{-c_r}(1-t)A(tq,q) instead of -q^{-c_r}(1-t)A(tq,q).
    small_ok = small_all = corr_ok = corr_all = True
    stated_fail = 0
    stated_n = 0
    minimal = None
    n = 0
    for c in RU():
        r = len(c)
        if r < 2:
            continue
        m = sum(c)
        for h in range(1, r):
            kinds = ("S<",) * h + ("L<=",) * (r - h)
            P = AU(c, kinds, h)
            for j in range(r):
                c1 = list(c)
                c1[j] += 1
                P1 = AU(tuple(c1), kinds, h)
                cj = c[j]
                if j < h:
                    lhs = mul({(0, 0): 1, (0, cj + 1): -1}, P1)
                    rhs = add(mul({(0, 0): 1, (1, 1 + m): -1}, P), neg(mul({(0, cj + 1): 1, (1, cj + 1): -1}, tq_sub(P))))
                    good = lhs == rhs
                    small_all &= good
                    if j == h - 1:
                        small_ok &= good
                else:
                    lhs = mul({(0, 0): 1, (0, -cj - 1): -1}, P1)
                    first = neg(mul({(0, 0): 1, (1, 1 + m): -1}, P))
                    last = mul({(0, -cj): 1, (1, -cj): -1}, tq_sub(P))
                    stated = add(first, neg(last))
                    corrected = add(first, last)
                    if j == r - 1:
                        stated_n += 1
                        if lhs != stated:
                            stated_fail += 1
                            key = (sum(c), r, c, h)
                            minimal = key if minimal is None or key < minimal else minimal
                        corr_ok &= lhs == corrected
                    corr_all &= lhs == corrected
                n += 1
    report("U3a Problem 10.3.1 first recurrence (j = h), as printed", small_ok, "range RU, 1 <= h < r")
    report("U3a' refinement: the first recurrence for every small j <= h", small_all, f"{n} (c, h, j) instances")
    print(f"U3b Problem 10.3.1 second recurrence (j = r), as printed: REFUTED in {stated_fail} of {stated_n} instances "
          f"(finding, LOG.md section 2); minimal counterexample c = {minimal[2]}, h = {minimal[3]}, r = {minimal[1]}")
    if stated_fail == 0:
        FAIL.append("U3b expected refutation not reproduced")
    report("U3b' corrected second recurrence (sign of the last term reversed), j = r", corr_ok, f"{stated_n} instances")
    report("U3b'' refinement: corrected second recurrence for every large j > h", corr_all, f"{n} (c, h, j) instances")

    ok4 = True
    for r in range(0, 8):
        ser = inv_tq_series(r, r + 3)
        for h in range(0, r + 1):
            kinds = ("S<",) * h + ("L<=",) * (r - h)
            P = AU((1,) * r, kinds, h)
            for s in range(r + 4):
                lhs = {}
                for k in range(s + 1):
                    lhs = add(lhs, mul(t_coeff(P, k), ser[s - k]))
                rhs = ONE
                for _ in range(h):
                    rhs = mul(rhs, qint(s + 1))
                for _ in range(r - h):
                    rhs = mul(rhs, mul(qmono(1), qint(s)))
                ok4 &= lhs == rhs
            if h == r:
                ok4 &= P == A((1,) * r)
    report("U4 Problem 10.4.2 (q-Eulerian specialisation; h = r is (des, maj) on S_r)", ok4, "r <= 7, every h, s <= r+3")


# ---------------- U5: tableau swap (Problem 10.2.1) ----------------

def partitions(n, maxpart=None):
    maxpart = n if maxpart is None else maxpart
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def ssyt(shape, c):
    """Semistandard tableaux (rows weakly increasing left to right, columns strictly increasing downward)."""
    cells = [(i, j) for i, row in enumerate(shape) for j in range(row)]
    r = len(c)
    out = []
    T = {}
    count = [0] * (r + 1)

    def rec(k):
        if k == len(cells):
            if all(count[i + 1] == c[i] for i in range(r)):
                out.append(dict(T))
            return
        i, j = cells[k]
        lo = 1
        if j > 0:
            lo = max(lo, T[(i, j - 1)])
        if i > 0:
            lo = max(lo, T[(i - 1, j)] + 1)
        for v in range(lo, r + 1):
            if count[v] < c[v - 1]:
                T[(i, j)] = v
                count[v] += 1
                rec(k + 1)
                count[v] -= 1
                del T[(i, j)]
    rec(0)
    return out


def tableau_swap(T, shape, i):
    paired = set()
    for (a, b), v in T.items():
        if v == i and T.get((a + 1, b)) == i + 1:
            paired.add((a, b))
            paired.add((a + 1, b))
    U = dict(T)
    for a, row in enumerate(shape):
        free = [b for b in range(row) if T[(a, b)] in (i, i + 1) and (a, b) not in paired]
        if not free:
            continue
        assert free == list(range(free[0], free[-1] + 1))
        na = sum(1 for b in free if T[(a, b)] == i)
        nb = len(free) - na
        for k, b in enumerate(free):
            U[(a, b)] = i if k < nb else i + 1
    return U


def is_ssyt(T, shape):
    for (a, b), v in T.items():
        if b > 0 and T[(a, b - 1)] > v:
            return False
        if a > 0 and T[(a - 1, b)] >= v:
            return False
    return True


def check_U5():
    ok = True
    n = 0
    for size in range(0, 8):
        for shape in partitions(size):
            for r in range(1, 5):
                for c in compositions(size, r):
                    for i in range(1, r):
                        cc = list(c)
                        cc[i - 1], cc[i] = cc[i], cc[i - 1]
                        src = ssyt(shape, c)
                        tgt = ssyt(shape, tuple(cc))
                        img = [tableau_swap(T, shape, i) for T in src]
                        ok &= all(is_ssyt(U, shape) for U in img)
                        key = lambda T: tuple(sorted(T.items()))
                        ok &= sorted(map(key, img)) == sorted(map(key, tgt))
                        ok &= all(tableau_swap(U, shape, i) == T for T, U in zip(src, img))
                        n += len(src)
    report("U5 Problem 10.2.1 tableau swap bijection (involutive)", ok, f"{n} tableau instances, <= 7 boxes, r <= 4")


if __name__ == "__main__":
    check_Q()
    check_V1()
    check_V2()
    check_V3()
    check_I1()
    check_slots()
    check_U()
    check_U5()
    print("ALL PASS" if not FAIL else f"FAILURES: {FAIL}")
    sys.exit(1 if FAIL else 0)
