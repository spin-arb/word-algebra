"""Executable checks for Lothaire I ch. 8 (1983 printing, cow-ch8-scan, printed pp. 153-161).

Hypotheses K1-K6 of LOG.md. Definitions are implemented literally from the
1983 text (cross factors, virtual period, internal/external) and compared with
the acow-based implementation in ../critical-factorisation/witness.py.

Usage: python3 check.py            (all of K1-K6)
"""
import itertools
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "critical-factorisation"))
import witness  # noqa: E402  (acow central local period, independent implementation)


def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[i] == w[i + p] for i in range(n - p)):
            return p
    return n


def period_border(w):
    """Prop 8.1.1 (i): n - |v|, v the longest word != w that is a prefix and a suffix."""
    n = len(w)
    for L in range(n - 1, -1, -1):
        if w[:L] == w[n - L:]:
            return n - L
    raise AssertionError


def is_factor_of_power(w, v):
    if not v:
        return False
    k = len(w) // len(v) + 2
    return w in v * k


def period_cyclic_root_literal(w, alphabet):
    """sec. 8.1 definition: least |v| such that w is a factor of some power of v; all v enumerated."""
    for L in range(1, len(w) + 1):
        for v in itertools.product(alphabet, repeat=L):
            if is_factor_of_power(w, "".join(v)):
                return L
    raise AssertionError


def cross_factor_shape(w, i, L):
    """Constraints on a cross factor u of length L for (w[:i], w[i:]).

    u suffix-comparable with w' and prefix-comparable with w''.
    Returns a list of forced letters (None = free) or None if inconsistent."""
    left, right = w[:i], w[i:]
    u = [None] * L
    for k in range(min(L, len(left))):
        u[L - 1 - k] = left[len(left) - 1 - k]
    for k in range(min(L, len(right))):
        if u[k] is not None and u[k] != right[k]:
            return None
        u[k] = right[k]
    return u


def shortest_cross_factors(w, i, alphabet):
    """(virtual period, list of all shortest cross factors)."""
    for L in range(1, len(w) + 2):
        u = cross_factor_shape(w, i, L)
        if u is None:
            continue
        free = [k for k, c in enumerate(u) if c is None]
        out = []
        for fill in itertools.product(alphabet, repeat=len(free)):
            v = list(u)
            for k, c in zip(free, fill):
                v[k] = c
            out.append("".join(v))
        return L, out
    raise AssertionError("no cross factor")


def virtual_period(w, i, alphabet):
    return shortest_cross_factors(w, i, alphabet)[0]


def sides(w, i, u):
    """('I'|'E', 'I'|'E'): left internal iff w' in A*u, right internal iff w'' in uA*."""
    return ("I" if len(u) <= i else "E", "I" if len(u) <= len(w) - i else "E")


def primary(u):
    return period(u) == len(u)


def cyclic_root(u, w):
    return len(u) == period(w) and is_factor_of_power(w, u)


def words(alphabet, n):
    for t in itertools.product(alphabet, repeat=n):
        yield "".join(t)


class Tally:
    def __init__(self):
        self.counts = {}
        self.fails = {}

    def ok(self, key, cond, info):
        c = self.counts.setdefault(key, [0, 0])
        c[0] += 1
        if not cond:
            c[1] += 1
            self.fails.setdefault(key, []).append(info)

    def report(self):
        for key in sorted(self.counts):
            n, f = self.counts[key]
            line = f"{key}: {n} instances, {f} failures"
            if f:
                line += f"; first: {self.fails[key][0]}"
            print(line)


