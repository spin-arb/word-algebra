"""Local periods of infinite words: executable checks for Lothaire II sec. 8.3 (acow-ms pp. 258-268).

Run from this directory: python3 -I lp.py > lp.out
Conventions and frozen rules: LOG.md. Words are Python strings (prefixes) plus, for
eventually periodic words, an exact description (w, u) of x = w u^omega.
"""
from fractions import Fraction as F
from math import isqrt, ceil
from itertools import product
import sys

FAIL = []


def report(name, ok, detail=""):
    print(f"{name}\t{'PASS' if ok else 'FAIL'}\t{detail}")
    if not ok:
        FAIL.append(name)


def period(s):
    n = len(s)
    for p in range(1, n + 1):
        if all(s[i] == s[i + p] for i in range(n - p)):
            return p
    return n


def bordered(s):
    return period(s) < len(s)


def primitive(u):
    n = len(u)
    return all(not (n % d == 0 and u == u[:d] * (n // d)) for d in range(1, n))


def half(alpha, p):
    """least h with 2h >= alpha p (alpha a Fraction)."""
    return max(1, ceil(alpha * p / 2))


# ---------- central repetitions ----------

def central(x, j, alpha, pmax=None, clamp=True, lo=0):
    """rho_alpha at position j of a word known on x[lo:] (index lo..len-1).

    Returns (p, internal) for the least p, or ('unknown', p0) when a needed letter is
    beyond the known prefix before a p is found, or (None, None) if no p <= pmax works.
    clamp=True: letters left of lo are free (one-sided word); False: they must be known.
    """
    n = len(x)
    if pmax is None:
        pmax = n
    for p in range(1, pmax + 1):
        h = half(alpha, p)
        a = j - h + 1
        if clamp:
            a = max(lo, a)
        elif a < lo:
            continue  # two-sided: would need unknown letters; caller supplies enough
        b = j + h - p
        if b + p >= n:
            return ("unknown", p)
        if all(x[t] == x[t + p] for t in range(a, b + 1)):
            return (p, j - h + 1 >= lo)
    return (None, None)


def max_central_order_at_least(x, j, alpha, pmax, clamp=True):
    r = central(x, j, alpha, pmax, clamp)
    return r[0] not in (None, "unknown"), r


# ---------- finite words (calibration) ----------

def central_finite(w, i, alpha):
    """w 1-indexed as string, position i in 1..n-1, free letters on both sides."""
    n = len(w)
    for p in range(1, 4 * n + 2):
        h = half(alpha, p)
        a = max(1, i - h + 1)
        b = min(n, i + h) - p
        if all(w[t - 1] == w[t + p - 1] for t in range(a, b + 1)):
            return p
    raise AssertionError


def left_finite(s, alpha_len):
    """least p: suffix of s of length min(|s|, alpha_len(p)) has period p; returns (p, internal)."""
    i = len(s)
    for p in range(1, i + 1):
        L = alpha_len(p)
        m = min(i, L)
        suf = s[i - m:]
        if all(suf[t] == suf[t + p] for t in range(m - p)):
            return p, L <= i
    return i, False


def len_ge(alpha):
    return lambda p: ceil(alpha * p)


def len_gt_phi2(p):
    # least integer length > phi^2 p, phi^2 = (3 + sqrt5)/2 irrational
    return (3 * p + isqrt(5 * p * p)) // 2 + 1


def len_ge_phi2_minus(eps):
    # least integer length >= (phi^2 - eps) p, eps rational; exact comparison
    def f(p):
        L = max(1, (3 * p + isqrt(5 * p * p)) // 2 - int(eps * p) - 2)
        while not ge_phi2_minus(L, p, eps):
            L += 1
        return L
    return f


def ge_phi2_minus(L, p, eps):
    # L >= (phi^2 - eps) p  <=>  2L + 2 eps p - 3p >= p sqrt5
    lhs = 2 * F(L) + 2 * eps * p - 3 * p
    if lhs < 0:
        return False
    return lhs * lhs >= 5 * p * p


# ---------- K0 calibration ----------

def k0():
    w = "abaababaabaaba"
    r2 = [central_finite(w, i, F(2)) for i in range(1, 14)]
    r16 = [central_finite(w, i, F(8, 5)) for i in range(1, 14)]
    report("K0 Ex8.2.2 rho2 row", r2 == [2, 3, 1, 5, 2, 2, 8, 1, 3, 3, 1, 3, 2], str(r2))
    report("K0 Ex8.2.2 rho1.6 row", r16 == [2, 3, 1, 5, 2, 2, 5, 1, 3, 3, 1, 3, 2], str(r16))
    P2 = max(r2); C2 = [i + 1 for i, v in enumerate(r2) if v == P2]
    P16 = max(r16); C16 = [i + 1 for i, v in enumerate(r16) if v == P16]
    report("K0 Ex8.2.2 P,C", (P2, C2, P16, C16) == (8, [7], 5, [4, 7]), str((P2, C2, P16, C16)))
    l2 = [left_finite(w[:i], len_ge(F(2)))[0] for i in range(1, 15)]
    l265 = [left_finite(w[:i], len_ge(F(265, 100)))[0] for i in range(1, 15)]
    report("K0 Ex8.2.10 l2 row", l2 == [1, 2, 2, 1, 3, 3, 2, 2, 1, 5, 3, 1, 3, 3], str(l2))
    report("K0 Ex8.2.10 l2.65 row", l265 == [1, 2, 2, 3, 3, 3, 5, 5, 5, 5, 5, 8, 3, 3], str(l265))
    report("K0 period(w)=8", period(w) == 8)


# ---------- words ----------

def fib_prefix(n):
    s = "a"
    while len(s) < n:
        s = "".join("ab" if c == "a" else "a" for c in s)
    return s[:n]


def tm_prefix(n):
    return "".join("ab"[bin(i).count("1") % 2] for i in range(n))


def ev(w, u, n):
    s = w
    while len(s) < n:
        s += u
    return s[:n]


def fibs(limit):
    f = [1, 1]
    while f[-1] < limit:
        f.append(f[-1] + f[-2])
    return f


# ---------- K1 ----------

def k1():
    Fn = fibs(10 ** 6)
    N = Fn[27]
    x = fib_prefix(N)
    FS = set(Fn[2:])
    det = 0; bad = []
    j = 0
    while True:
        r = central(x, j, F(2), pmax=N)
        if r[0] == "unknown" or r[0] is None:
            break
        p, internal = r
        external = not internal
        should = (j + 2) in FS
        if external != should or (should and p != j + 2):
            bad.append((j, p, external))
        det += 1
        j += 1
    report("K1 Prop8.3.2 Fibonacci external iff j=F_n-2, rho2=F_n", not bad,
           f"positions 0..{det-1} determined in prefix of length {N}; first bad {bad[:3]}")
    return x, det


# ---------- K2 ----------

def unbordered_lengths(x, maxlen):
    """set of lengths L<=maxlen with an unbordered factor of x (finite string)."""
    out = set()
    for L in range(1, maxlen + 1):
        for i in range(len(x) - L + 1):
            if not bordered(x[i:i + L]):
                out.add(L)
                break
    return out


def k2():
    total = 0; bad = []
    for alph, maxl in (("ab", 10), ("abc", 6)):
        for L in range(1, maxl + 1):
            for t in product(alph, repeat=L):
                u = "".join(t)
                if not primitive(u):
                    continue
                total += 1
                P = L
                x = u * (6 + 2)  # one-sided prefix of length 8P
                rho = [central(x, j, F(2), pmax=P + 1)[0] for j in range(0, 2 * P)]
                M2 = max(rho) if all(isinstance(r, int) for r in rho) else None
                # two-sided: use the middle of a long block, no free letters
                y = u * 8
                rho2 = [central(y, j, F(2), pmax=P + 1, clamp=False, lo=0)[0]
                        for j in range(3 * P, 4 * P)]
                M2b = max(rho2) if all(isinstance(r, int) for r in rho2) else None
                ub = unbordered_lengths(u * 4, 2 * P + 1)
                U = max(ub)
                if not (M2 == P and M2b == P and U == P):
                    bad.append((u, M2, M2b, U))
    report("K2 Thm8.3.4/8.3.5/8.3.9/Cor8.3.10/Thm8.3.11 periodic: M2=U=P (one- and two-sided)",
           not bad, f"{total} primitive u; first bad {bad[:3]}")


# ---------- K3 ----------

def ev_periodic(w, u):
    """is w u^omega purely periodic?"""
    n = len(w) + 3 * len(u) + 2
    x = ev(w, u, 4 * n)
    for q in range(1, len(w) + len(u) + 1):
        if all(x[t] == x[t + q] for t in range(len(x) - q)):
            return True
    return False


def no_square_position(w, u):
    """least j with no central square in x = w u^omega, or None. Exact: a p>j works only if
    x_0..x_j reoccurs at p; beyond |w| the positions repeat mod |u|, so p <= |w|+|u|+j suffices."""
    for j in range(0, len(w) + 2 * len(u) + 2):
        bound = len(w) + len(u) + j + 1
        x = ev(w, u, j + 2 * bound + 2)
        r = central(x, j, F(2), pmax=bound)
        if r[0] is None:
            return j
    return None


def k3():
    cnt = 0; bad_a = []; bad_b = []; bad_b2 = []; bad_c = []; bad_d = []
    worst_c = 0; worst_d = 0
    for lw in range(1, 7):
        for tw in product("ab", repeat=lw):
            w = "".join(tw)
            for lu in range(1, 6):
                for tu in product("ab", repeat=lu):
                    u = "".join(tu)
                    if not primitive(u) or w[-1] == u[-1]:
                        continue  # canonical: shortest preperiod has last letter != u's last
                    if ev_periodic(w, u):
                        continue
                    cnt += 1
                    P = lu
                    # (a)
                    if no_square_position(w, u) is None:
                        bad_a.append((w, u))
                    # (b) unbordered factors of every length up to 40
                    x = ev(w, u, 200)
                    ub = unbordered_lengths(x, 40)
                    if ub != set(range(1, 41)):
                        bad_b.append((w, u, min(set(range(1, 41)) - ub)))
                    if not any(not bordered(x[i:i + L]) for L in range(40, 120)
                               for i in range(0, 200 - L + 1)):
                        bad_b2.append((w, u))
                    # (c) least k: internal central square at every j >= k (exact beyond |w|+P-1)
                    lim = len(w) + P
                    x = ev(w, u, 4 * (lim + 2 * P) + 10)
                    kmin = 0
                    for j in range(0, lim):
                        r = central(x, j, F(2), pmax=j + 1)
                        if not (isinstance(r[0], int) and r[1]):
                            kmin = j + 1
                    worst_c = max(worst_c, kmin - (len(w) + P))
                    if kmin > len(w) + P:
                        bad_c.append((w, u, kmin))
                    # (d) left local periods of order > phi^2 (point i = prefix length i, 1-indexed)
                    lim2 = len(w) + 3 * P + 2
                    x = ev(w, u, lim2 + 3 * P + 5)
                    ls = [left_finite(x[:i], len_gt_phi2) for i in range(1, len(x) + 1)]
                    L = max(p for p, _ in ls)
                    hmin = 0
                    for i in range(1, len(x) + 1):
                        if not ls[i - 1][1]:
                            hmin = i + 1  # least point i from which all are internal
                    worst_d = max(worst_d, hmin - (len(w) + 3 * P))
                    if not (P <= L) or hmin > len(w) + 3 * P + 1:
                        bad_d.append((w, u, L, hmin))
    report("K3a eventually periodic non-periodic: a position without central square", not bad_a,
           f"{cnt} words; first bad {bad_a[:3]}")
    report("K3b unbordered factors of every length 1..40", not bad_b, f"first bad {bad_b[:3]}")
    report("K3b' (supplement) an unbordered factor of length >= 40 in the prefix of length 200",
           not bad_b2, f"{cnt} words; first bad {bad_b2[:3]}")
    report("K3c least k (internal central square for all j>=k) <= |w|+|u|", not bad_c,
           f"max (k - |w| - |u|) = {worst_c}; first bad {bad_c[:3]}")
    report("K3d P <= L_phi2 and least h (left rep. order > phi^2 internal, points >= h) <= |w|+3|u|+1",
           not bad_d, f"max (h - |w| - 3|u|) = {worst_d} (1-indexed points); first bad {bad_d[:3]}")


# ---------- K4 ----------

def k4():
    rows = []
    for n in range(1, 13):
        u = "b" + "a" * n
        P = period(u * 4)
        x = u * 12
        kmin = 0
        for j in range(0, 3 * len(u)):
            r = central(x, j, F(2), pmax=j + 1)
            if not (isinstance(r[0], int) and r[1]):
                kmin = j + 1
        rows.append((n, P, kmin))
    print("K4 rows (n, period of (ba^n)^omega, least k with internal central square at all j>=k):", rows)
    report("K4 Rem8.3.15 printed 'period n'", all(P == n for n, P, _ in rows),
           "observed period n+1 for every n" if all(P == n + 1 for n, P, _ in rows) else "")
    report("K4 Rem8.3.15 printed 'k is 2'", all(k == 2 for _, _, k in rows),
           str(sorted(set(k for _, _, k in rows))))


# ---------- K5 ----------

def k5():
    rows = []; ok = True
    for n in range(1, 13):
        w = "aaab" * n
        x = w + "a" * 60
        ls = [left_finite(x[:i], len_gt_phi2) for i in range(1, len(x) + 1)]
        L = max(p for p, _ in ls)
        h1 = 0  # least 1-indexed point from which all internal
        for i in range(1, len(x) + 1):
            if not ls[i - 1][1]:
                h1 = i + 1
        # shortest prefix w' with x = w' y, y periodic
        sp = None
        for c in range(0, len(x)):
            tail = x[c:]
            if period(tail) == 1:
                sp = c
                break
        rows.append((n, L, h1, h1 - 1, sp))
        ok &= (L == 4 and sp == 4 * n)
    print("K5 rows (n, L_phi2, least 1-indexed point h, same 0-indexed, shortest w):", rows)
    report("K5 Rem8.3.19 L_phi2(x_n)=4 and |w|=4n", ok)
    report("K5 Rem8.3.19 k=14 suffices (1-indexed points)", all(r[2] <= 14 for r in rows),
           f"least h by n: {[r[2] for r in rows]}")


# ---------- K6 ----------

def ym(m, nmax):
    s = ""; blocks = []
    for n in range(m, nmax + 1):
        start = len(s)
        s += "a" * (n * n) + "b" * n
        blocks.append((n, start, len(s)))
    return s, blocks


def k6():
    bad = []; info = []
    for m in range(1, 5):
        nmax = m + 7
        y, blocks = ym(m, nmax + 2)
        stop = blocks[-3][2]  # positions inside blocks m..nmax
        for n, s0, s1 in blocks[:-2]:
            alpha = 2 - F(2, n + 1)
            for j in range(s0 - 1 if s0 else 0, s1 - 1):
                r = central(y, j, alpha, pmax=4 * (n + 2) ** 2)
                if not isinstance(r[0], int):
                    bad.append(("one-sided", m, n, j, r))
        # two-sided x_i = y_|i|: build index window [-W, W]
        W = len(y) - 1  # attempt 2: full mirror window (attempt 1 used W = stop, an edge artefact)
        z = "".join(y[abs(i)] for i in range(-W, len(y)))
        for n, s0, s1 in blocks[:-2]:
            alpha = 2 - F(2, n + 1)
            for jj in list(range(-(s1 - 1), -(s0 - 1) + 1)) + list(range(s0 - 1 if s0 else 0, s1 - 1)):
                j = jj + W  # index in z; left part ends at z[j]
                r = central(z, j, alpha, pmax=4 * (n + 2) ** 2, clamp=False, lo=0)
                if not isinstance(r[0], int):
                    bad.append(("two-sided", m, n, jj, r))
        # rho_{2-eps} at junctions of y_m
        for eps in (F(1, 2), F(1, 5)):
            vals = []
            for n, s0, s1 in blocks[:-2]:
                j = s1 - 1
                r = central(y, j, 2 - eps, pmax=4 * (n + 2) ** 2)
                vals.append((n, r[0]))
            info.append((m, str(eps), vals))
    report("K6 Ex8.3.6 order >= 2-2/(n+1) at every position (one- and two-sided)", not bad,
           f"first bad {bad[:3]}")
    for row in info:
        print("K6 rho_{2-eps}(y_m, junction after v_n): m, eps, [(n, rho)]", row)


def internal_exists(x, j, alpha, pmax):
    for p in range(1, pmax + 1):
        h = half(alpha, p)
        a, b = j - h + 1, j + h - p
        if a < 0 or b + p >= len(x):
            continue
        if all(x[t] == x[t + p] for t in range(a, b + 1)):
            return p
    return None


def k6b():
    # supplement (added after attempt 1, not a changed rule): the printed pairs are internal,
    # so y_m has an internal central repetition of order >= 2-2/(n+1) at every position j >= k;
    # report the least such k and the growth of the least internal period at junctions.
    for m in (1, 2):
        y, blocks = ym(m, m + 9)
        bad_from = -1; junction = []
        for n, s0, s1 in blocks[:-2]:
            alpha = 2 - F(2, n + 1)
            for j in range(s0 - 1 if s0 else 0, s1 - 1):
                if internal_exists(y, j, alpha, 4 * (n + 2) ** 2) is None:
                    bad_from = j
            junction.append((n, internal_exists(y, s1 - 1, alpha, 4 * (n + 2) ** 2)))
        print(f"K6b y_{m}: last position without internal order >= 2-2/(n+1): {bad_from}; "
              f"least internal period at the junction after v_n: {junction}")


# ---------- K7 ----------

def k7():
    x = "a" + "b" * 200
    res = []
    for alpha in (F(11, 10), F(3, 2), F(19, 10), F(2), F(5, 2)):
        r = central(x, 0, alpha, pmax=150)
        res.append((str(alpha), r[0]))
    print("K7 one-sided abbb..., position 0: (alpha, rho_alpha)", res)
    report("K7 'abbb... has no central repetition of any order alpha>1 at position 0'",
           all(r is None for _, r in res), str(res))
    z = "b" * 200 + "a" + "b" * 200
    res2 = []
    for jj, lab in ((199, "cut before a"), (200, "cut after a")):
        for alpha in (F(11, 10), F(3, 2), F(19, 10), F(2), F(5, 2)):
            r = central(z, jj, alpha, pmax=150, clamp=False)
            res2.append((lab, str(alpha), r[0]))
    print("K7 two-sided ...bbabb..., cuts adjacent to a: (cut, alpha, rho_alpha)", res2)
    report("K7 '...bbabb... has no central repetition of any order alpha>1 at the two cuts beside a'",
           all(r is None for _, _, r in res2), "")
    report("K7 statements hold for alpha >= 2",
           all(r is None for a, r in res if F(a) >= 2) and all(r is None for _, a, r in res2 if F(a) >= 2))


# ---------- K8 ----------

def k8():
    bad = []
    for m in range(1, 9):
        x = "a" * m + "b" + "a" * 400
        alpha = 2 - F(1, m)
        for j in range(0, m + 41):
            r = central(x, j, alpha, pmax=300)
            if not isinstance(r[0], int):
                bad.append((m, j, r))
    report("K8 Thm8.3.7 tightness a^m b a^omega: order >= 2-1/m at every checked position", not bad,
           f"first bad {bad[:3]}; not recurrent since b occurs once")
    # every one-sided word, every position, every alpha<2 (random prefixes)
    import random
    rnd = random.Random(20261207)
    bad2 = []
    for trial in range(300):
        x = "".join(rnd.choice("abc") for _ in range(3000))  # attempt 3: prefix long enough (attempt 2: 400, unknowns)
        for alpha in (F(3, 2), F(19, 10), F(39, 20)):
            for j in range(0, 30):
                # attempt 2: pmax large enough for the left-external construction
                # (p - ceil(alpha p / 2) > j); attempt 1 used pmax = 90, an artefact
                pm = ceil(2 * (j + 2) / (2 - alpha)) + 4
                r = central(x, j, alpha, pmax=pm)
                if not isinstance(r[0], int):
                    bad2.append((x[:10], j, str(alpha), r))
    report("K8b any one-sided word: a central repetition of every order alpha<2 at every position",
           not bad2, f"300 random ternary prefixes, j<30, alpha in 3/2,19/10,39/20; first bad {bad2[:2]}")


# ---------- K9, K10 ----------

def k9(x, det):
    out = []
    for eps in (F(1, 2), F(1, 5), F(1, 10)):
        alpha = 2 - eps
        last_bad = -1; vals = []
        J = min(det, 20000)
        for j in range(J):
            r = central(x, j, alpha, pmax=j + 1)
            if not (isinstance(r[0], int) and r[1]):
                last_bad = j
            vals.append(r[0] if isinstance(r[0], int) else None)
        after = [v for v in vals[last_bad + 1:] if v is not None]
        out.append((str(eps), last_bad, max(after) if after else None, J))
    print("K9 Prob8.3.3 Fibonacci: (eps, last j < J without internal central rep. of order >= 2-eps, "
          "max internal rho after it, J)", out)
    out2 = []
    J = 20000
    for eps in (F(1, 2), F(1, 5), F(1, 10)):
        f = len_ge_phi2_minus(eps)
        last_bad = -1
        for i in range(1, J + 1):
            p, internal = left_finite(x[:i], f) if i < 400 else left_fast(x, i, f)
            if not internal:
                last_bad = i
        out2.append((str(eps), last_bad, J))
    print("K9 Prob8.3.4 Fibonacci: (eps, last 1-indexed point <= J without internal left rep. of order "
          ">= phi^2-eps, J)", out2)
    # exactness check of phi^2 itself: points without internal left rep of order > phi^2
    lastgt = -1; cntgt = 0
    for i in range(1, 3001):
        p, internal = left_finite(x[:i], len_gt_phi2) if i < 400 else left_fast(x, i, len_gt_phi2)
        if not internal:
            lastgt = i; cntgt += 1
    print(f"K9 Fibonacci: points <= 3000 without internal left rep. of order > phi^2: {cntgt}, last {lastgt}")


def left_fast(x, i, f):
    for p in range(1, i + 1):
        L = f(p)
        m = min(i, L)
        if all(x[t] == x[t + p] for t in range(i - m, i - p)):
            return p, L <= i
    return i, False


def k10(x, det):
    bad = []
    for j in range(det):
        r = central(x, j, F(2))
        if not isinstance(r[0], int):
            bad.append(j)
    t = tm_prefix(1 << 15)
    badt = []; dett = 0
    for j in range(0, 1 << 13):
        r = central(t, j, F(2))
        if r[0] == "unknown":
            break
        dett += 1
        if r[0] is None:
            badt.append(j)
    report("K10 Thm8.3.7 forward: square at every determined position (Fibonacci, Thue-Morse)",
           not bad and not badt, f"Fibonacci {det} positions, Thue-Morse {dett} positions")


def k11():
    # supplement added after reading Problem 8.3.1 (p. 271): longest factor of u^Z (u primitive)
    # whose least period is < |u|; Fine-Wilf predicts exactly 2|u| - 3
    rows = []
    for P in range(2, 11):
        best = 0
        for t in product("ab", repeat=P):
            u = "".join(t)
            if not primitive(u):
                continue
            x = u * 6
            for i in range(P):
                for L in range(2 * P - 1, best, -1):
                    if period(x[i:i + L]) < P:
                        best = L
                        break
        rows.append((P, best))
    print("K11 (P, longest factor of a binary P-periodic word with smaller period):", rows)
    report("K11 Prob8.3.1 no factor of length 2P-1 with period < P; sharp value 2P-3",
           all(b == 2 * P - 3 for P, b in rows))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    k0()
    if FAIL:
        print("calibration failed; stopping"); sys.exit(1)
    x, det = k1()
    k2(); k3(); k4(); k5(); k6(); k6b(); k7(); k8(); k9(x, det); k10(x, det); k11()
    print("FAILED:", FAIL)
