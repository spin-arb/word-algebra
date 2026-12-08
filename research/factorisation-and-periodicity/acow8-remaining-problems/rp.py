"""Checks for Lothaire II ch. 8 Problems 8.2.4, 8.2.9, 8.2.12, 8.3.4 (rules R0-R4 in LOG.md).

Usage: python3 rp.py R0|R1|R2|R3|R4 [args]
Words are Python strings; positions follow the source: a_1..a_n, point i.
"""
import sys
from fractions import Fraction
from itertools import product
from math import isqrt, gcd
from multiprocessing import Pool


def least_period(s):
    n = len(s)
    if n == 0:
        return 0
    f = [0] * n
    k = 0
    for i in range(1, n):
        while k and s[i] != s[k]:
            k = f[k - 1]
        if s[i] == s[k]:
            k += 1
        f[i] = k
    return n - f[-1]


def prefix_periods(s):
    """pp[i] = least period of s[:i], i = 1..n (pp[0] = 0)."""
    n = len(s)
    f = [0] * n
    k = 0
    for i in range(1, n):
        while k and s[i] != s[k]:
            k = f[k - 1]
        if s[i] == s[k]:
            k += 1
        f[i] = k
    return [0] + [i + 1 - f[i] for i in range(n)]


# ---------- central squares (alpha = 2) ----------

def rho2(w, i):
    """least p with (x, x), |x| = p, matching w at point i (1 <= i < n); free letters outside."""
    n = len(w)
    p = 1
    while True:
        lo = max(1, i - p + 1)
        hi = min(n, i + p) - p
        ok = True
        for t in range(lo, hi + 1):
            if w[t - 1] != w[t - 1 + p]:
                ok = False
                break
        if ok:
            return p
        p += 1


def central_profile(w):
    n = len(w)
    r = [rho2(w, i) for i in range(1, n)]
    P = max(r)
    C = [i for i in range(1, n) if r[i - 1] == P]
    return r, P, C


# ---------- left repetitions ----------

def phi2_len(q):
    """least integer length >= phi^2 q (phi^2 q irrational for q >= 1)."""
    return q + (q + isqrt(5 * q * q)) // 2 + 1


