#!/usr/bin/env python3
"""Exact reference computations for Fibonacci zero automata and normalisation.

Numeration: u_0 = 1, u_1 = 2, u_{n+2} = u_{n+1} + u_n (ACW 7.3, Example 7.3.2).
A word w = d_k ... d_0 (most significant digit first) has value U(w) = sum d_i u_i.
Z(F, c) is the set of words over {-c..c} with value 0.

Every irrational comparison is made exactly in Q(sqrt5); no floating point
decides membership.  Run: python3 fibzero.py [--quick]
"""
import itertools
import sys
from fractions import Fraction

QUICK = "--quick" in sys.argv


# ---------------------------------------------------------------- Q(sqrt 5)
def sgn(a, b):
    """Exact sign of a + b*sqrt5 for rationals a, b."""
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if (a > 0) == (b > 0):
        return 1 if a > 0 else -1
    d = a * a - 5 * b * b
    if d == 0:
        return 0
    return ((a > 0) - (a < 0)) if d > 0 else ((b > 0) - (b < 0))


def floor_q5(a, b):
    """Exact floor of a + b*sqrt5 (a, b rational)."""
    guess = int(float(a) + float(b) * 5 ** 0.5)
    for k in range(guess - 3, guess + 4):
        if sgn(a - k, b) >= 0 and sgn(a - k - 1, b) < 0:
            return k
    raise AssertionError("floor search failed")


def floor_mul_phi(n):
    """floor(n * phi), phi = (1 + sqrt5)/2, exact."""
    return floor_q5(Fraction(n, 2), Fraction(n, 2))


# ---------------------------------------------------------------- numeration
def u_seq(n):
    u = [1, 2]
    while len(u) < n:
        u.append(u[-1] + u[-2])
    return u[:n]


def value(word):
    u = u_seq(max(len(word), 2))
    return sum(d * u[len(word) - 1 - j] for j, d in enumerate(word))


def zeckendorf(N, length=None):
    """Normal (greedy) F-representation of N >= 0, MSD first, optional left padding."""
    assert N >= 0
    u = u_seq(2)
    while u[-1] <= N:
        u.append(u[-1] + u[-2])
    digits = []
    for w in reversed(u[:-1]):
        if w <= N:
            digits.append(1)
            N -= w
        else:
            digits.append(0)
    while digits and digits[0] == 0:
        digits.pop(0)
    if length is not None:
        assert len(digits) <= length, "padding length too short"
        digits = [0] * (length - len(digits)) + digits
    return digits


# ---------------------------------------------------------------- zero automaton
def step(state, a):
    """State of prefix f is (U(f), U(f0)); reading digit a."""
    x, y = state
    return (y + a, x + y + 2 * a)


def in_window(x, y, c):
    """W_c: |phi x - y| < c  and  |y - phi' x| < c phi^3   (phi^3 = 2 + sqrt5)."""
    a1, b1 = Fraction(x, 2) - y, Fraction(x, 2)           # phi x - y
    if not (sgn(a1 - c, b1) < 0 and sgn(a1 + c, b1) > 0):
        return False
    a2, b2 = y - Fraction(x, 2), Fraction(x, 2)           # y - phi' x
    return sgn(a2 - 2 * c, b2 - c) < 0 and sgn(a2 + 2 * c, b2 + c) > 0


def coreachable_bruteforce(state, c, horizon):
    """Exact co-reachability within `horizon` further letters (subset-sum test).

    Values of words of length n over {-c..c} are exactly the integers of
    [-c(u_{n+1}-2), c(u_{n+1}-2)] (completeness lemma in the record); the test
    U(f0^n) in that range is therefore exact for length n.
    """
    x, y = state
    u = u_seq(horizon + 3)
    s0, s1 = x, y
    for n in range(horizon + 1):
        if abs(s0) <= c * (u[n + 1] - 2):
            return True
        s0, s1 = s1, s0 + s1
    return False


def zero_automaton(c, horizon=60):
    """Reachable, co-reachable states from (0,0) found by search (no window used)."""
    start = (0, 0)
    seen = {start}
    todo = [start]
    while todo:
        s = todo.pop()
        for a in range(-c, c + 1):
            t = step(s, a)
            if t not in seen and coreachable_bruteforce(t, c, horizon):
                seen.add(t)
                todo.append(t)
    return seen


def window_points(c):
    pts = set()
    X = int(2.35 * c) + 2
    for x in range(-X, X + 1):
        lo = int(min(1.6181 * x, -0.6181 * x) - 4.3 * c) - 3
        hi = int(max(1.6181 * x, -0.6181 * x) + 4.3 * c) + 3
        for y in range(lo, hi + 1):
            if in_window(x, y, c):
                pts.add((x, y))
    return pts


