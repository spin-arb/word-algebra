"""Finite computational witness for the critical factorisation investigation.

Independent brute-force implementation from the definitions (no source code
consulted). Positions are 1-based cuts i, 1 <= i < n: the cut between a_i and
a_{i+1}. Run: python3 witness.py [max_binary_len] [max_ternary_len]
"""
import itertools
import math
import sys
from fractions import Fraction


def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[j] == w[j + p] for j in range(n - p)):
            return p
    return 0  # empty word: no positive period below |w|; unused


def window_has_period(w, lo, hi, q):
    """Does w restricted to 1-based positions [lo, hi] (clipped) have period q?"""
    lo, hi = max(lo, 1), min(hi, len(w))
    return all(w[j - 1] == w[j - 1 + q] for j in range(lo, hi - q + 1))


def local_period(w, i, rho=Fraction(2)):
    """pi_rho(w, i) under the 'order at least rho' reading.

    A central repetition z = xy, |x| = |y| = h, matching w at cut i, with period q
    exists iff w restricted to [i-h+1, i+h] has period q. Order >= rho needs
    2h >= rho*q, and enlarging h only adds constraints, so h = ceil(rho*q/2)."""
    q = 1
    while True:
        h = math.ceil(rho * q / 2)
        if window_has_period(w, i - h + 1, i + h, q):
            return q
        q += 1


def local_period_exact(w, i, rho, qmax=None):
    """pi_rho(w, i) under the literal reading ord(z) = rho exactly.

    Need p(z) = q and |z| = 2h = rho*q; returns None if no such z with q <= qmax."""
    qmax = qmax or 4 * len(w) + 4
    for q in range(1, qmax + 1):
        two_h = rho * q
        if two_h.denominator != 1 or two_h.numerator % 2:
            continue
        h = two_h.numerator // 2
        if not window_has_period(w, i - h + 1, i + h, q):
            continue
        # some z of length 2h with period exactly q consistent with w exists iff the
        # forced root letters (positions of the window inside w, mod q) leave a
        # completion whose least period is q. Brute force over free root letters.
        lo, hi = max(i - h + 1, 1), min(i + h, len(w))
        forced = {}
        for j in range(lo, hi + 1):
            forced[(j - (i - h + 1)) % q] = w[j - 1]
        alphabet = sorted(set(w)) + ['#']
        free = [k for k in range(q) if k not in forced]
        for fill in itertools.product(alphabet, repeat=len(free)):
            root = dict(forced)
            root.update(zip(free, fill))
            z = ''.join(root[k % q] for k in range(2 * h))
            if period(z) == q:
                return q
    return None


def local_periods(w, rho=Fraction(2)):
    return [local_period(w, i, rho) for i in range(1, len(w))]


def critical_points(w, rho=Fraction(2)):
    lp = local_periods(w, rho)
    m = max(lp)
    return m, [i + 1 for i, v in enumerate(lp) if v == m]


def max_suffix(w, order):
    key = {c: k for k, c in enumerate(order)}
    best = None
    for s in range(len(w)):
        cand = [key[c] for c in w[s:]]
        if best is None or cand > best[0]:
            best = (cand, s)
    return best[1]  # length of the prefix u, w = u v


def max_suffix_cut(w, order):
    """Crochemore-Perrin style cut: the longer of the two prefixes left by the
    maximal suffixes for the order and its reverse."""
    return max(max_suffix(w, order), max_suffix(w, order[::-1]))


def words(alphabet, n):
    for t in itertools.product(alphabet, repeat=n):
        yield ''.join(t)


def check(alphabet, nmax, tally):
    for n in range(2, nmax + 1):
        for w in words(alphabet, n):
            p = period(w)
            lp = local_periods(w)
            P = max(lp)
            crit = [i + 1 for i, v in enumerate(lp) if v == P]
            # T1: P_2(w) = p(w)
            assert P == p, (w, P, p)
            # T0: every local period <= p
            assert all(v <= p for v in lp)
            # T2: every window of max(1, p-1) consecutive cuts in [1, n-1] meets C
            L = max(1, p - 1)
            for a in range(1, n - L + 1):
                assert any(a <= c < a + L for c in crit), (w, a, L)
            # tightness tally: a run of p-2 >= 1 consecutive non-critical cuts
            if p >= 3:
                gaps = [crit[k + 1] - crit[k] - 1 for k in range(len(crit) - 1)]
                gaps += [crit[0] - 1, (n - 1) - crit[-1]]
                tally['max_gap_eq_p_minus_2'] += max(gaps) == p - 2
                assert max(gaps) <= p - 2
            # Corollary 8.2.6 (p > 1): min C < P and n - P < max C
            if p > 1:
                assert min(crit) < P and n - P < max(crit), w
            # maximal-suffix construction, every order of the letters present
            letters = sorted(set(w))
            if len(letters) == 1:
                tally['unary'] += 1
                assert all(v == 1 for v in lp)
                continue
            for order in itertools.permutations(letters):
                c = max_suffix_cut(w, list(order))
                assert 1 <= c <= n - 1, (w, order, c)
                assert lp[c - 1] == p, (w, order, c, lp)
                assert c < p, (w, order, c, p)
                # the minimal square at the cut is left external
                tally['ms_cut_is_least_critical'] += c == min(crit)
                tally['ms_cuts'] += 1
            tally['words'] += 1
    return tally


def main():
    nb = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    nt = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    out = []
    # Example 8.2.2 (acow ms p. 250)
    w = 'abaababaabaaba'
    out.append(('ex8.2.2 pi_2', local_periods(w)))
    out.append(('ex8.2.2 pi_1.6 (>=)', local_periods(w, Fraction(8, 5))))
    out.append(('ex8.2.2 pi_1.6 (=)', [local_period_exact(w, i, Fraction(8, 5), qmax=15)
                                       for i in range(1, len(w))]))
    out.append(('ex8.2.2 p, C_2', (period(w), critical_points(w))))
    out.append(('ex8.2.2 C_1.6', critical_points(w, Fraction(8, 5))))
    # Example 8.2.8 (acow ms p. 253): b a^{m-1} b a^m b
    for m in range(2, 9):
        v = 'b' + 'a' * (m - 1) + 'b' + 'a' * m + 'b'
        eps = Fraction(1, m + 1)  # 2m/(m+1) = 2 - 2/(m+1) >= 2 - eps needs eps >= 2/(m+1)
        rho = Fraction(2 * m, m + 1)
        out.append((f'ex8.2.8 m={m}', (period(v), critical_points(v)[1],
                                       local_period(v, m + 1, rho), critical_points(v, rho))))
    # sharpness of (ii)-(iv) (acow ms p. 254): a^m b a^m b a^m
    for m in range(1, 9):
        v = 'a' * m + 'b' + 'a' * m + 'b' + 'a' * m
        out.append((f'a^{m}ba^{m}ba^{m}', (period(v), critical_points(v)[1],
                                            [m, m + 1, 2 * m + 1, 2 * m + 2])))
    for k, v in out:
        print(k, v)
    tally = {'words': 0, 'unary': 0, 'ms_cuts': 0, 'ms_cut_is_least_critical': 0,
             'max_gap_eq_p_minus_2': 0}
    check('ab', nb, tally)
    print(f'binary n<= {nb}:', dict(tally))
    tally = {k: 0 for k in tally}
    check('abc', nt, tally)
    print(f'ternary n<= {nt}:', dict(tally))


if __name__ == '__main__':
    main()