def check_word(w, alphabet, T, literal_root):
    n = len(w)
    p = period(w)
    T.ok("K2 Prop 8.1.1(i) border form", period_border(w) == p, w)
    if literal_root:
        T.ok("K2 cyclic-root definition (literal over all v)", period_cyclic_root_literal(w, alphabet) == p, w)
    T.ok("K2 cyclic-root definition (prefix conjugate)", is_factor_of_power(w, w[:p]), w)
    T.ok("K2 Prop 8.1.1(ii) p = n iff primary", (p == n) == primary(w), w)
    if n < 2:
        return
    data = {}
    for i in range(1, n):
        L, us = shortest_cross_factors(w, i, alphabet)
        acow = witness.local_period(w, i, Fraction(2))
        T.ok("K1 virtual period = acow pi_2", L == acow, (w, i, L, acow))
        T.ok("K5 Prop 8.2.3 unique shortest cross factor", len(us) == 1, (w, i, us))
        u = us[0]
        T.ok("K5 Prop 8.2.2 shortest cross factor primary", primary(u), (w, i, u))
        T.ok("virtual period <= p (p. 154 remark)", L <= p, (w, i, L, p))
        s = sides(w, i, u)
        if L == p:
            T.ok("K5 Prop 8.2.3 |u| = p => cyclic root", cyclic_root(u, w), (w, i, u))
        if s == ("E", "E"):
            T.ok("K5 Prop 8.2.3 external both sides => cyclic root", cyclic_root(u, w), (w, i, u))
        # Lemma 8.2.4, both sides, every nonempty y
        for k in range(1, i + 1):
            y = w[i - k:i]
            q = period(y)
            T.ok("K5 Lemma 8.2.4 (left)", L <= q or len(y) < L, (w, i, y))
        for k in range(1, n - i + 1):
            y = w[i:i + k]
            q = period(y)
            T.ok("K5 Lemma 8.2.4 (right)", L <= q or len(y) < L, (w, i, y))
        data[i] = (L, u, s)
    crit = [i for i in data if data[i][0] == p]
    if p > 1:
        for j in range(0, n - 1):
            window = [i for i in range(j + 1, j + p) if 1 <= i <= n - 1]
            if len(window) == p - 1:
                T.ok("K5 Thm 8.2.1 window p-1", any(i in crit for i in window), (w, j))
        for i in crit:
            u = data[i][1]
            T.ok("K5 Thm 8.2.1 shortest cross factor at critical cut is a primary cyclic root",
                 primary(u) and cyclic_root(u, w), (w, i, u))
    T.ok("K5 critical cut exists", bool(crit), w)
    # Prop 8.2.7
    for i in range(1, n):
        if data[i][2] != ("I", "E"):
            continue
        for j in range(i + 1, n):
            Lv, v, sv = data[j]
            Lu, u, _ = data[i]
            T.ok("K5 Prop 8.2.7 v left internal", sv[0] == "I", (w, i, j))
            T.ok("K5 Prop 8.2.7 |u| >= |v|", Lu >= Lv, (w, i, j))
            if Lu == Lv:
                conj = len(u) == len(v) and v in u + u
                T.ok("K5 Prop 8.2.7 equality => v right external and conjugate", sv[1] == "E" and conj, (w, i, j))
    J = [i for i in range(1, n) if data[i][2] != ("I", "I")]
    rank = {("E", "I"): 0, ("E", "E"): 1, ("I", "E"): 2}
    T.ok("K5 J types in order LE/RI, LE/RE, LI/RE", all(rank[data[a][2]] <= rank[data[b][2]] for a, b in zip(J, J[1:])), w)
    pv = [data[i][0] for i in J]
    valley = any(pv[a] > pv[b] < pv[c] for a in range(len(pv)) for b in range(a + 1, len(pv)) for c in range(b + 1, len(pv)))
    T.ok("K5 J virtual periods have no valley", not valley, (w, J, pv))
    # Prop 8.2.5 and Cor 8.2.6
    for b in alphabet:
        wb = w + b
        pb = period(wb)
        for i in crit:
            Lb, ub = shortest_cross_factors(wb, i, alphabet)
            critb = Lb == pb
            if pb == p:
                T.ok("K5 Prop 8.2.5 same period => critical", critb, (w, b, i))
            else:
                re = data[i][2][1] == "E"
                T.ok("K5 Prop 8.2.5 different period: critical iff right external", critb == re, (w, b, i))
                if critb:
                    T.ok("K5 Prop 8.2.5 then external both sides", sides(wb, i, ub[0]) == ("E", "E"), (w, b, i))
            if period(w[1:] + b) <= p:
                T.ok("K5 Cor 8.2.6", critb, (w, b, i))