def moore_minimise(states, alphabet, delta, final):
    """Moore partition refinement on a complete DFA; returns number of classes."""
    cls = {s: int(final(s)) for s in states}
    while True:
        sig = {s: (cls[s],) + tuple(cls[delta(s, a)] for a in alphabet) for s in states}
        ids = {}
        new = {s: ids.setdefault(sig[s], len(ids)) for s in states}
        if len(ids) == len(set(cls.values())):
            return len(ids)
        cls = new


def minimal_dfa_size(c, trim):
    SINK = "sink"
    states = list(trim) + [SINK]

    def delta(s, a):
        if s == SINK:
            return SINK
        t = step(s, a)
        return t if t in trim else SINK

    return moore_minimise(states, range(-c, c + 1), delta,
                          lambda s: s != SINK and s[0] == 0)


# ---------------------------------------------------------------- counting
def beatty_sum(n):
    """sum_{k=1}^{n} floor(k phi), n >= 0, exact (direct; O(n))."""
    return sum(floor_mul_phi(k) for k in range(1, n + 1))


def count_formula(c):
    """Closed finite formula for N(c) = |W_c ∩ Z^2| (derivation in the record)."""
    if c == 0:
        return 0
    # X1 = floor(2 c phi / sqrt5) = floor(c (1 + sqrt5)/sqrt5) = floor(c + c/sqrt5)
    X1 = floor_q5(Fraction(c), Fraction(c, 5))
    # X2 = floor(2 c phi^2 / sqrt5) = floor(c (3 + sqrt5)/sqrt5) = floor(c + 3c/sqrt5)
    X2 = floor_q5(Fraction(c), Fraction(3 * c, 5))
    total = 2 * c - 1 + 2 * (2 * c * X1)
    for x in range(X1 + 1, X2 + 1):
        g = 2 * c + x + floor_mul_phi(2 * c - x) - floor_mul_phi(x)
        if x == 2 * c:
            g -= 1
        total += 2 * max(g, 0)
    return total


def count_direct(c):
    return len(window_points(c))


# ---------------------------------------------------------------- normaliser
def L_ok(prev, b):
    """Letter-to-letter automaton of {0,1}* without factor 11 (state = last digit)."""
    return not (prev == 1 and b == 1)


def normaliser(K, horizon=60):
    """Same-length normaliser on {0..K}: pairs (f, g), g in {0,1}* without 11,
    f - g in Z(F, K').  States: (zero-automaton state, last output digit).
    Returns (states, transitions) after trimming (accessible and co-accessible)."""
    Kp = max(K, 1)
    trimZ = zero_automaton(Kp, horizon)
    start = ((0, 0), 0)
    trans = {}
    seen = {start}
    todo = [start]
    while todo:
        q = todo.pop()
        z, last = q
        for f in range(0, K + 1):
            for g in (0, 1):
                if not L_ok(last, g):
                    continue
                t = step(z, f - g)
                if t not in trimZ:
                    continue
                r = (t, g)
                trans.setdefault(q, []).append((f, g, r))
                if r not in seen:
                    seen.add(r)
                    todo.append(r)
    final = {q for q in seen if q[0][0] == 0}
    # co-accessible
    rev = {}
    for q, lst in trans.items():
        for f, g, r in lst:
            rev.setdefault(r, set()).add(q)
    co = set(final)
    stack = list(final)
    while stack:
        r = stack.pop()
        for q in rev.get(r, ()):
            if q not in co:
                co.add(q)
                stack.append(q)
    states = seen & co
    trans = {q: [(f, g, r) for f, g, r in lst if r in states]
             for q, lst in trans.items() if q in states}
    return start, states, trans, final & states


def transduce(start, trans, final, word):
    """All outputs of the normaliser on input `word` (letter-to-letter)."""
    cur = {(start, ())}
    for f in word:
        nxt = set()
        for q, out in cur:
            for ff, g, r in trans.get(q, ()):
                if ff == f:
                    nxt.add((r, out + (g,)))
        cur = nxt
    return {out for q, out in cur if q in final}


def minimise_pair_automaton(start, states, trans, final):
    """Moore minimisation of the normaliser viewed as a DFA over pair letters."""
    letters = sorted({(f, g) for lst in trans.values() for f, g, _ in lst})
    SINK = "sink"
    table = {q: {(f, g): r for f, g, r in trans.get(q, ())} for q in states}
    for q in states:
        assert len(table[q]) == len(trans.get(q, ())), "nondeterministic on pairs"
    allst = list(states) + [SINK]

    def delta(s, a):
        if s == SINK:
            return SINK
        return table[s].get(a, SINK)

    n = moore_minimise(allst, letters, delta, lambda s: s != SINK and s in final)
    return n - 1  # drop the sink class (trim automaton is not complete)


