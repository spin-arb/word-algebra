"""H1-H6 of LOG.md: acow ch. 10 sections 10.1-10.4. Prints one line per check; output in results.txt."""
import sys, os, time
from itertools import product
from math import comb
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


# ---------------- H1: section 10.1 ----------------
bad = []
for n in range(15):
    if gauss(n, 0) != ONE or gauss(n, n) != ONE:
        bad.append(("10.1.2a", n))
    for k in range(n + 1):
        if gauss(n, k) != gauss(n, n - k):
            bad.append(("10.1.2b", n, k))
        if 1 <= k <= n - 1 or (n >= 1 and 1 <= k <= n):
            if n >= 1 and k >= 1:
                r3 = padd(gauss(n - 1, k), shift(gauss(n - 1, k - 1), n - k))
                r4 = padd(gauss(n - 1, k - 1), shift(gauss(n - 1, k), k))
                if gauss(n, k) != r3:
                    bad.append(("10.1.3", n, k))
                if gauss(n, k) != r4:
                    bad.append(("10.1.4", n, k))
        if at1(gauss(n, k)) != comb(n, k):
            bad.append(("10.1.5", n, k))
report("H1 (10.1.2)-(10.1.5), 0<=k<=n<=14", not bad, str(bad[:5]))


def noninc(length, top, bottom=0):
    """nonincreasing sequences top >= a1 >= ... >= a_length >= bottom"""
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
    return r


bad = []
D = {}
for k in range(10):
    for n in range(10):
        D[k, n] = gen(noninc(n, k))
        other = gen(noninc(k, n))
        if D[k, n] != gauss(k + n, k) or other != gauss(k + n, k):
            bad.append((k, n))
for k in range(1, 10):
    for n in range(1, 10):
        if D[k, n] != padd(D[k, n - 1], shift(D[k - 1, n], n)):
            bad.append(("rec", k, n))
report("H1 Prop 10.1.1 (10.1.6) both sums, and proof recurrence D(k,n)=D(k,n-1)+q^n D(k-1,n), k,n<=9", not bad, str(bad[:5]))

bad = []
for n in range(7):
    for s in range(9):
        lhs = tq_coeff(1 + n, s)  # sum_m q^m p(s,m)
        # p(s,m) counted as tuples (i_0..i_n), sum s, weight sum j*i_j
        p1 = {}
        for i in product(range(s + 1), repeat=n + 1):
            if sum(i) == s:
                m = sum(j * x for j, x in enumerate(i))
                p1[m] = p1.get(m, 0) + 1
        p2 = gen(noninc(s, n))
        p3 = gen(noninc(n, s))
        if not (P(lhs) == P(p1) == P(p2) == P(p3) == gauss(n + s, n)):
            bad.append((n, s))
report("H1 (10.1.7)-(10.1.9), n<=6, t-degree<=8", not bad, str(bad[:5]))

# ---------------- H2: Theorem 10.2.1 ----------------


def boldface(w, i):
    """The transformation in the proof of Theorem 10.2.1 for the transposition (i, i+1)."""
    w = list(w)
    m = len(w)
    bold = [False] * m
    for p in range(m - 1):
        if w[p] == i + 1 and w[p + 1] == i:
            bold[p] = bold[p + 1] = True
    out = list(w)
    p = 0
    while p < m:
        if not bold[p] and w[p] in (i, i + 1):
            q = p
            while q < m and not bold[q] and w[q] in (i, i + 1):
                q += 1
            block = w[p:q]
            a = block.count(i)
            b = block.count(i + 1)
            assert block == [i] * a + [i + 1] * b, (w, i, block)
            out[p:q] = [i] * b + [i + 1] * a
            p = q
        else:
            p += 1
    return tuple(out)


bad = []
nwords = 0
for r in range(2, 5):
    for c in comps(r, 8):
        for i in range(1, r):
            c2 = list(c)
            c2[i - 1], c2[i] = c2[i], c2[i - 1]
            c2 = tuple(c2)
            target = set(rearrangements(c2))
            imgs = set()
            for w in rearrangements(c):
                nwords += 1
                v = boldface(w, i)
                if v not in target or desset(v) != desset(w) or boldface(v, i) != w:
                    bad.append((c, i, w, v))
                imgs.add(v)
            if imgs != target:
                bad.append(("not onto", c, i))
report(f"H2 Thm 10.2.1 bold-face map: image class, involution, descent SET preserved; r<=4, |c|<=8 ({nwords} word-transposition pairs)", not bad, str(bad[:3]))

from itertools import permutations as perms
bad = []
for r in range(2, 5):
    for c in comps(r, 9):
        A = A_desmaj(c)
        for s in set(perms(c)):
            if not tpoly_eq(A, A_desmaj(tuple(s))):
                bad.append((c, s))
