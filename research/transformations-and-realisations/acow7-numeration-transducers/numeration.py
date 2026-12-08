"""Executable witnesses for acow ch. 7 secs. 7.1, 7.2, 7.4 and Problems.

Standard library only.  Exact arithmetic throughout, except that the sign of a
non-zero element of Q(beta) is read from a 120-digit decimal evaluation (the
one numerical step; zero itself is decided exactly).  Bounds are those frozen
in LOG.md.  Run: python3 -I numeration.py > numeration.out
Exit status 0 only if every check marked CHECK passes; printed statements that
fail are reported as REFUTED with the repaired statement checked beside them.
"""

import itertools
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import gcd, isqrt

getcontext().prec = 130
random.seed(20261208)

FAILS = []


def check(name, ok, detail=""):
    print(("ok      " if ok else "FAIL    ") + name + (("  :: " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def refuted(name, detail):
    print("REFUTED " + name + "  :: " + detail)


def note(s):
    print("        " + s)


def section(s):
    print()
    print("== " + s)


# ---------------------------------------------------------------------------
# (a) Lemma 7.1.1, Props 7.1.3-7.1.4, Cor 7.1.5, Figure 7.1
# ---------------------------------------------------------------------------

def normal_int(N, base):
    """<N>_base, most significant first; <0> is the empty word."""
    assert N >= 0
    out = []
    while N:
        out.append(N % base)
        N //= base
    return out[::-1]


def value_int(w, base):
    v = 0
    for d in w:
        v = v * base + d
    return v


def carry_transducer(base, C):
    """States Q = {s in Z : |s| < gamma}, gamma = m/(base-1); edges s -c/a-> s'
    with s + c = base*s' + a, a in A = {0..base-1} (Lemma 7.1.1)."""
    A = range(base)
    m = max(abs(c - a) for c in C for a in A)
    gamma = F(m, base - 1)
    Q = [s for s in range(-m - 1, m + 2) if abs(s) < gamma]
    E = {}
    bound_ok = True
    for s in Q:
        for c in C:
            a = (s + c) % base
            s2 = (s + c - a) // base
            if abs(s2) >= gamma:
                bound_ok = False
            E[(s, c)] = (a, s2)
    return Q, E, bound_ok


def run_carry(E, base, w):
    """Read w = c_n..c_0 from the right; return (v, states visited)."""
    s = 0
    outs = []
    seen = [0]
    for c in reversed(w):
        a, s = E[(s, c)]
        outs.append(a)
        seen.append(s)
    if s < 0:
        return None, seen
    return normal_int(s, base) + outs[::-1], seen


def part_a():
    section("(a) Lemma 7.1.1 / Props 7.1.3-7.1.4 / Cor 7.1.5 / Figure 7.1 (acow-ms pp. 204-206)")
    total = 0
    lead_zero_neg = 0
    for base in range(2, 7):
        alphabets = [("addition", list(range(0, 2 * (base - 1) + 1))),
                     ("subtraction", list(range(-(base - 1), base)))]
        for k in range(3):
            lo = random.randint(-2 * base, 0)
            hi = random.randint(base - 1, 3 * base)
            C = sorted(set(range(base)) | set(random.sample(range(lo, hi + 1), 3)))
            alphabets.append(("random%d" % k, C))
        L = 7 if base <= 3 else 5
        for name, C in alphabets:
            if len(C) ** L > 400000:
                L2 = 4
            else:
                L2 = L
            Q, E, bound_ok = carry_transducer(base, C)
            check("Lemma 7.1.1 carry bound |s'| < gamma, base %d, %s C=%s, |Q|=%d" % (base, name, C, len(Q)), bound_ok)
            bad_val = 0
            bad_states = 0
            bad_remark = 0
            bad_713 = 0
            for n in range(0, L2 + 1):
                for w in itertools.product(C, repeat=n):
                    N = value_int(w, base)
                    v, seen = run_carry(E, base, w)
                    if any(s not in Q for s in seen):
                        bad_states += 1
                    if N < 0:
                        if v is not None:
                            bad_val += 1
                        continue
                    total += 1
                    if v is None or value_int(v, base) != N:
                        bad_val += 1
                        continue
                    normal = normal_int(N, base)
                    if (v == normal) != (len(v) == 0 or v[0] != 0):
                        bad_remark += 1
                    if min(C) >= 0 and n > 0 and w[0] != 0 and v != normal:
                        bad_713 += 1
                    if min(C) < 0 and n > 0 and w[0] != 0 and v != normal:
                        lead_zero_neg += 1
            check("  value preserved, carries in Q (base %d, %s, words <= %d)" % (base, name, L2),
                  bad_val == 0 and bad_states == 0, "value %d states %d" % (bad_val, bad_states))
            check("  Remark p. 205: output normal iff no leading zero", bad_remark == 0)
            if min(C) >= 0:
                check("  Prop 7.1.3: C nonnegative, input without leading zero -> output normal", bad_713 == 0)
    note("words processed with nonnegative value: %d" % total)
    note("signed alphabets: %d inputs without leading zero gave an output with leading zeros "
         "(why Prop 7.1.3 needs C >= 0 and Prop 7.1.4 a zero-stripping left sequential stage)" % lead_zero_neg)

    # Figure 7.1: base 2, C = {-1, 0, 1}, trimmed to states reachable from 0.
    Q, E, _ = carry_transducer(2, [-1, 0, 1])
    reach, stack = {0}, [0]
    while stack:
        s = stack.pop()
        for c in (-1, 0, 1):
            s2 = E[(s, c)][1]
            if s2 not in reach:
                reach.add(s2)
                stack.append(s2)
    edges = sorted((s, c, E[(s, c)][0], E[(s, c)][1]) for s in reach for c in (-1, 0, 1))
    note("Lemma Q = %s; reachable from 0: %s" % (Q, sorted(reach)))
    for e in edges:
        note("  %2d --%2d/%d--> %2d" % e)
    fig = {(0, 0, 0, 0), (0, 1, 1, 0), (0, -1, 1, -1), (-1, -1, 0, -1), (-1, 0, 1, -1), (-1, 1, 0, 0)}
    check("Figure 7.1 rebuilt edge by edge (states 0 and -1, six edges, terminal 0 only)",
          set(edges) == fig and sorted(reach) == [-1, 0])


# ---------------------------------------------------------------------------
# (b) Prop 7.1.6
# ---------------------------------------------------------------------------

def part_b():
    section("(b) Prop 7.1.6: squaring (acow-ms p. 206)")
    ok_ge2 = True
    for n in range(1, 17):
        sq = normal_int((2 ** n - 1) ** 2, 2)
        printed = [1] * (n - 1) + [0] * n + [1]
        if n >= 2 and sq != printed:
            ok_ge2 = False
        if n == 1:
            note("n = 1: <1^2>_2 = %s; printed word 1^(n-1) 0^n 1 = %s" % (sq, printed))
            if sq != printed:
                refuted("Prop 7.1.6 proof, image set {1^(n-1) 0^n 1 | n >= 1}",
                        "at n = 1 the square of 1 is '1', not '01'; the image is {1} u {1^(n-1) 0^n 1 | n >= 2}, "
                        "still non-recognisable, so the proposition stands")
    check("<(2^n-1)^2>_2 = 1^(n-1) 0^n 1 for 2 <= n <= 16", ok_ge2)


# ---------------------------------------------------------------------------
# (c) Problems 7.1.2-7.1.5
# ---------------------------------------------------------------------------

def part_c():
    section("(c) Problems 7.1.2-7.1.5 (acow-ms pp. 231-232)")
    # 7.1.2 multiplication by k: right subsequential, states = carries 0..k-1.
    ok_mul = True
    ok_div = True
    for base in range(2, 6):
        for k in range(1, 8):
            for n in range(0, 7 if base <= 3 else 5):
                for w in itertools.product(range(base), repeat=n):
                    N = value_int(w, base)
                    s, outs = 0, []
                    for d in reversed(w):
                        t = s + k * d
                        outs.append(t % base)
                        s = t // base
                        if not (0 <= s < k):
                            ok_mul = False
                    v = normal_int(s, base) + outs[::-1]
                    if value_int(v, base) != k * N:
                        ok_mul = False
                    # 7.1.2 division by k: left sequential, states = remainders 0..k-1.
                    r, q = 0, []
                    for d in w:
                        t = r * base + d
                        qd = t // k
                        if not (0 <= qd < base):
                            ok_div = False
                        q.append(qd)
                        r = t % k
                    if value_int(q, base) != N // k or len(q) != len(w):
                        ok_div = False
    check("Problem 7.1.2: multiplication by k <= 7 by a right subsequential carry transducer (k states), bases 2-5", ok_mul)
    check("Problem 7.1.2: division by k <= 7 by a left sequential remainder transducer (k states, letter-to-letter)", ok_div)

    # 7.1.3 rational iff eventually periodic, standard base.
    ok = True
    for base in range(2, 11):
        for q in range(1, 61):
            for p in range(0, q):
                r, seen, i = p, {}, 0
                while r not in seen:
                    seen[r] = i
                    r = (r * base) % q
                    i += 1
            # converse: value of u v^omega is rational and re-expands to u v^omega
        for _ in range(200):
            u = [random.randrange(base) for _ in range(random.randint(0, 4))]
            v = [random.randrange(base) for _ in range(random.randint(1, 4))]
            if all(d == base - 1 for d in v):
                continue
            x = F(value_int(u, base), base ** len(u)) + F(value_int(v, base), base ** len(u) * (base ** len(v) - 1))
            digits, r = [], x
            for _ in range(len(u) + 3 * len(v)):
                r *= base
                d = int(r)
                digits.append(d)
                r -= d
            want = (u + v * 4)[:len(u) + 3 * len(v)]
            if digits != want:
                ok = False
    check("Problem 7.1.3: p/q (q <= 60) eventually periodic; random u v^omega (no (b-1)^omega tail) has rational value re-expanding to itself, bases 2-10", ok)

    # 7.1.4 negative base -b, digits 0..b-1; 7.1.5 balanced ternary and odd balanced bases.
    def count_reps(base, digits, L, R):
        cnt = {}
        for n in range(1, L + 1):
            for w in itertools.product(digits, repeat=n):
                if w[0] == 0:
                    continue
                v = value_int(w, base)
                if -R <= v <= R:
                    cnt[v] = cnt.get(v, 0) + 1
        return cnt

    for b in range(2, 6):
        L = {2: 13, 3: 9, 4: 7, 5: 6}[b]
        R = (b ** (L - 1) - 1) // (b + 1)
        cnt = count_reps(-b, range(b), L, R)
        ok = all(cnt.get(N, 0) == 1 for N in range(-R, R + 1) if N != 0)
        check("Problem 7.1.4: base -%d, digits 0..%d: every 0 < |N| <= %d has exactly one integer representation (words <= %d)" % (b, b - 1, R, L), ok)
        # addition: carry transducer in base -b, C = {0..2(b-1)}
        C = list(range(0, 2 * b - 1))
        m = max(abs(c - a) for c in C for a in range(b))
        gamma = F(m, b - 1)
        okadd = True
        for n in range(0, 6 if b <= 3 else 4):
            for w in itertools.product(C, repeat=n):
                s, outs = 0, []
                for c in reversed(w):
                    a = (s + c) % b
                    s2 = (s + c - a) // (-b)
                    if abs(s2) >= gamma:
                        okadd = False
                    outs.append(a)
                    s = s2
                # terminal: the base -b representation of the carry
                tail, t = [], s
                while t:
                    a = t % b
                    tail.append(a)
                    t = (t - a) // (-b)
                v = tail[::-1] + outs[::-1]
                if value_int(v, -b) != value_int(w, -b):
                    okadd = False
        check("Problem 7.1.4: addition in base -%d by a letter-to-letter right subsequential carry transducer (|carry| < %s)" % (b, gamma), okadd)
    for b in (3, 5, 7):
        h = (b - 1) // 2
        L = {3: 9, 5: 6, 7: 5}[b]
        R = (b ** L - 1) // 2
        R = min(R, 3000)
        cnt = count_reps(b, range(-h, h + 1), L, R)
        ok = all(cnt.get(N, 0) == 1 for N in range(-R, R + 1) if N != 0)
        check("Problem 7.1.5: base %d, digits -%d..%d: every 0 < |N| <= %d has exactly one integer representation" % (b, h, h, R), ok)
    # even bases: no symmetric complete residue system; {-b/2+1..b/2} works
    for b in (4, 6):
        digs = range(-b // 2 + 1, b // 2 + 1)
        L = {4: 7, 6: 5}[b]
        R = 300
        cnt = count_reps(b, digs, L, R)
        ok = all(cnt.get(N, 0) == 1 for N in range(-R, R + 1) if N != 0)
        check("Problem 7.1.5 generalisation, even base %d with digits %d..%d: unique integer representation for 0 < |N| <= %d" % (b, -b // 2 + 1, b // 2, R), ok)


# ---------------------------------------------------------------------------
# (d) Prop 7.1.7 / Figure 7.2: reversed transducer for real addition in base 2
# ---------------------------------------------------------------------------

def lasso_value(u, v, base):
    x = F(0)
    for i, d in enumerate(u):
        x += F(d, base ** (i + 1))
    per = F(0)
    for i, d in enumerate(v):
        per += F(d, base ** (i + 1))
    return x + per / (base ** len(u)) / (1 - F(1, base ** len(v)))


def paths(B, states, u, v):
    n = len(u) + len(v)
    nxt = lambda p: p + 1 if p + 1 < n else len(u)
    lab = lambda p: (u + v)[p]
    nodes = [(s, p) for s in states for p in range(n)]
    succ = {}
    for (s, p) in nodes:
        succ[(s, p)] = [((a, (t, nxt(p)))) for (a, t) in B.get((s, lab(p)), []) if t in states]
    alive = set(nodes)
    changed = True
    while changed:
        changed = False
        for x in list(alive):
            if not any(y in alive for _, y in succ[x]):
                alive.discard(x)
                changed = True
    start = (0, 0)
    if start not in alive:
        return 0, None
    # uniqueness: every alive node reachable from start has one alive successor
    seen, stack, unique = {start}, [start], True
    while stack:
        x = stack.pop()
        al = [(a, y) for a, y in succ[x] if y in alive]
        if len(al) != 1:
            unique = False
        for _, y in al:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    if not unique:
        return 2, None
    out, x, visited = [], start, {}
    while x not in visited:
        visited[x] = len(out)
        a, y = [(a, y) for a, y in succ[x] if y in alive][0]
        out.append(a)
        x = y
    k = visited[x]
    return 1, (out[:k], out[k:])



def part_d():
    section("(d) Prop 7.1.7 / Figure 7.2: reversed carry transducer for real addition, base 2 (acow-ms pp. 207-208)")
    base, C = 2, [0, 1, 2]
    Q, E, _ = carry_transducer(base, C)
    # reverse: t -c/a-> s whenever s -c/a-> t in the Lemma transducer
    Bfull = {}
    for (s, c), (a, t) in E.items():
        Bfull.setdefault((t, c), []).append((a, s))
    fig = {(0, 0, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1), (1, 1, 0, 1), (1, 2, 1, 1), (1, 2, 0, 0)}
    B2 = {}
    for (t, c), lst in Bfull.items():
        for a, s in lst:
            if t in (0, 1) and s in (0, 1):
                B2.setdefault((t, c), []).append((a, s))
    got = {(t, c, a, s) for (t, c), lst in B2.items() for a, s in lst}
    check("Figure 7.2 = reversal of the Lemma 7.1.1 transducer restricted to carries {0, 1}", got == fig,
          "edges %s" % sorted(got))
    note("Lemma Q for C = {0,1,2}: %s; the figure keeps 0 and 1 (carries reachable from 0)" % Q)

    Bfull_states = tuple(Q)
    res = {}
    for label, B, sts in (("Figure 7.2 (carries {0,1})", B2, (0, 1)), ("full Lemma state set %s" % (Q,), Bfull, Bfull_states)):
        stats = {"in": 0, "unique": 0, "none": 0, "many": 0, "valbad": 0}
        ex_none, ex_many = [], []
        for lu in range(0, 5):
            for lv in range(1, 5):
                for u in itertools.product(C, repeat=lu):
                    for v in itertools.product(C, repeat=lv):
                        x = lasso_value(list(u), list(v), base)
                        if not (0 <= x <= 1):
                            continue
                        stats["in"] += 1
                        k, out = paths(B, sts, list(u), list(v))
                        if k == 0:
                            stats["none"] += 1
                            ex_none.append((u, v, x))
                        elif k == 2:
                            stats["many"] += 1
                            ex_many.append((u, v, x))
                        else:
                            stats["unique"] += 1
                            if lasso_value(out[0], out[1], base) != x:
                                stats["valbad"] += 1
        res[label] = (stats, ex_none, ex_many)
        note("%s: %s" % (label, stats))
        if ex_none:
            note("  no infinite path, e.g. %s; values of all such inputs: %s" % (["%s(%s)^w=%s" % ("".join(map(str, a)), "".join(map(str, b)), x) for a, b, x in ex_none[:4]], sorted({str(x) for _, _, x in ex_none})))
        if ex_many:
            note("  several infinite paths, e.g. %s" % ["%s(%s)^w=%s" % ("".join(map(str, a)), "".join(map(str, b)), x) for a, b, x in ex_many[:4]])
    st2, none2, many2 = res["Figure 7.2 (carries {0,1})"]
    stf, nonef, manyf = res["full Lemma state set %s" % (Q,)]
    if none2:
        refuted("Figure 7.2 (p. 208) realises non-normalised addition on [0,1]",
                "%d of %d inputs with value in [0,1] have no infinite path; all have value %s. Paths for them need the carry -1, which the figure omits "
                "(the figure keeps the carries accessible in the Lemma 7.1.1 transducer, but the reversed machine needs the co-accessible ones)" % (len(none2), st2["in"], sorted({str(x) for _, _, x in none2})))
        check("repair: with the full Lemma state set every input with value in [0,1] has an infinite path", stf["none"] == 0, str(stf))
        check("repair: Figure 7.2 as printed has a path for every input with value in [0,1)", all(x == 1 for _, _, x in none2))
    if many2 or manyf:
        refuted("Prop 7.1.7 proof (p. 208): 'B is unambiguous: a unique infinite path from 0 for each input'",
                "%d inputs (Figure 7.2) and %d (full state set) have several infinite paths, e.g. 0 1^omega: 0 -0/0-> 0 then the loop 1/1 at 0 outputs 0 1^omega, and "
                "0 -0/1-> 1 then the loop 1/0 at 1 outputs 1 0^omega. Every infinite path still outputs a word of the input's value (sum c_i beta^-i = sum a_i beta^-i - s_n beta^-n, "
                "s_n bounded), so composing with the improper-tail rewriting of the last step gives a function" % (len(many2), len(manyf)))
    check("every uniquely determined output has the input's value", st2["valbad"] == 0 and stf["valbad"] == 0)


# ---------------------------------------------------------------------------
# Exact arithmetic in Q(beta)
# ---------------------------------------------------------------------------

def ptrim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def pmul(a, b):
    if not a or not b:
        return []
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return ptrim(r)


def pdivmod(a, b):
    a = [F(x) for x in a]
    b = ptrim(b)
    q = [F(0)] * max(0, len(a) - len(b) + 1)
    while len(ptrim(a)) >= len(b):
        a = ptrim(a)
        k = len(a) - len(b)
        c = a[-1] / b[-1]
        q[k] = c
        for i, y in enumerate(b):
            a[i + k] -= c * y
        a = ptrim(a)
    return ptrim(q), ptrim(a)


def pgcd(a, b):
    a, b = ptrim(a), ptrim(b)
    while b:
        a, b = b, pdivmod(a, b)[1]
    return [x / a[-1] for x in a] if a else a


def peval_dec(p, x):
    r = Decimal(0)
    for c in reversed(p):
        r = r * x + Decimal(c.numerator) / Decimal(c.denominator)
    return r


def pderiv(p):
    return [i * p[i] for i in range(1, len(p))]


class Field:
    """Q(beta) for beta the real root > 1 near `approx` of the squarefree integer polynomial P
    (coefficients low degree first)."""

    def __init__(self, P, approx, name):
        self.P = [F(c) for c in P]
        self.d = len(P) - 1
        self.name = name
        g = pgcd(self.P, pderiv(self.P))
        assert len(g) == 1, "P must be squarefree"
        x = Decimal(approx)
        for _ in range(200):
            fx = peval_dec(self.P, x)
            dx = peval_dec(pderiv(self.P), x)
            x2 = x - fx / dx
            if abs(x2 - x) < Decimal(10) ** -125:
                x = x2
                break
            x = x2
        self.beta = x
        self.fbeta = float(x)
        self.one = self.elt([1])
        self.b = self.elt([0, 1])
        self.binv = self.inv(self.b)

    def elt(self, coeffs):
        return tuple(pdivmod([F(c) for c in coeffs], self.P)[1] + [F(0)] * 0)

    def norm(self, p):
        p = pdivmod(list(p), self.P)[1]
        return tuple(p)

    def add(self, x, y):
        n = max(len(x), len(y))
        return tuple(ptrim([(x[i] if i < len(x) else 0) + (y[i] if i < len(y) else 0) for i in range(n)]))

    def neg(self, x):
        return tuple(-c for c in x)

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, x, y):
        return self.norm(pmul(list(x), list(y)))

    def inv(self, x):
        # extended Euclid; requires gcd(x, P) = 1
        r0, r1 = list(self.P), list(x)
        s0, s1 = [], [F(1)]
        while ptrim(r1):
            q, r = pdivmod(r0, r1)
            r0, r1 = r1, r
            s0, s1 = s1, ptrim([a - b for a, b in itertools.zip_longest(s0, pmul(q, s1), fillvalue=F(0))])
        assert len(ptrim(r0)) == 1, "not invertible"
        return self.norm([c / r0[0] for c in s0])

    def dec(self, x):
        return peval_dec(list(x), self.beta)

    def flt(self, x):
        v = 0.0
        for c in reversed(x):
            v = v * self.fbeta + float(c)
        return v

    def is_zero(self, x):
        x = ptrim(list(x))
        if not x:
            return True
        g = pgcd(x, self.P)
        if len(g) == 1:
            return False
        h = pdivmod(self.P, g)[0]
        gv, hv = abs(peval_dec(g, self.beta)), abs(peval_dec(h, self.beta))
        assert (gv < Decimal(10) ** -90) != (hv < Decimal(10) ** -90), "ambiguous zero test"
        return gv < Decimal(10) ** -90

    def sign(self, x):
        f = self.flt(x)
        if abs(f) > 1e-6:
            return 1 if f > 0 else -1
        if self.is_zero(x):
            return 0
        v = self.dec(x)
        assert abs(v) > Decimal(10) ** -80, "sign too close to call"
        return 1 if v > 0 else -1

    def floor(self, x):
        k = int(self.flt(x) // 1)
        while self.sign(self.sub(x, self.elt([k]))) < 0:
            k -= 1
        while self.sign(self.sub(x, self.elt([k + 1]))) >= 0:
            k += 1
        return k


def greedy(Fd, x, n, detect=True):
    """beta-expansion of x in [0,1] by the greedy algorithm of p. 209: digits and,
    if a remainder repeats within n steps, (preperiod, period)."""
    digits, r, seen = [], x, {}
    for i in range(n):
        key = tuple(r)
        if detect and key in seen:
            return digits, (seen[key], i - seen[key])
        seen[key] = i
        y = Fd.mul(Fd.b, r)
        d = Fd.floor(y)
        digits.append(d)
        r = Fd.sub(y, Fd.elt([d]))
        if detect and not ptrim(list(r)):
            return digits, ("finite", i + 1)
    return digits, None


def value_lasso_field(Fd, u, v):
    """sum of u v^omega digits times beta^-i, as an element of Q(beta)."""
    x = Fd.elt([0])
    p = Fd.one
    for d in u:
        p = Fd.mul(p, Fd.binv)
        x = Fd.add(x, Fd.mul(Fd.elt([d]), p))
    if not v:
        return x
    per = Fd.elt([0])
    q = Fd.one
    for d in v:
        q = Fd.mul(q, Fd.binv)
        per = Fd.add(per, Fd.mul(Fd.elt([d]), q))
    denom = Fd.sub(Fd.one, q)
    return Fd.add(x, Fd.mul(Fd.mul(per, p), Fd.inv(denom)))


def roots(P):
    """all complex roots of integer polynomial P (low degree first), Durand-Kerner."""
    p = [complex(c) for c in P]
    n = len(p) - 1
    lead = p[-1]
    p = [c / lead for c in p]
    z = [(0.4 + 0.9j) ** k for k in range(n)]
    for _ in range(2000):
        nz = []
        for i in range(n):
            num = sum(p[k] * z[i] ** k for k in range(n + 1))
            den = 1
            for j in range(n):
                if j != i:
                    den *= (z[i] - z[j])
            nz.append(z[i] - num / den)
        z = nz
    return z


# ---------------------------------------------------------------------------
# (e) Sec. 7.2
# ---------------------------------------------------------------------------

def lex_lt(s, t, L):
    for i in range(L):
        a = s[i] if i < len(s) else 0
        b = t[i] if i < len(t) else 0
        if a != b:
            return a < b
    return False


def seq(prefix, period, L):
    out = list(prefix)
    while len(out) < L:
        out += list(period) if period else [0]
    return out[:L]


def parry_ok(prefix, period):
    """sigma^n(s) < s for all n >= 1, for s = prefix period^omega (period empty: s = prefix 0^omega)."""
    L = 3 * (len(prefix) + len(period)) + 6
    s = seq(prefix, period, 2 * L)
    for n in range(1, len(prefix) + max(1, len(period)) + 1):
        if not lex_lt(s[n:n + L], s[:L], L):
            return False
    return True


def K_poly(prefix, period):
    """Prop 7.2.21 Claim 2 / Problem 7.3.1: X^(N+p) - sum t_i X^(N+p-i) - X^N + sum_{i<=N} t_i X^(N-i);
    finite case X^m - sum t_i X^(m-i).  Low degree first."""
    if not period:
        m = len(prefix)
        P = [0] * (m + 1)
        P[m] = 1
        for i, t in enumerate(prefix, 1):
            P[m - i] -= t
        return P
    N, p = len(prefix), len(period)
    t = list(prefix) + list(period)
    P = [0] * (N + p + 1)
    P[N + p] += 1
    for i in range(1, N + p + 1):
        P[N + p - i] -= t[i - 1]
    P[N] -= 1
    for i in range(1, N + 1):
        P[N - i] += t[i - 1]
    return P


def beta_from_d1(prefix, period):
    """real beta > 1 with sum s_i beta^-i = 1, by bisection (Cor 7.2.10)."""
    s = seq(prefix, period, 400)

    def f(b):
        return sum(si * b ** -(i + 1) for i, si in enumerate(s) if si) - 1
    lo, hi = 1.0000001, float(s[0] + 1) + 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def squarefree_part(P):
    Pf = [F(c) for c in P]
    g = pgcd(Pf, pderiv(Pf))
    if len(g) == 1:
        return P
    q = pdivmod(Pf, g)[0]
    den = 1
    for c in q:
        den = den * c.denominator // gcd(den, c.denominator)
    q = [int(c * den) for c in q]
    if q[-1] < 0:
        q = [-c for c in q]
    return q


def automaton(prefix, period):
    """A_beta of Theorem 7.2.13 (p. 214): states 1..N+p, edge t_i from q_i to q_(i+1),
    t_(N+p) from q_(N+p) to q_(N+1), digits 0..t_i - 1 from q_i to q_1; finite case p = 0, all from q_m to q_1."""
    t = list(prefix) + list(period)
    n = len(t)
    N = len(prefix)
    delta = {}
    for i in range(1, n + 1):
        ti = t[i - 1]
        for a in range(ti):
            delta.setdefault((i, a), set()).add(1)
        if i < n:
            delta.setdefault((i, ti), set()).add(i + 1)
        elif period:
            delta.setdefault((i, ti), set()).add(N + 1)
    return n, delta


def accepts(n, delta, w):
    cur = {1}
    for a in w:
        nxt = set()
        for q in cur:
            nxt |= delta.get((q, a), set())
        cur = nxt
        if not cur:
            return False
    return True


def minimal_size(n, delta, alphabet):
    det = all(len(v) == 1 for v in delta.values())
    states = list(range(1, n + 1)) + [0]
    tr = {}
    for q in states:
        for a in alphabet:
            v = delta.get((q, a), set()) if q else set()
            tr[(q, a)] = next(iter(v)) if v else 0
    part = {q: (1 if q else 0) for q in states}
    while True:
        sig = {q: (part[q],) + tuple(part[tr[(q, a)]] for a in alphabet) for q in states}
        ids = {}
        newp = {q: ids.setdefault(sig[q], len(ids)) for q in states}
        if len(set(newp.values())) == len(set(part.values())):
            break
        part = newp
    reach, stack = {1}, [1]
    while stack:
        q = stack.pop()
        for a in alphabet:
            r = tr[(q, a)]
            if r and r not in reach:
                reach.add(r)
                stack.append(r)
    return det, len({part[q] for q in reach})


def charpoly(M):
    """Faddeev-LeVerrier, exact; returns coefficients low degree first of det(XI - M)."""
    n = len(M)
    I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    Mk = [[F(0)] * n for _ in range(n)]
    c = [F(0)] * (n + 1)
    c[n] = F(1)
    for k in range(1, n + 1):
        Mk = [[sum(M[i][l] * Mk[l][j] for l in range(n)) + c[n - k + 1] * I[i][j] for j in range(n)] for i in range(n)]
        AM = [[sum(M[i][l] * Mk[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        c[n - k] = -sum(AM[i][i] for i in range(n)) / k
    return [int(x) for x in c]


def matpow_pos(M, e):
    n = len(M)
    R = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(e):
        R = [[sum(R[i][l] * M[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
    return R


def part_e():
    section("(e) Sec. 7.2 beta-expansions (acow-ms pp. 208-218)")
    # Example 7.2.1 and continuation
    G = Field([-1, -1, 1], 1.618, "golden")
    x = G.elt([4, -2])  # 3 - sqrt5 = 4 - 2*phi
    dig, per = greedy(G, x, 30)
    check("Example 7.2.1: d_phi(3 - sqrt5) = 1001 (finite, then 0^omega)", dig == [1, 0, 0, 1] and per == ("finite", 4), str(dig))
    for u, v, lab in (([0, 1, 1, 1], [], "0111"), ([1, 0, 0], [0, 1], "100(01)^omega")):
        check("Example 7.2.1 (cont., p. 210): %s is another phi-representation of 3 - sqrt5" % lab,
              G.is_zero(G.sub(value_lasso_field(G, u, v), x)))
    # Example 7.2.6
    d1, per = greedy(G, G.one, 20)
    check("Example 7.2.6(1): d_phi(1) = 11", d1 == [1, 1] and per == ("finite", 2))
    G2 = Field([1, -3, 1], 2.618, "phi^2")
    d1, per = greedy(G2, G2.one, 20)
    check("Example 7.2.6(2) / 7.2.14: d(1) = 2 1^omega for (3+sqrt5)/2", d1[:2] == [2, 1] and per == (1, 1), "%s %s" % (d1, per))
    r, dig = F(1), []
    for _ in range(40):
        r *= F(3, 2)
        d = r.numerator // r.denominator
        dig.append(d)
        r -= d
    note("Example 7.2.6(3): d_{3/2}(1) first 40 digits: %s" % "".join(map(str, dig)))
    check("Example 7.2.6(3): d_{3/2}(1) begins 101000001", dig[:9] == [1, 0, 1, 0, 0, 0, 0, 0, 1])
    # Remark 7.2.5 and Lemma 7.2.2 / Props 7.2.3-7.2.4 on random x in Q(beta)
    fields = [G, G2, Field([-1, -1, -1, 1], 1.839, "tribonacci"), Field([-1, -1, 0, 1], 1.3247, "smallest Pisot X^3-X-1")]
    ok22 = ok23 = ok24 = True
    for Fd in fields:
        xs = []
        while len(xs) < 40:
            c = [random.randint(-6, 6) for _ in range(Fd.d)]
            q = random.randint(1, 9)
            xx = Fd.elt([F(ci, q) for ci in c])
            if 0 <= Fd.flt(xx) < 1 and Fd.sign(xx) >= 0 and Fd.sign(Fd.sub(xx, Fd.one)) < 0:
                xs.append(xx)
        exps = []
        for xx in xs:
            dig, _ = greedy(Fd, xx, 14, detect=False)
            exps.append((Fd.flt(xx), dig))
            # Lemma 7.2.2 truncated: each tail x_i beta^-1 + ... + x_14 beta^-(15-i) < 1
            tail = Fd.elt([0])
            for d in reversed(dig):
                tail = Fd.mul(Fd.add(tail, Fd.elt([d])), Fd.binv)
                if Fd.sign(Fd.sub(tail, Fd.one)) >= 0:
                    ok22 = False
            # Prop 7.2.3: any other representation sharing a prefix and then a larger digit overshoots
            for k in range(min(6, len(dig))):
                pre = dig[:k] + [dig[k] + 1]
                val = value_lasso_field(Fd, pre, [])
                if Fd.sign(Fd.sub(val, xx)) <= 0:
                    ok23 = False
        exps.sort()
        for (a, da), (b, db) in zip(exps, exps[1:]):
            if a < b and not (da <= db):
                ok24 = False
    check("Lemma 7.2.2 (necessity, truncated to 14 digits) on 160 random x in Q(beta) for 4 Pisot bases", ok22)
    check("Prop 7.2.3: greedy digits are maximal (bumping any of the first 6 digits overshoots x)", ok23)
    check("Prop 7.2.4: x < y implies d(x) <= d(y) lexicographically (14-digit prefixes)", ok24)

    # Family of Parry numbers: Cor 7.2.10, Theorems 7.2.9 / 7.2.13 / 7.2.15, Props 7.2.11 / 7.2.12 / 7.2.21
    family = []
    for m in range(1, 5):
        for t in itertools.product(range(4), repeat=m):
            if t[0] == 0 or t[-1] == 0 or t == (1,):
                continue
            if any(ti > t[0] for ti in t):
                continue
            family.append((t, ()))
    for N in range(0, 3):
        for p in range(1, 3):
            for t in itertools.product(range(3), repeat=N + p):
                if t[0] == 0 or all(x == 0 for x in t[N:]) or any(ti > t[0] for ti in t):
                    continue
                pre, per_ = t[:N], t[N:]
                # minimality of (N, p)
                if p == 2 and per_[0] == per_[1]:
                    continue
                if N >= 1 and pre[-1] == per_[-1]:
                    continue
                family.append((pre, per_))
    parry = [(a, b) for a, b in family if parry_ok(a, b)]
    nonparry = [(a, b) for a, b in family if not parry_ok(a, b)]
    note("sequences meeting Cor 7.2.10's hypotheses: %d; with sigma^n(s) < s for all n: %d" % (len(family), len(parry)))
    ok_cor = True
    ok_int = True
    detail = []
    fields_parry = []
    for pre, per_ in family:
        bf = beta_from_d1(pre, per_)
        s1 = (list(pre) + list(per_))[0]
        if not (s1 - 1e-9 <= bf <= s1 + 1 + 1e-9):
            ok_int = False
        if not per_ and len(pre) == 1:
            # integer base beta = t1 + 1? no: d(1) = t1 means beta = t1 (integer)
            pass
        P = squarefree_part(K_poly(pre, per_))
        try:
            Fd = Field(P, bf, str((pre, per_)))
        except AssertionError:
            detail.append(str((pre, per_)))
            continue
        L = len(pre) + 2 * len(per_) + 4
        dig, info = greedy(Fd, Fd.one, L, detect=False)
        s = seq(pre, per_, L)
        is_d1 = dig == s
        if is_d1 != parry_ok(pre, per_):
            ok_cor = False
            detail.append("%s: greedy %s" % ((pre, per_), dig))
        if is_d1:
            fields_parry.append((pre, per_, Fd))
    check("Cor 7.2.10: s1 <= beta <= s1 + 1 for every sequence in the family", ok_int)
    check("Cor 7.2.10: s = d_beta(1) exactly when sigma^n(s) < s for all n >= 1 (greedy, exact arithmetic)", ok_cor, "; ".join(detail[:5]))

    ok_three = True
    ok_min = True
    nonmin = []
    ok_code = True
    ok_pn = True
    ok_X = True
    ok_wk = True
    ok_K = True
    ok_prim = True
    claim1_fail = []
    tested_words = 0
    three_bad = []
    pn_printed_bad = []
    for pre, per_, Fd in fields_parry:
        t = list(pre) + list(per_)
        alphabet = list(range(t[0] + 1))
        n, delta = automaton(pre, per_)
        if per_:
            dstar_pre, dstar_per = pre, per_
        else:
            dstar_pre, dstar_per = (), tuple(t[:-1]) + (t[-1] - 1,)
        Lw = 7 if len(alphabet) <= 3 else 6
        counts = {}
        for ln in range(0, Lw + 1):
            cnt = 0
            for w in itertools.product(alphabet, repeat=ln):
                # O1: greedy/Lemma 7.2.2: w 0^omega in D_beta iff all tails < 1
                tail = Fd.elt([0])
                o1 = True
                for d in reversed(w):
                    tail = Fd.mul(Fd.add(tail, Fd.elt([d])), Fd.binv)
                    if Fd.sign(Fd.sub(tail, Fd.one)) >= 0:
                        o1 = False
                        break
                # O2: Theorem 7.2.9: sigma^p(w 0^omega) < d*(1) for all p
                Lc = ln + len(dstar_pre) + 2 * len(dstar_per) + 2
                ds = seq(dstar_pre, dstar_per, Lc)
                o2 = all(lex_lt(list(w[p:]), ds, Lc) for p in range(ln + 1))
                o3 = accepts(n, delta, w)
                tested_words += 1
                if not (o1 == o2 == o3):
                    ok_three = False
                    if len(three_bad) < 6:
                        three_bad.append((pre, per_, w, o1, o2, o3))
                cnt += o3
            counts[ln] = cnt
        det, msize = minimal_size(n, delta, alphabet)
        if not det:
            ok_min = False
        if msize != n:
            nonmin.append((pre, per_, n, msize))
        # Prop 7.2.11/7.2.12: |Y cap A^k| = t_k; gamma_k = sum t_j gamma_(k-j); p_k = gamma_0 + ... + gamma_k
        tt = seq(pre, per_, 60) if per_ else list(pre) + [0] * 60
        gam = [1]
        for k in range(1, 40):
            gam.append(sum(tt[j - 1] * gam[k - j] for j in range(1, k + 1)))
        # p_k by DP on the automaton
        vec = {1: 1}
        pk = [1]
        for k in range(1, 40):
            nv = {}
            for q, c in vec.items():
                for a in alphabet:
                    for r in delta.get((q, a), ()):
                        nv[r] = nv.get(r, 0) + c
            vec = nv
            pk.append(sum(vec.values()))
        for k in range(Lw + 1):
            if pk[k] != counts[k]:
                ok_pn = False
        for k in range(40):
            if per_:
                if pk[k] != sum(gam[:k + 1]):
                    ok_code = False
            else:
                m = len(pre)
                if pk[k] != sum(gam[max(0, k - m + 1):k + 1]):
                    ok_code = False
                if pk[k] != sum(gam[:k + 1]) and len(pn_printed_bad) < 3 and k == 3:
                    pn_printed_bad.append((pre, k, pk[k], sum(gam[:k + 1])))
        # Theorem 7.2.15: minimal forbidden words
        mf = []
        for ln in range(1, Lw + 1):
            for w in itertools.product(alphabet, repeat=ln):
                if not accepts(n, delta, w) and accepts(n, delta, w[1:]) and accepts(n, delta, w[:-1]):
                    mf.append(w)
        if not per_:
            m = len(t)
            def inZ(u):
                i = len(u)
                if 1 <= i <= m - 1 and list(u) > t[:i]:
                    return True
                if i == m and list(u) >= t:
                    return True
                return False
            if not all(inZ(u) for u in mf):
                ok_X = False
                claim = [u for u in mf if not inZ(u)]
                note("Theorem 7.2.15: minimal forbidden words outside Z for d(1)=%s: %s" % (t, claim[:4]))
        else:
            lens = sorted({len(u) for u in mf})
            # X(S) infinite: minimal forbidden words keep appearing
            if Lw not in lens and Lw - 1 not in lens:
                ok_wk = False
        # Prop 7.2.21
        sz = len(t)
        M = [[0] * sz for _ in range(sz)]
        for (q, a), rs in delta.items():
            for r in rs:
                M[q - 1][r - 1] += 1
        cp = charpoly([[F(x) for x in row] for row in M])
        if cp != K_poly(pre, per_):
            ok_K = False
        Pw = matpow_pos(M, sz)
        if not all(x > 0 for row in Pw for x in row):
            claim1_fail.append((pre, per_))
            # primitivity itself: some power positive
            e, R, prim = sz, Pw, False
            for e in range(sz, (sz - 1) ** 2 + 2):
                R = matpow_pos(M, e)
                if all(x > 0 for row in R for x in row):
                    prim = True
                    break
            if not prim:
                ok_prim = False
    check("Theorems 7.2.9 and 7.2.13: greedy (Lemma 7.2.2) = Parry lexicographic test = automaton A_beta on all %d words tested, %d Parry numbers" % (tested_words, len(fields_parry)), ok_three, str(three_bad))
    check("Theorem 7.2.13: A_beta is deterministic", ok_min)
    if nonmin:
        refuted("Theorem 7.2.13 proof (p. 214) describes A_beta as the minimal automaton of F(D_beta) by right congruence classes",
                "%d of %d Parry numbers give a non-minimal A_beta, e.g. %s" % (len(nonmin), len(fields_parry),
                                                                               "; ".join("d(1)=%s%s: %d states, minimal %d" % (a, ("(%s)^w" % (b,)) if b else "", c, d) for a, b, c, d in nonmin[:4])))
    else:
        check("Theorem 7.2.13: A_beta is minimal for every Parry number tested", True)
    check("Prop 7.2.11/7.2.12 (repaired for finite d(1)): p_n = gamma_n + ... + gamma_0 (d(1) infinite), p_n = gamma_n + ... + gamma_(n-m+1) (d(1) = t_1..t_m), n < 40", ok_code)
    if pn_printed_bad:
        refuted("Prop 7.2.12 proof (p. 214): p_n = gamma_n + ... + gamma_0 for every beta",
                "fails when d(1) = t_1..t_m is finite: the words t_1..t_i with i >= m are not factors of S_beta, so only i < m occurs; e.g. %s "
                "(d(1), n, p_n, printed sum). The radius of convergence, hence the entropy log beta, is unchanged" % pn_printed_bad)
    check("Prop 7.2.12: automaton factor counts equal brute force counts (n <= 7)", ok_pn)
    check("Theorem 7.2.15: for finite d(1), every minimal forbidden word (length <= 7) lies in the set Z", ok_X)
    check("Theorem 7.2.15: for infinite eventually periodic d(1), minimal forbidden words occur at the largest tested lengths", ok_wk)
    check("Prop 7.2.21 Claim 2 / Problem 7.3.1: det(XI - M_beta) = K(X) for every Parry number tested", ok_K)
    check("Prop 7.2.21 Claim 1 conclusion: M_beta primitive", ok_prim)
    if claim1_fail:
        refuted("Prop 7.2.21 Claim 1 (p. 218): M^(N+p) > 0 (finite case: M^m > 0)",
                "fails for %d of %d Parry numbers (%d with finite d(1), %d with infinite d(1); first of each: %s, %s); the matrix is still primitive (a self-loop at q_1 since t_1 >= 1 and strong connectivity), "
                "so the Perron conclusion stands with exponent at most (N+p-1)^2 + 1 (Wielandt)" % (len(claim1_fail), len(fields_parry), sum(1 for a, b in claim1_fail if not b), sum(1 for a, b in claim1_fail if b),
                 next(((a, b) for a, b in claim1_fail if not b), None), next(((a, b) for a, b in claim1_fail if b), None)))
    else:
        check("Prop 7.2.21 Claim 1: M^(N+p) > 0", True)
    # The explicit witness d(1) = 1001
    n, delta = automaton((1, 0, 0, 1), ())
    M = [[0] * 4 for _ in range(4)]
    for (q, a), rs in delta.items():
        for r in rs:
            M[q - 1][r - 1] += 1
    P4 = matpow_pos(M, 4)
    note("d(1) = 1001 (beta root of X^4 - X^3 - 1 ~ %.6f): companion matrix^4 = %s" % (beta_from_d1((1, 0, 0, 1), ()), P4))

    # entropy: growth p_(n+1)/p_n -> beta for a few
    for pre, per_, Fd in fields_parry[:3] + fields_parry[-3:]:
        n, delta = automaton(pre, per_)
        alphabet = list(range((list(pre) + list(per_))[0] + 1))
        vec, pk = {1: 1}, [1]
        for k in range(1, 300):
            nv = {}
            for q, c in vec.items():
                for a in alphabet:
                    for r in delta.get((q, a), ()):
                        nv[r] = nv.get(r, 0) + c
            vec = nv
            pk.append(sum(vec.values()))
        note("Prop 7.2.12: d(1)=%s|%s: p_300/p_299 = %.10f, beta = %.10f" % (pre, per_, pk[299] / pk[298], Fd.fbeta))

    # Prop 7.2.19: Pisot => Q(beta) cap [0,1] eventually periodic
    worst = {}
    allper = True
    for Fd in fields:
        mx = 0
        for _ in range(60):
            c = [random.randint(-20, 20) for _ in range(Fd.d)]
            q = random.randint(1, 30)
            xx = Fd.elt([F(ci, q) for ci in c])
            if not (Fd.sign(xx) >= 0 and Fd.sign(Fd.sub(xx, Fd.one)) < 0):
                continue
            dig, info = greedy(Fd, xx, 6000)
            if info is None:
                allper = False
            else:
                mx = max(mx, (info[0] if info[0] != "finite" else 0) + info[1])
        worst[Fd.name] = mx
    check("Prop 7.2.19: random x in Q(beta) cap [0,1) have eventually periodic expansions (4 Pisot bases)", allper, str(worst))
    # Salem example (Boyd: degree 4 Salem numbers are beta-numbers)
    S = Field([1, -1, -1, -1, 1], 1.722, "Salem X^4-X^3-X^2-X+1")
    dig, info = greedy(S, S.one, 200)
    rts = sorted(abs(r) for r in roots([1, -1, -1, -1, 1]))
    note("Salem X^4-X^3-X^2-X+1 (beta ~ %.6f, conjugate moduli %s): d(1) = %s, period info %s" % (S.fbeta, ["%.4f" % r for r in rts], "".join(map(str, dig)), info))
    # Examples 7.2.17 / 7.2.22, Remark 7.2.23
    r1 = roots([-3, 0, -2, -3, 1])
    note("Example 7.2.22 roots of X^4-3X^3-2X^2-3: %s" % ["%.4f%+.4fi" % (z.real, z.imag) for z in r1])
    E22 = Field([-3, 0, -2, -3, 1], 3.616, "Ex 7.2.22")
    dig, info = greedy(E22, E22.one, 20)
    realconj = [z.real for z in r1 if abs(z.imag) < 1e-9 and abs(z.real - E22.fbeta) > 1e-6]
    check("Example 7.2.22: d(1) = 3203 for beta ~ 3.616", dig == [3, 2, 0, 3] and info == ("finite", 4), "%s %s" % (dig, info))
    check("Example 7.2.22: real conjugate ~ -1.096 (as on the p. 218 render; the text layer drops the minus sign)", len(realconj) == 1 and abs(realconj[0] + 1.0968) < 1e-3, str(realconj))
    mods = sorted(abs(z) for z in r1)
    check("Example 7.2.22: Perron (other conjugates < beta), not Pisot (a conjugate of modulus > 1)", mods[-2] < mods[-1] and mods[-2] > 1)
    P5 = Field([5, -5, 1], 3.618, "(5+sqrt5)/2")
    dig, info = greedy(P5, P5.one, 120)
    check("Remark 7.2.23: (5+sqrt5)/2 (real conjugate 1.382 > 1): no period in the first 120 digits of d(1)", info is None, "".join(map(str, dig[:40])))


# ---------------------------------------------------------------------------
# (f) Sec. 7.4: Gaussian integers
# ---------------------------------------------------------------------------

def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def gadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def gdiv_exact(x, b):
    N = b[0] ** 2 + b[1] ** 2
    num = gmul(x, (b[0], -b[1]))
    if num[0] % N or num[1] % N:
        return None
    return (num[0] // N, num[1] // N)


def is_crs(A, b):
    N = b[0] ** 2 + b[1] ** 2
    if len(A) != N:
        return False
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            if gdiv_exact(gsub(A[i], A[j]), b) is not None:
                return False
    return True


def gauss_rep(z, b, A, limit=400):
    """integer representation by the division algorithm, or None (cycle / no digit)."""
    digits, seen = [], set()
    while z != (0, 0):
        if z in seen or len(digits) > limit:
            return None
        seen.add(z)
        ds = [d for d in A if gdiv_exact(gsub(z, d), b) is not None]
        if len(ds) != 1:
            return None
        d = ds[0]
        digits.append(d)
        z = gdiv_exact(gsub(z, d), b)
    return digits[::-1]


def gval(w, b):
    v = (0, 0)
    for d in w:
        v = gadd(gmul(v, b), d)
    return v


def part_f():
    section("(f) Sec. 7.4 complex bases (acow-ms pp. 226-231)")
    ok = True
    cnt = 0
    for a in range(-10, 11):
        for b in range(-10, 11):
            N = a * a + b * b
            if N == 0 or N > 100:
                continue
            dlt = gcd(abs(a), abs(b))
            R = [(p, q) for p in range(N // dlt) for q in range(dlt)]
            cnt += 1
            if not is_crs(R, (a, b)):
                ok = False
    check("Theorem 7.4.1: {p + iq : 0 <= p < N/delta, 0 <= q < delta} is a complete residue system mod a+bi, all %d moduli of norm <= 100" % cnt, ok)

    systems = []
    for a in range(-5, 6):
        for b in range(-5, 6):
            N = a * a + b * b
            if N < 2:
                continue
            A = [(d, 0) for d in range(N)]
            crs = is_crs(A, (a, b))
            allrep = crs and all(gauss_rep((x, y), (a, b), A) is not None for x in range(-30, 31) for y in range(-30, 31))
            if allrep:
                systems.append((a, b))
    expect = sorted([(-n, s) for n in range(1, 6) for s in (1, -1)])
    check("Theorem 7.4.3: among a+bi with |a|,|b| <= 5, ({0..N-1}) represents every z in the box |Re|,|Im| <= 30 exactly for -n +/- i", sorted(systems) == expect, str(sorted(systems)))
    ok_id = True
    for n in range(1, 21):
        b = (-n, 1)
        b2, b3 = gmul(b, b), gmul(gmul(b, b), b)
        lhs = gadd(gadd(b2, (2 * n * b[0], 2 * n * b[1])), (n * n + 1, 0))
        rhs = gadd(gadd(b3, ((2 * n - 1) * b2[0], (2 * n - 1) * b2[1])), ((n - 1) ** 2 * b[0], (n - 1) ** 2 * b[1]))
        if lhs != (0, 0) or rhs != (n * n + 1, 0):
            ok_id = False
        if gauss_rep((n * n + 1, 0), b, [(d, 0) for d in range(n * n + 1)]) != [(1, 0), (2 * n - 1, 0), ((n - 1) ** 2, 0), (0, 0)]:
            ok_id = False
    check("Theorem 7.4.3 proof identities: beta^2 + 2n beta + n^2 + 1 = 0 and <n^2+1> = 1 (2n-1) (n-1)^2 0 for beta = -n+i, n <= 20", ok_id)
    # a > 0 obstruction: z = (1-a) + ib has no representation (coprime a, b)
    ok_ob = True
    for a in range(1, 6):
        for b in range(-5, 6):
            if gcd(a, abs(b)) != 1 or a * a + b * b < 2:
                continue
            A = [(d, 0) for d in range(a * a + b * b)]
            if gauss_rep((1 - a, b), (a, b), A) is not None:
                ok_ob = False
    check("Theorem 7.4.3 proof: for a > 0, (a,b) coprime, z = (1-a) + ib has no representation (division algorithm)", ok_ob)
    # Im-divisibility argument covers a = 0 too
    note("Theorem 7.4.3 proof, case a = 0, |b| >= 2: the a < 0 argument (Im beta = b divides Im of every integer representation) applies verbatim; no appeal to Problem 7.4.2 is needed")

    # Prop 7.4.2: uniqueness <-> CRS (given representability): for -n+i, count reps by brute force
    for n in (1, 2):
        b = (-n, 1)
        A = [(d, 0) for d in range(n * n + 1)]
        L = 10 if n == 1 else 5
        cnt = {}
        for ln in range(1, L + 1):
            for w in itertools.product(A, repeat=ln):
                if w[0] == (0, 0):
                    continue
                v = gval(w, b)
                cnt[v] = cnt.get(v, 0) + 1
        dup = [v for v, c in cnt.items() if c > 1]
        check("Prop 7.4.2: base -%d+i, all nonzero-leading words of length <= %d: no Gaussian integer has two representations" % (n, L), not dup)

    # Prop 7.4.6: normalisation transducer in base -n+i
    for n in (1, 2, 3):
        b = (-n, 1)
        A = [(d, 0) for d in range(n * n + 1)]
        C = [(d, 0) for d in range(2 * n * n + 1)]
        m2 = max((c[0] - a[0]) ** 2 + (c[1] - a[1]) ** 2 for c in C for a in A)
        absb = Decimal(n * n + 1).sqrt()
        gamma = Decimal(m2).sqrt() / (absb - 1)
        g = int(gamma) + 1
        Q = [(x, y) for x in range(-g, g + 1) for y in range(-g, g + 1) if Decimal(x * x + y * y).sqrt() < gamma]
        Qs = set(Q)
        E, okb = {}, True
        for s in Q:
            for c in C:
                t = gadd(s, c)
                ds = [d for d in A if gdiv_exact(gsub(t, d), b) is not None]
                assert len(ds) == 1
                s2 = gdiv_exact(gsub(t, ds[0]), b)
                if s2 not in Qs:
                    okb = False
                E[(s, c)] = (ds[0], s2)
        reach, st = {(0, 0)}, [(0, 0)]
        while st:
            s = st.pop()
            for c in C:
                s2 = E[(s, c)][1]
                if s2 not in reach:
                    reach.add(s2)
                    st.append(s2)
        okv, lead, tot = True, 0, 0
        for _ in range(3000):
            ln = random.randint(1, 9)
            w = [random.choice(C) for _ in range(ln)]
            if w[0] == (0, 0):
                w[0] = (1, 0)
            s, outs = (0, 0), []
            for c in reversed(w):
                a, s = E[(s, c)]
                outs.append(a)
            v = gauss_rep(s, b, A) + outs[::-1]
            tot += 1
            if gval(v, b) != gval(w, b):
                okv = False
            if v and v[0] == (0, 0):
                lead += 1
        check("Prop 7.4.6: base -%d+i, C = {0..2n^2}: |Q| = %d (gamma = %.3f), %d reachable; carries stay in Q; value preserved on 3000 random words" % (n, len(Q), float(gamma), len(reach)), okb and okv)
        if lead:
            refuted("Prop 7.4.6 (p. 230): the transducer output omega(s) a_k...a_0 on C* minus 0C* is the normal representation",
                    "base -%d+i: %d of %d random inputs without leading zero produce an output with leading zeros (smallest: the word 1 2 2 in base -1+i has value beta^2 + 2 beta + 2 = 0 and is output as 000); "
                    "carries in Z[i] can cancel a nonzero top digit (unlike Prop 7.1.3, where C >= 0 keeps carries >= 0). "
                    "The function realised is a right subsequential map to some representation; the normal form needs a left sequential zero-stripping stage as in Prop 7.1.4" % (n, lead, tot))
        else:
            check("Prop 7.4.6: no leading zeros produced (base -%d+i)" % n, True)

    # Prop 7.4.6 as stated: normalisation on C* minus 0C* is not right subsequential in base -1+i
    b = (-1, 1)
    A = [(0, 0), (1, 0)]
    ok = True
    lens = []
    for k in range(0, 31):
        u = [(1, 0), (2, 0), (2, 0)] + [(0, 0)] * k + [(1, 0)]
        v = [(1, 0), (2, 0), (1, 0)] + [(0, 0)] * k + [(1, 0)]
        nu, nv = gauss_rep(gval(u, b), b, A), gauss_rep(gval(v, b), b, A)
        lens.append(len(nv))
        if nu != [(1, 0)] or len(nv) < k:
            ok = False
    check("Prop 7.4.6 obstruction, base -1+i, C = {0,1,2}: u_k = 1 2 2 0^k 1 normalises to 1, v_k = 1 2 1 0^k 1 to a word of length >= k (k <= 30); "
          "u_k, v_k share a suffix of length k+1, so normalisation has unbounded variation and is not right subsequential", ok, "lengths of <v_k>: %s" % lens[:12])

    # Problem 7.4.1
    D9 = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)]
    ok = is_crs(D9, (3, 0)) and all(gauss_rep((x, y), (3, 0), D9) is not None for x in range(-40, 41) for y in range(-40, 41))
    check("Problem 7.4.1(1): base 3, digits {-1,0,1}+i{-1,0,1}: complete residue system and every z in |Re|,|Im| <= 40 represented (hence uniquely)", ok)
    cnt = {}
    for ln in range(1, 5):
        for w in itertools.product(D9, repeat=ln):
            if w[0] == (0, 0):
                continue
            v = gval(w, (2, 0))
            cnt[v] = cnt.get(v, 0) + 1
    ex = sorted(v for v, c in cnt.items() if c > 1 and abs(v[0]) + abs(v[1]) <= 1)
    check("Problem 7.4.1(2): base 2 with the same digits: representations not unique (1 = <1> = <1,-1> since 2 - 1 = 1)", bool(ex), "values with >1 representation of length <= 4, small: %s" % ex[:6])
    # Problem 7.4.2: base +-bi, digits 0..b^2-1, form d_k..d_0 . d_-1
    for b in (2, 3):
        for sgn in (1, -1):
            beta = (0, sgn * b)
            A = [(d, 0) for d in range(b * b)]
            okr, uniq = True, True
            for x in range(-25, 26):
                for y in range(-25, 26):
                    w = gmul(beta, (x, y))
                    # digit forced: b | Im w along the way and d = Re w mod b^2 (see note below)
                    seen, ww, digs = set(), w, []
                    while ww != (0, 0):
                        if ww in seen or ww[1] % b:
                            okr = False
                            break
                        seen.add(ww)
                        d = ww[0] % (b * b)
                        nxt = gdiv_exact(gsub(ww, (d, 0)), beta)
                        if nxt is None:
                            okr = False
                            break
                        digs.append((d, 0))
                        ww = nxt
                    if okr and gval(digs[::-1], beta) != w:
                        okr = False
            # uniqueness by brute force: words d_k..d_0 d_-1 -> value beta * z
            cnt = {}
            L = 7 if b == 2 else 5
            for ln in range(1, L + 1):
                for wd in itertools.product(A, repeat=ln):
                    if wd[0] == (0, 0) and ln > 1:
                        continue
                    v = gval(wd, beta)
                    q = gdiv_exact(v, beta)
                    if q is not None:
                        cnt[v] = cnt.get(v, 0) + 1
            dups = [v for v, c in cnt.items() if c > 1]
            check("Problem 7.4.2: base %+di, digits 0..%d: every Gaussian z (|Re|,|Im| <= 25) has a representation d_k..d_0.d_-1; no duplicate among words of length <= %d" % (sgn * b, b * b - 1, L), okr and not dups)
    note("Problem 7.4.2: {0..b^2-1} is not a complete residue system mod bi (Theorem 7.4.1 with delta = b); integer representations only reach {w : b | Im w}, and there the digit is forced (d = Re w mod b^2), which gives existence and uniqueness of d_k..d_0.d_-1")

    # Problem 7.4.6(1) and (5): quadratic bases X^2 + p1 X + p0
    bad, rows = [], 0
    for p0 in list(range(-12, -1)) + list(range(2, 13)):
        for p1 in range(-6, 15):
            disc = p1 * p1 - 4 * p0
            if disc >= 0 and isqrt(disc) ** 2 == disc:
                continue
            rows += 1
            N = abs(p0)

            def step(z):
                x, y = z
                d = x % N
                v = -(x - d) // p0
                u = y + p1 * v
                return d, (u, v)

            allrep = True
            for x in range(-20, 21):
                for y in range(-20, 21):
                    z, seen = (x, y), set()
                    while z != (0, 0):
                        if z in seen or len(seen) > 2000:
                            allrep = False
                            break
                        seen.add(z)
                        _, z = step(z)
                    if not allrep:
                        break
                if not allrep:
                    break
            crit = p0 >= 2 and -1 <= p1 <= p0
            if allrep != crit:
                bad.append((p1, p0, allrep))
    check("Problem 7.4.6(5): for %d irreducible X^2 + p1 X + p0 (2 <= |p0| <= 12, -6 <= p1 <= 14), digits {0..|p0|-1} represent every x + y beta with |x|,|y| <= 20 iff p0 >= 2 and -1 <= p1 <= p0" % rows, not bad, str(bad[:8]))
    note("Problem 7.4.6(1), quadratic case: x + y beta is divisible by beta in Z[beta] iff p0 divides x, so {0..|p0|-1} is a complete residue system (used by the division step above)")


def main():
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    part_f()
    print()
    print("unexpected failures: %d %s" % (len(FAILS), FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