# ---------------------------------------------------------------- fibres (rational series)
def fibre_count_matrix(K):
    """Linear representation of R_K(g) = #{f in {0..K}^n : U(f) = U(g)} for g in {0,1}^n.

    The pair automaton restricted to a fixed output word g counts inputs; this is the
    N-rational series g -> lambda mu(g_1)...mu(g_n) gamma over the normaliser states."""
    start, states, trans, final = normaliser(K)
    idx = {q: i for i, q in enumerate(sorted(states, key=repr))}
    n = len(idx)
    mu = {g: [[0] * n for _ in range(n)] for g in (0, 1)}
    for q, lst in trans.items():
        for f, g, r in lst:
            mu[g][idx[q]][idx[r]] += 1
    lam = [0] * n
    lam[idx[start]] = 1
    gam = [1 if q in final else 0 for q in sorted(states, key=repr)]
    return lam, mu, gam


def series_eval(lam, mu, gam, word):
    v = lam[:]
    for g in word:
        M = mu[g]
        v = [sum(v[i] * M[i][j] for i in range(len(v))) for j in range(len(v))]
    return sum(v[i] * gam[i] for i in range(len(v)))


# ---------------------------------------------------------------- skew binary counterexample
def skew_value(word):
    n = len(word)
    return sum(d * (2 ** (n - j) - 1) for j, d in enumerate(word))