report("H2 A_c = A_{sigma c} for every permutation sigma of the parts, r<=4, |c|<=9", not bad, str(bad[:3]))

# ---------------- H3: the MacMahon Verfahren ----------------


def verfahren(s, avecs, tiebreak="bottom-up"):
    cols = []
    for j, a in enumerate(avecs, 1):
        cols += [(x, j) for x in a]
    if tiebreak == "bottom-up":
        cols.sort(key=lambda c: (-c[0], c[1]))  # stable; equal tops -> bottoms nondecreasing
    else:
        cols.sort(key=lambda c: (-c[0], -c[1]))
    y = [c[0] for c in cols]
    w = tuple(c[1] for c in cols)
    m = len(w)
    z = [sum(1 for j in range(i, m - 1) if w[j] > w[j + 1]) for i in range(m)]
    a = tuple(y[i] - z[i] for i in range(m))
    return s - des(w), a, w


def verfahren_inv(sp, a, w, r):
    m = len(w)
    z = [sum(1 for j in range(i, m - 1) if w[j] > w[j + 1]) for i in range(m)]
    y = [a[i] + z[i] for i in range(m)]
    s = sp + des(w)
    avecs = [tuple(y[i] for i in range(m) if w[i] == j) for j in range(1, r + 1)]
    return s, tuple(avecs)


# Example 10.2.2
s, av = 7, [(6, 5, 1, 1, 0, 0), (5, 4, 1, 1), (3, 1)]
sp, a, w = verfahren(s, av)
m = len(w)
z = [sum(1 for j in range(i, m - 1) if w[j] > w[j + 1]) for i in range(m)]
cols = sorted([(x, j) for j, aa in enumerate(av, 1) for x in aa], key=lambda c: (-c[0], c[1]))
ok = ([c[0] for c in cols] == [6, 5, 5, 4, 3, 1, 1, 1, 1, 1, 0, 0] and w == (1, 1, 2, 2, 3, 1, 1, 2, 2, 3, 1, 1)
      and z == [2] * 5 + [1] * 5 + [0, 0] and a == (4, 3, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0)
      and des(w) == 2 and sp == 5 and sum(map(sum, av)) == 28 == sum(a) + maj(w) and maj(w) == 15)
report("H3 Example 10.2.2 (v, w, z, a, des w = 2, s' = 5, 28 = 13 + 15)", ok)

# determinacy: does "equal-bottom columns keep order, top row nonincreasing" fix the matrix?
amb = 0
alt_fail = 0
total = 0
bad = []
for r in range(1, 4):
    for c in comps(r, 6):
        m = sum(c)
        for s in range(6):
            dom = []
            for avecs in product(*[list(noninc(cj, s)) for cj in c]):
                dom.append(avecs)
            img = set()
            for avecs in dom:
                total += 1
                tops = [x for aa in avecs for x in aa]
                # ambiguity: some top value shared by two different bottom letters
                owners = {}
                for j, aa in enumerate(avecs, 1):
                    for x in aa:
                        owners.setdefault(x, set()).add(j)
                if any(len(v) > 1 for v in owners.values()):
                    amb += 1
                sp, a, w = verfahren(s, avecs)
                if not (sp >= 0 and all(a[i] >= a[i + 1] for i in range(len(a) - 1)) and (not a or (a[-1] >= 0 and a[0] <= sp))):
                    bad.append(("range", c, s, avecs))
                if sum(map(sum, avecs)) != sum(a) + maj(w):
                    bad.append(("weight", c, s, avecs))
                if verfahren_inv(sp, a, w, r) != (s, tuple(avecs)):
                    bad.append(("inverse", c, s, avecs))
                img.add((sp, a, w))
                spa, aa_, wa = verfahren(s, avecs, "other")
                if not (all(aa_[i] >= aa_[i + 1] for i in range(len(aa_) - 1)) and (not aa_ or aa_[-1] >= 0)):
                    alt_fail += 1
            cod = set()
            for w in rearrangements(c):
                sp = s - des(w)
                if sp < 0:
                    continue
                for a in noninc(m, sp):
                    cod.add((sp, a, w))
            if img != cod:
                bad.append(("onto", c, s, len(img), len(cod)))
report(f"H3 Verfahren bijection (10.2.2) onto {{(s',a,w): s'+des w=s, s'>=a_1}}, r<=3, |c|<=6, s<=5 ({total} inputs)", not bad, str(bad[:3]))
report(f"H3 determinacy: stated rule leaves the order of equal tops with different bottoms open in {amb} of {total} inputs; "
       f"bottom-decreasing tie-break gives a non-nonincreasing or negative a in {alt_fail} inputs; bottom-nondecreasing tie-break is forced by (10.2.4)", True)