def check_fine_wilf_overlap(alphabet, nmax, T):
    for n in range(1, nmax + 1):
        for w in words(alphabet, n):
            pw = period(w)
            for a in range(0, n):
                for c in range(a + 1, n + 1):
                    wp_u, u_wpp = w[:c], w[a:]
                    p1, p2 = period(wp_u), period(u_wpp)
                    d = math.gcd(p1, p2)
                    if c - a >= p1 + p2 - d:
                        T.ok("K3 Thm 8.1.2", p1 == p2 == pw, (w, a, c))


def check_examples(T):
    w = "aacabaca"
    a = "abc"
    vp = [virtual_period(w, i, a) for i in range(1, 8)]
    T.ok("K4 aacabaca virtual periods 1,7,7,7,4,4,2", vp == [1, 7, 7, 7, 4, 4, 2], vp)
    T.ok("K4 aacabaca period 7", period(w) == 7, period(w))
    L5, u5 = shortest_cross_factors(w, 5, a)
    T.ok("K4 u_5 = acab, left internal right external", u5 == ["acab"] and sides(w, 5, "acab") == ("I", "E"), u5)
    L3, u3 = shortest_cross_factors(w, 3, a)
    T.ok("K4 u_3 = abacaac, external both sides", u3 == ["abacaac"] and sides(w, 3, "abacaac") == ("E", "E"), u3)
    T.ok("aaabaa period 4, cyclic roots aaab aaba abaa baaa", period("aaabaa") == 4 and
         sorted({"aaab", "aaba", "abaa", "baaa"}) == sorted(v for v in ("".join(t) for t in itertools.product("ab", repeat=4)) if is_factor_of_power("aaabaa", v)), None)
    T.ok("aaabaa primary cyclic roots exactly aaab, baaa", sorted(v for v in ["aaab", "aaba", "abaa", "baaa"] if primary(v)) == ["aaab", "baaa"], None)
    T.ok("aaabaaabaa periodic (n >= 2p), primitive", period("aaabaaabaa") == 4 and 10 >= 8, None)
    for n_ in range(1, 6):
        for m_ in range(1, 6):
            w = "a" * n_ + "b" * m_
            vp = [virtual_period(w, i, "ab") for i in range(1, n_ + m_)]
            exp = [1] * (n_ - 1) + [n_ + m_] + [1] * (m_ - 1)
            T.ok("a^n b^m virtual periods (p. 154)", vp == exp, (n_, m_, vp))
    for m in range(1, 11):
        w = "a" * m + "b" + "a" * m
        p = period(w)
        crit = [i for i in range(1, len(w)) if virtual_period(w, i, "ab") == p]
        T.ok("K6 a^m b a^m period m+1, critical cuts {m, m+1}", p == m + 1 and crit == [m, m + 1], (m, p, crit))
    for p in range(2, 9):
        w = "a" * (p - 1) + "b" + "a" * (p - 1)
        # proof of Thm 8.2.1, case (ii): last letter b removed is w-bar-style: write w = v c, check pbar = p = p*
        v, c = w[:-1], w[-1]
        pv, pbar, pstar = period(v), period(v[1:] + c), period(w)
        T.ok("K6 a^{p-1}ba^{p-1} is case (ii): p(w)=p(w-bar b)=p(wb)",
             pstar == p and pv == p and pbar == p, (p, pv, pbar, pstar))


def main():
    T = Tally()
    check_examples(T)
    for alphabet, nmax, lit in (("ab", 14, 10), ("abc", 9, 6)):
        for n in range(1, nmax + 1):
            for w in words(alphabet, n):
                check_word(w, alphabet, T, n <= lit)
    check_fine_wilf_overlap("ab", 12, T)
    check_fine_wilf_overlap("abc", 8, T)
    T.report()


if __name__ == "__main__":
    main()