def alpha_len(alpha, q):
    if alpha == "phi2":
        return phi2_len(q)
    x = alpha * q
    return -((-x.numerator) // x.denominator)


def has_period_suffix(w, i, m, q):
    # suffix of a_1..a_i of length m has period q
    s = i - m
    for t in range(s, i - q):
        if w[t] != w[t + q]:
            return False
    return True


def ell(w, i, alpha="phi2"):
    q = 1
    while True:
        m = min(i, alpha_len(alpha, q))
        if has_period_suffix(w, i, m, q):
            return q
        q += 1


def left_profile(w, alpha="phi2"):
    n = len(w)
    l = [ell(w, i, alpha) for i in range(1, n + 1)]
    Q = max(l)
    K = [i for i in range(1, n + 1) if l[i - 1] == Q]
    return l, Q, K


def words(k, n):
    for t in product("abc"[:k], repeat=n):
        if n == 0 or t[0] == "a":  # first letter normalised (renaming symmetry)
            # further normalisation: first occurrence order of letters
            seen = []
            ok = True
            for c in t:
                if c not in seen:
                    if c != "abc"[len(seen)]:
                        ok = False
                        break
                    seen.append(c)
            if ok:
                yield "".join(t)


# ---------- R0 ----------

def R0():
    w = "abaababaabaaba"
    r, P, C = central_profile(w)
    assert r == [2, 3, 1, 5, 2, 2, 8, 1, 3, 3, 1, 3, 2], r
    assert P == 8 and C == [7]
    # rho_1.6 row via general central check
    l, Q, K = left_profile(w, Fraction(2))
    assert l == [1, 2, 2, 1, 3, 3, 2, 2, 1, 5, 3, 1, 3, 3], l
    assert Q == 5 and K == [10]
    l, Q, K = left_profile(w, Fraction(265, 100))
    assert l == [1, 2, 2, 3, 3, 3, 5, 5, 5, 5, 5, 8, 3, 3], l
    assert Q == 8 and K == [12]
    w2 = "a" + w
    l, Q, K = left_profile(w2, Fraction(2))
    print("w' ell_2 row:", l, "Q", Q, "R", max(K), "p(prefix R)", least_period(w2[: max(K)]))
    # phi^2 lengths sanity
    import math
    phi2 = (3 + math.sqrt(5)) / 2
    for q in range(1, 2000):
        assert phi2_len(q) == math.floor(phi2 * q) + 1
    print("R0 calibration passed")


# ---------- R1 ----------

def r1_word(w):
    n = len(w)
    p = least_period(w)
    r, P, C = central_profile(w)
    assert P == p, (w, P, p)  # Theorem 8.2.5
    Cs = set(C)
    g = cur = 0
    for i in range(1, n):
        if i in Cs:
            cur = 0
        else:
            cur += 1
            g = max(g, cur)
    return p, g, C


def interior_gap(n, C):
    return max([b - a - 1 for a, b in zip(C, C[1:])], default=0)


def r1b_chunk(args):
    k, n = args
    tight = []
    for w in words(k, n):
        p, g, C = r1_word(w)
        gi = interior_gap(n, C)
        assert gi <= max(0, p - 2)
        if p >= 3 and gi == p - 2:
            tight.append((w, p, C))
    return k, n, tight


def R1b():
    jobs = [(2, n) for n in range(2, 19)] + [(3, n) for n in range(2, 12)]
    with Pool(4) as pool:
        res = pool.map(r1b_chunk, jobs, chunksize=1)
    for k, n, tight in sorted(res):
        other = [t for t in tight if not is_amb(t[0])]
        print(f"k={k} n={n}: interior-tight {len(tight)}; not a^m b a^m b a^m {len(other)}; "
              f"using 3 letters {sum(len(set(t[0])) == 3 for t in tight)}")
        for w, p, C in other[:6]:
            print(f"  {w} p={p} critical={C}")
    cw = central_words(40)
    nt = 0
    for w, (p, q) in sorted(cw.items(), key=lambda x: (len(x[0]), x[0])):
        pw, g, C = r1_word(w)
        gi = interior_gap(len(w), C)
        t = pw >= 3 and gi == pw - 2
        nt += t
        if t or len(w) <= 16:
            print(f"  central {w} (p,q)=({p},{q}) p(w)={pw} interior gap={gi} interior-tight={t}")
    print("central words interior-tight:", nt, "of", len(cw))


def r1_chunk(args):
    k, n = args
    bad = []
    tight = []
    for w in words(k, n):
        p, g, C = r1_word(w)
        if g > max(0, p - 2):
            bad.append(w)
        elif p >= 3 and g == p - 2:
            tight.append((w, p, C))
    return k, n, bad, tight


def is_amb(w):
    # a^m b a^m b a^m up to renaming
    a = w[0]
    parts = w.split(w[w.index(next(c for c in w if c != a))]) if any(c != a for c in w) else [w]
    if len(set(w)) != 2 or len(parts) != 3:
        return False
    m = len(parts[0])
    return m >= 1 and all(x == a * m for x in parts)


def central_words(maxlen):
    out = {}
    for q in range(2, maxlen + 3):
        for p in range(1, q):
            if gcd(p, q) != 1 or p + q - 2 > maxlen or p + q - 2 < 1:
                continue
            n = p + q - 2
            # union-find on positions with periods p, q
            par = list(range(n))

            def find(x):
                while par[x] != x:
                    par[x] = par[par[x]]
                    x = par[x]
                return x

            for d in (p, q):
                for t in range(n - d):
                    a, b = find(t), find(t + d)
                    if a != b:
                        par[a] = b
            roots = sorted({find(t) for t in range(n)}, key=lambda r: min(t for t in range(n) if find(t) == r))
            if len(roots) != 2:
                continue
            lab = {roots[0]: "a", roots[1]: "b"}
            w = "".join(lab[find(t)] for t in range(n))
            assert w == w[::-1], (p, q, w)
            out.setdefault(w, (p, q))
    return out


def R1():
    jobs = [(2, n) for n in range(2, 19)] + [(3, n) for n in range(2, 12)]
    with Pool(4) as pool:
        res = pool.map(r1_chunk, jobs, chunksize=1)
    for k, n, bad, tight in sorted(res):
        other = [t for t in tight if not is_amb(t[0])]
        print(f"k={k} n={n}: violations {len(bad)}; tight {len(tight)}; tight not a^m b a^m b a^m {len(other)}")
        for w in bad[:3]:
            print("  VIOLATION", w)
        for w, p, C in other[:4]:
            print(f"  tight {w} p={p} critical={C}")
    cw = central_words(40)
    print("central words (binary, length <= 40):", len(cw))
    nt = 0
    for w, (p, q) in sorted(cw.items(), key=lambda x: (len(x[0]), x[0])):
        pw, g, C = r1_word(w)
        t = pw >= 3 and g == pw - 2
        nt += t
        if len(w) <= 22 or t:
            print(f"  central {w} (p,q)=({p},{q}) p(w)={pw} gap={g} tight={t} critical={C}")
    print("central words tight:", nt)


# ---------- R2 ----------

def r2_chunk(args):
    k, n = args
    cnt = 0
    failT = []
    failL = []
    weakT = []
    eqT = []
    for w in words(k, n):
        lw = [None] + [ell(w, i) for i in range(1, n + 1)]
        for h in range(2, n + 1):
            for kk in range(h, n + 1):
                v = w[h - 1 : kk]
                pv = least_period(v)
                if pv < 2:
                    continue
                if least_period(w[h - 2 : kk]) <= pv:
                    continue
                lv, Qv, Kv = left_profile(v)
                T = min(Kv)
                cnt += 1
                iT = h - 1 + T
                if not lw[iT] > pv:
                    failT.append((w, h, kk, v, pv, T, Qv, lw[iT]))
                    if not lw[iT] >= Qv:
                        weakT.append((w, h, kk))
                    if pv == Qv:
                        eqT.append((w, h, kk, v))
                if not lw[T] > pv:
                    failL.append((w, h, kk))
    return k, n, cnt, failT, failL, weakT, eqT


def R2():
    jobs = [(2, n) for n in range(2, 15)] + [(3, n) for n in range(2, 10)]
    with Pool(4) as pool:
        res = pool.map(r2_chunk, jobs, chunksize=1)
    for k, n, cnt, failT, failL, weakT, eqT in sorted(res):
        print(f"k={k} n={n}: instances {cnt}; fail(T) {len(failT)}; fail(L) {len(failL)}; "
              f"fail(T) with ell < Q(v) {len(weakT)}; fail(T) with p(v) = Q(v) {len(eqT)}")
        for f in failT[:2]:
            print("  T-fail w=%s h=%d k=%d v=%s p(v)=%d T(v)=%d Q(v)=%d ell(w,h-1+T)=%d" % f)
        for f in eqT[:2]:
            print("  T-fail with p(v)=Q(v):", f)
        for f in failL[:1]:
            print("  L-fail", f)


# ---------- R3 ----------

def r3_word_stats(k, N):
    """DFS over the trie of words (letters normalised); per-length C* under readings W, P, Z."""
    best = {r: {} for r in "WPZ"}  # reading -> n -> (Cmax, [words])
    phi2 = None

    def node(w, adm):
        i = len(w)
        if i >= 1:
            # suffixes of w: least periods via KMP on reversed word
            rv = w[::-1]
            sp = prefix_periods(rv)  # sp[m] = least period of the suffix of length m
            zs = [m for m in range(1, i + 1) if is_ge_phi2(m, sp[m])]
            nW = len(zs)
            nP = len({sp[m] for m in zs})
            pref_p = least_period(w)
            adm = {r: adm[r] + ([(i, pref_p)] if {"W": nW, "P": nP, "Z": nW}[r] <= (0 if r == "Z" else 1) else [])
                   for r in "WPZ"}
            for r in "WPZ":
                Cw = min(Fraction(i - j, pj) for j, pj in adm[r]) if adm[r] else None
                d = best[r].setdefault(i, [None, []])
                if Cw is None:
                    d[1].append(("NONE", w))
                    continue
                if d[0] is None or Cw > d[0]:
                    d[0] = Cw
                    d[1] = [w]
                elif Cw == d[0] and len(d[1]) < 5:
                    d[1].append(w)
        if i == N:
            return
        used = sorted(set(w))
        for c in "abc"[:k]:
            if c in used or c == "abc"[len(used)]:
                node(w + c, adm)

    node("", {r: [] for r in "WPZ"})
    return best


def is_ge_phi2(m, p):
    # m >= phi^2 p  <=> m >= phi2_len(p) (irrational); kept for clarity
    return m >= phi2_len(p)


def R3():
    for k, N in ((2, 18), (3, 11)):
        best = r3_word_stats(k, N)
        for r in "WPZ":
            print(f"k={k} reading {r}:")
            for n in sorted(best[r]):
                C, ws = best[r][n]
                print(f"  n={n}: C* = {C} ({float(C) if C is not None else None}) e.g. {ws[:3]}")


# ---------- R4 ----------

def fib(N):
    s = "a"
    while len(s) < N:
        s = "".join("ab" if c == "a" else "a" for c in s)
    return s[:N]


def R4():
    import math
    phi2 = (3 + math.sqrt(5)) / 2
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    f = fib(N + 5)
    # (a) external left repetitions: at every n, period p(f_1..f_n) extended to the left gives any order
    for n in range(1, 2001):
        p = least_period(f[:n])
        assert ell(f, n, Fraction(100)) <= p  # order >= 100 exists, period <= p (external allowed)
    print("R4(a): at every n <= 2000 a left repetition of order >= 100 exists (external allowed)")
    # (b) internal: e(n) = max over suffixes |z|/p(z); compute via max over q of (longest suffix with period q)/q
    # longest suffix of f_1..f_n with period q: run_q(n) = q + c_q(n), c_q(n) = #consecutive t<=n with f_t = f_{t-q}
    import numpy as np
    fa = np.frombuffer(f.encode(), dtype=np.uint8)
    e = [None] * (N + 1)
    c = np.zeros(N + 2, dtype=np.int64)
    qs = np.arange(N + 2, dtype=np.int64)
    for n in range(1, N + 1):
        if n == 1:
            e[n] = Fraction(1)
            continue
        q = qs[1:n]
        match = fa[n - 1 - q] == fa[n - 1]
        c[1:n] = np.where(match, c[1:n] + 1, 0)
        L = np.minimum(n, q + c[1:n])
        r = L / q
        mx = r.max()
        cand = np.nonzero(r >= mx - 1e-9)[0]
        best = max(Fraction(int(L[j]), int(q[j])) for j in cand)
        e[n] = max(best, Fraction(1))
    lo = {}
    for eps in (0.5, 0.2, 0.1, 0.05, 0.02):
        last = max([n for n in range(1, N + 1) if float(e[n]) < phi2 - eps], default=0)
        lo[eps] = last + 1
    # exact test e(n) < phi^2: num/den < phi^2 <=> num < phi2 * den <=> num < phi2_len(den) (num integer)
    belowphi = [n for n in range(1, N + 1) if e[n].numerator < phi2_len(e[n].denominator)]
    print("R4(b): n <= %d; count of n with e(n) < phi^2: %d; with e(n) >= phi^2: %d" % (N, len(belowphi), N - len(belowphi)))
    for eps, nb in lo.items():
        print(f"  eps={eps}: e(n) >= phi^2 - eps for all {nb} <= n <= {N}")
    tail = [n for n in belowphi if n > 50]
    print("  n > 50 with e(n) < phi^2 (first 30):", [(n, str(e[n]), round(float(e[n]), 6)) for n in tail[:30]])
    print("  last 10:", [(n, str(e[n]), round(float(e[n]), 6)) for n in tail[-10:]])
    mins = []
    for lo_n in (100, 1000, 5000, 10000):
        m = min(e[n] for n in range(lo_n, N + 1))
        mins.append((lo_n, str(m), float(m)))
    print("  min e(n) over n >= lo:", mins, "phi^2 =", phi2)


if __name__ == "__main__":
    if sys.argv[1] not in ("R2b", "R2c"):
        {"R0": R0, "R1": R1, "R1b": R1b, "R2": R2, "R3": R3, "R4": R4}[sys.argv[1]]()


def r2b_chunk(args):
    k, n = args
    cnt = fa = fb = 0
    exa = []
    for w in words(k, n):
        lw = [None] + [ell(w, i) for i in range(1, n + 1)]
        for h in range(2, n + 1):
            for kk in range(h, n + 1):
                v = w[h - 1 : kk]
                pv = least_period(v)
                if pv < 2 or least_period(w[h - 2 : kk]) <= pv:
                    continue
                lv, Qv, Kv = left_profile(v)
                x = lw[h - 1 + min(Kv)]
                cnt += 1
                if not x > Qv:
                    fa += 1
                    exa.append((w, h, kk))
                if not x > pv and not x >= pv:
                    fb += 1
    return k, n, cnt, fa, fb, exa[:3]


def R2b():
    jobs = [(2, n) for n in range(2, 15)] + [(3, n) for n in range(2, 10)]
    with Pool(4) as pool:
        for r in sorted(pool.map(r2b_chunk, jobs, chunksize=1)):
            print("k=%d n=%d: instances %d; fail ell > Q(v) %d; printed failures with ell < p(v) %d; %s" % r)


if __name__ == "__main__" and sys.argv[1] == "R2b":
    R2b()


def r2c_chunk(args):
    k, n = args
    cnt = fails = 0
    for w in words(k, n):
        lw = [None] + [ell(w, i) for i in range(1, n + 1)]
        for h in range(2, n + 1):
            for kk in range(h, n + 1):
                v = w[h - 1 : kk]
                lv, Q, K = left_profile(v)
                T = min(K)
                seg = w[h - 2 : h - 1 + T]
                if all(seg[t] == seg[t + Q] for t in range(len(seg) - Q)):
                    continue
                cnt += 1
                if not lw[h - 1 + T] > Q:
                    fails += 1
    return k, n, cnt, fails


if __name__ == "__main__" and sys.argv[1] == "R2c":
    with Pool(4) as pool:
        for r in sorted(pool.map(r2c_chunk, [(2, n) for n in range(2, 15)] + [(3, n) for n in range(2, 10)], chunksize=1)):
            print("k=%d n=%d: instances %d; failures %d" % r)