bad = []
for r in range(1, 5):
    for c in comps(r, 9):
        A = A_desmaj(c)
        n = sum(c)
        for s in range(9):
            lhs = {}
            for d, p in A.items():
                if d <= s:
                    lhs = padd(lhs, pmul(p, tq_coeff(1 + n, s - d)))
            rhs = pmul(*[gauss(cj + s, s) for cj in c])
            if lhs != rhs:
                bad.append((c, s))
report("H3 identity (10.2.1), r<=4, |c|<=9, t-degree<=8", not bad, str(bad[:3]))

# ---------------- H4: (10.2.8)-(10.2.9) ----------------
bad = []
for r in range(1, 4):
    # RHS: sum_s t^s prod_i 1/(u_i;q)_{s+1}; coefficient of u^c is prod_i (coefficient of u_i^{c_i} in 1/(u_i;q)_{s+1}), from series product
    for c in comps(r, 7):
        n = sum(c)
        A = A_desmaj(c)
        for s in range(7):
            lhs = {}
            for d, p in A.items():
                if d <= s:
                    lhs = padd(lhs, pmul(p, tq_coeff(1 + n, s - d)))
            rhs = pmul(*[tq_coeff(s + 1, cj) for cj in c])  # 1/(u;q)_{s+1} has the same expansion as 1/(t;q)_{s+1}
            if lhs != rhs:
                bad.append((c, s))
report("H4 (10.2.9): coefficient of t^s u^c, r<=3, |c|<=7, s<=6", not bad, str(bad[:3]))

# ---------------- H5: Prop 10.3.1, slots, Example 10.3.2 ----------------


def Atq(A):
    """A(tq, q): t^s coefficient multiplied by q^s."""
    return {s: shift(p, s) for s, p in A.items()}


def tmul(a, b):
    r = {}
    for s1, p1 in a.items():
        for s2, p2 in b.items():
            r[s1 + s2] = padd(r.get(s1 + s2, {}), pmul(p1, p2))
    return tpoly_clean(r)


def tadd(*xs):
    r = {}
    for a in xs:
        for s, p in a.items():
            r[s] = padd(r.get(s, {}), p)
    return tpoly_clean(r)


def tscale(a, p):
    return tpoly_clean({s: pmul(v, p) for s, v in a.items()})


bad2 = []
bad3 = []
for r in range(1, 5):
    for c in comps(r, 7):
        n = sum(c)
        A = A_desmaj(c)
        for j in range(1, r + 1):
            c1 = list(c)
            c1[j - 1] += 1
            B = A_desmaj(tuple(c1))
            cj = c[j - 1]
            lhs = tscale(B, padd(ONE, mono(cj + 1, -1)))
            rhs = tadd(tmul({0: ONE, 1: mono(1 + n, -1)}, A), tscale(tmul({0: ONE, 1: mono(0, -1)}, Atq(A)), mono(cj + 1, -1)))
            if not tpoly_eq(lhs, rhs):
                bad2.append((c, j))
            for s in range(0, n + 2):
                l3 = pmul(qint(cj + 1), B.get(s, {}))
                r3 = padd(pmul(qint(cj + 1 + s), A.get(s, {})), shift(pmul(qint(1 + n - s - cj) if 1 + n - s - cj >= 0 else ZERO, A.get(s - 1, {})), s + cj))
                if l3 != r3:
                    bad3.append((c, j, s))
report("H5 (10.3.2), r<=4, |c|<=7, every j", not bad2, str(bad2[:3]))
report("H5 (10.3.3) (and (10.3.4) = case j=1), r<=4, |c|<=7, every j, s", not bad3, str(bad3[:3]))

INF = 10 ** 9


def slots(w):
    """green/red labels of the m+1 slots of w (slot i between x_i and x_{i+1}, x_0=0, x_{m+1}=inf)."""
    m = len(w)
    x = [0] + list(w) + [INF]
    s = des(w)
    c1 = w.count(1)
    green = [i for i in range(m + 1) if i == 0 or x[i] > x[i + 1] or x[i] == 1]
    red = [i for i in range(m + 1) if i not in green]
    lab = {}
    for k, i in enumerate(reversed(green)):
        lab[i] = k
    for k, i in enumerate(red):
        lab[i] = c1 + s + 1 + k
    return green, red, lab


def insert_marked(w, i):
    """insert a marked 1 into slot i; return (word, index of marked letter)."""
    return tuple(w[:i]) + (1,) + tuple(w[i:]), i


def majstar(word, pos):
    return maj(word) + sum(1 for k in range(pos + 1, len(word)) if word[k] == 1)