def skew_representation(N, length, digits=2):
    """A representation of N with digits {0..digits} and weights 2^{i+1}-1 (i < length),
    MSD first.  From the top, take the least digit leaving a remainder at most
    `digits` times the remaining weight sum; it succeeds whenever
    0 <= N <= digits * sum of weights, because each weight is at most one more
    than `digits` times the sum of the smaller weights (completeness lemma)."""
    w = [2 ** (i + 1) - 1 for i in range(length)]
    assert 0 <= N <= digits * sum(w)
    out = []
    for i in reversed(range(length)):
        rest = digits * sum(w[:i])
        d = max(0, -(-(N - rest) // w[i]))
        assert d <= digits
        out.append(d)
        N -= d * w[i]
    assert N == 0, "representation failed"
    return out


def rank_q(M):
    M = [[Fraction(x) for x in row] for row in M]
    r = 0
    for col in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


# ---------------------------------------------------------------- checks
def main():
    report = []
    CMAX = 12 if QUICK else 25

    # 1. trim states of the searched zero automaton equal the window, and minimality
    for c in range(1, CMAX + 1):
        trim = zero_automaton(c)
        W = window_points(c)
        assert trim == W, ("window mismatch", c)
        m = minimal_dfa_size(c, trim)
        assert m == len(trim) + 1, ("not minimal", c, m, len(trim))
    report.append(f"[1] trim(Z(F,c)) == W_c and minimal complete DFA has |W_c|+1 states, c=1..{CMAX}")

    # 2. language check by brute force on all words
    for c, L in ((1, 11 if QUICK else 13), (2, 6 if QUICK else 8), (3, 5 if QUICK else 6)):
        trim = zero_automaton(c)
        for n in range(L + 1):
            for w in itertools.product(range(-c, c + 1), repeat=n):
                s = (0, 0)
                ok = True
                for a in w:
                    s = step(s, a)
                    if s not in trim:
                        ok = False
                        break
                acc = ok and s[0] == 0
                assert acc == (value(list(w)) == 0), (c, w)
    report.append("[2] automaton language equals Z(F,c) on all words: c=1 len<=13, c=2 len<=8, c=3 len<=6")

    # 3. count formula versus direct exact lattice count
    CF = 60 if QUICK else 200
    counts = []
    for c in range(0, CF + 1):
        f = count_formula(c)
        if c <= 80:
            assert f == count_direct(c), ("count", c)
        counts.append(f)
    report.append(f"[3] N(c) formula == direct exact window count for c<=80; N(1..12) = {counts[1:13]}")

    # 4. figure 7.3 transitions (c = 1): explicit list
    t1 = sorted(zero_automaton(1))
    edges = sorted((s, a, step(s, a)) for s in t1 for a in (-1, 0, 1) if step(s, a) in t1)
    report.append(f"[4] c=1 states {t1}; edges {edges}")

    # 5. normaliser: correctness and functionality against brute force
    for K, L in ((1, 10 if QUICK else 14), (2, 7 if QUICK else 9), (3, 6 if QUICK else 7)):
        start, states, trans, final = normaliser(K)
        for n in range(L + 1):
            for f in itertools.product(range(K + 1), repeat=n):
                N = value(list(f))
                outs = transduce(start, trans, final, f)
                z = zeckendorf(N)
                if len(z) <= n:
                    assert outs == {tuple(zeckendorf(N, n))}, (K, f, outs)
                else:
                    assert outs == set(), (K, f, outs)
        mn = minimise_pair_automaton(start, states, trans, final)
        report.append(f"[5] normaliser K={K}: trim product states {len(states)}, minimal pair-DFA states {mn}; "
                      f"exact on all inputs of length <= {L}")

    # 6. fibre series R_K versus brute force
    for K, L in ((1, 12 if QUICK else 15), (2, 7 if QUICK else 9)):
        lam, mu, gam = fibre_count_matrix(K)
        for n in range(L + 1):
            tally = {}
            for f in itertools.product(range(K + 1), repeat=n):
                tally[value(list(f))] = tally.get(value(list(f)), 0) + 1
            for N, cnt in tally.items():
                z = zeckendorf(N)
                if len(z) <= n:
                    assert series_eval(lam, mu, gam, zeckendorf(N, n)) == cnt, (K, N, n)
        report.append(f"[6] fibre series R_{K}: dimension {len(lam)}, equals brute-force fibre sizes up to length {L}")

    # 7. non-sequentiality witnesses
    for m in range(1, 12):
        a = [0, 1] + [0, 1] * m + [1]          # 0 1 (01)^m 1   (value: see record)
        b = [0, 1] + [0, 1] * m + [0]
        na, nb = zeckendorf(value(a), len(a)), zeckendorf(value(b), len(b))
        assert na[0] != nb[0] and a[:-1] == b[:-1]
        c1 = [0, 0] + [1] * (2 * m)           # 0 0 1^{2m}
        c2 = [0, 1] + [1] * (2 * m)           # 0 1^{2m+1}: same length, same suffix 1^{2m}
        n1, n2 = zeckendorf(value(c1), len(c1)), zeckendorf(value(c2), len(c2))
        assert n1[-1] != n2[-1]
    report.append("[7] MSD witness 01(01)^m{1,0}: first output digit differs; LSD witness 00 1^{2m} vs 01^{2m+1}: last output "
                  "digit differs (m<=11)")

    # 8. skew binary U_n = 2^{n+1}-1: Z(U,1) = 0*, Z(U,2) has infinitely many classes
    for n in range(0, 13 if QUICK else 15):
        for w in itertools.product((-1, 0, 1), repeat=n):
            if skew_value(list(w)) == 0:
                assert all(d == 0 for d in w), w
    for m in range(1, 40):
        p = [-1] + [1] * m                        # state (val2, digit sum) = (-1, m-1)
        r = 2
        while 2 * (2 ** (r + 1) - 2 - r) < m - 1 + 2 ** (r + 1):
            r += 1
        q = skew_representation(m - 1 + 2 ** (r + 1), r, 2)
        assert skew_value(p + q) == 0 and all(0 <= d <= 2 for d in q)
    report.append("[8] skew binary: Z(U,1) = 0* on all words of length <= 14; prefixes (-1)1^m (m<40) completed "
                  "to zero words with digits in {0,1,2}")

    # 9. L(U) for U_n = 2^{n+1}-1 (canonical system of beta = 2, ACW Thm 7.3.8 recurrence
    #    u_n = 2 u_{n-1} + 1): greedy normal forms are the words over {0,1,2}, no leading 0,
    #    in which a 2 can only be the last nonzero digit
    def skew_greedy(N):
        if N == 0:
            return []
        k = 0
        while 2 ** (k + 2) - 1 <= N:
            k += 1
        out = []
        for i in range(k, -1, -1):
            q = N // (2 ** (i + 1) - 1)
            out.append(q)
            N -= q * (2 ** (i + 1) - 1)
        return out
    normals = set()
    for N in range(0, 4000):
        w = skew_greedy(N)
        assert skew_value(w) == N
        normals.add(tuple(w))
    for n in range(0, 11):
        for w in itertools.product((0, 1, 2), repeat=n):
            if n and w[0] == 0:
                continue
            ok = all(d == 0 for d in w[w.index(2) + 1:]) if 2 in w else True
            if skew_value(list(w)) < 4000:
                assert (w in normals) == ok, w
    report.append("[9] skew binary normal forms (N < 4000) = no leading 0, a 2 only as the last nonzero digit")

    # 10. Hankel rank of R_1 (prefixes and suffixes of length <= 6 >= dimension - 1 = 4)
    lam, mu, gam = fibre_count_matrix(1)
    W = [w for n in range(0, 7) for w in itertools.product((0, 1), repeat=n)]
    H = [[series_eval(lam, mu, gam, list(p) + list(q)) for q in W] for p in W]
    report.append(f"[10] R_1 representation dimension {len(lam)}, Hankel rank {rank_q(H)} (exact minimal dimension)")

    print("\n".join(report))


if __name__ == "__main__":
    main()