bad = []
cnt = 0
for r in range(1, 4):
    for c in comps(r, 7):
        if c[0] < 0:
            continue
        m = sum(c)
        c1p = (c[0] + 1,) + c[1:]
        imgs = set()
        for w in rearrangements(c):
            s = des(w)
            green, red, lab = slots(w)
            if len(green) != 1 + s + c[0] or len(red) != m - s - c[0]:
                bad.append(("count", w))
            for i in range(m + 1):
                cnt += 1
                word, pos = insert_marked(w, i)
                L = lab[i]
                exp_des = s if L <= c[0] + s else s + 1
                if des(word) != exp_des or majstar(word, pos) != maj(w) + L:
                    bad.append(("stat", w, i, L, des(word), majstar(word, pos)))
                imgs.add((word, pos))
        target = {(v, p) for v in rearrangements(c1p) for p in range(len(v)) if v[p] == 1}
        if imgs != target:
            bad.append(("bij", c))
report(f"H5 word marking: 1+s+c_1 green, m-s-c_1 red slots, (10.3.5), (10.3.6), bijection onto 1-marked words of R(c+1_1); r<=3, |c|<=7 ({cnt} insertions)", not bad, str(bad[:3]))

w = (2, 2, 1, 3, 2, 1, 2, 3, 3)
green, red, lab = slots(w)
labels = [lab[i] for i in range(len(w) + 1)]
table_words = ["2213211233", "2213211233", "2213121233", "2211321233", "2211321233", "1221321233",
               "2121321233", "2213212133", "2213212313", "2213212331"]
rows_ok = True
for L in range(10):
    i = [k for k in lab if lab[k] == L][0]
    word, pos = insert_marked(w, i)
    exp_des = 3 if L <= 5 else 4
    if "".join(map(str, word)) != table_words[L] or des(word) != exp_des or majstar(word, pos) != 11 + L:
        rows_ok = False
report(f"H5 Example 10.3.2: labels {labels} (printed 5 6 4 3 2 1 0 7 8 9); table words, des and maj* 11..20 reproduce",
       labels == [5, 6, 4, 3, 2, 1, 0, 7, 8, 9] and rows_ok)
report(f"H5 Example 10.3.2 slot counts: computed {len(green)} green, {len(red)} red (= 1+s+c_1, m-s-c_1); the prose on p. 299 says eight green and two red",
       (len(green), len(red)) == (6, 4))

# ---------------- H6: section 10.4 ----------------
bad = []
NT, NU = 6, 6
for r in range(1, 4):
    Acoef = {}
    for c in comps(r, NU):
        n = sum(c)
        A = A_desmaj(c)
        for s in range(NT + 1):
            v = {}
            for d, p in A.items():
                if d <= s:
                    v = padd(v, pmul(p, tq_coeff(1 + n, s - d)))
            Acoef[s, c] = v
    for (s, c), v in Acoef.items():
        for i in range(r):
            ci = c[i]
            # (10.4.3): coefficient of t^s u^c in A(u) - A(..u_i q..) = u_i A(u) - u_i q A(tq; ..u_i q..)
            lhs = pmul(v, padd(ONE, mono(ci, -1)))
            if ci == 0:
                rhs = {}
            else:
                cm = list(c); cm[i] -= 1; cm = tuple(cm)
                prev = Acoef[s, cm]
                rhs = padd(prev, pneg(shift(prev, 1 + s + (ci - 1))))
            if lhs != rhs:
                bad.append(("10.4.3", s, c, i))
        # G_s(u) = 1/(u;q)_{s+1}: F_s = G_s (u;q)_{s+1} = 1
    for s in range(NT + 1):
        # multiply G_s by prod_i (u_i;q)_{s+1} and check = 1 up to total u-degree NU
        poch = {}
        for e in product(range(NU + 1), repeat=r):
            if sum(e) > NU:
                continue
            term = ONE
            for ei in e:
                # coefficient of u^ei in (u;q)_{s+1} = (-1)^ei q^{binom(ei,2)} [s+1, ei]
                term = pmul(term, shift(gauss(s + 1, ei), ei * (ei - 1) // 2), {0: (-1) ** ei})
            poch[e] = term
        for c in comps(r, NU):
            acc = {}
            for e, pe in poch.items():
                if all(e[i] <= c[i] for i in range(r)):
                    d = tuple(c[i] - e[i] for i in range(r))
                    acc = padd(acc, pmul(pe, Acoef[s, d]))
            want = ONE if sum(c) == 0 else ZERO
            if acc != want:
                bad.append(("F_s", s, c))
report(f"H6 (10.4.3) for every i, and F_s = G_s (u;q)_{{s+1}} = 1 (so G_s = 1/(u;q)_{{s+1}}, G_s(0)=1); r<=3, t-degree<=6, |c|<=6", not bad, str(bad[:3]))

print(f"elapsed {time.time() - T0:.1f}s")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
