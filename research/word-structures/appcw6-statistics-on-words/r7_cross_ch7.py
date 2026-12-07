"""Cross-chapter consistency (added after R1-R6): appcw ch. 6 (6.4.1) in model M0 against the
memoryless variance n c1 + c2 of library/laws/pattern-occurrence-generating-functions.md (appcw ch. 7),
and ch. 6's mu(w)/Q(1)-type quantities against ch. 7's E(T_w) = S(1)/P(w)."""
from itertools import product
from fractions import Fraction as F
from words import periods
from chains import CHAINS

def var641(ch, w, n):
    l = len(w); mu = ch.prob(w); EN = (n - l + 1) * mu
    V = EN + 2 * sum((n - l - p + 1) * ch.prob(w[:p] + w) for p in periods(w) if n - l - p + 1 > 0) - EN ** 2
    V += F(2) / ch.prob(w[0]) * mu ** 2 * sum((n - 2 * l + 2 - d) * ch.step(w[-1], w[0], d) for d in range(1, n - 2 * l + 2))
    return V

bad = cases = 0
for ch in CHAINS[:2]:   # the M0 chains
    for l in range(1, 6):
        for tw in product(ch.alpha, repeat=l):
            w = ''.join(tw); m = l; Pw = ch.prob(w)
            # S(z) = sum over borders k (incl. k = m) of P(w_{k+1..m}) z^{m-k}; S(1), S'(1)
            ks = [m] + [m - p for p in periods(w)]
            S1 = sum(ch.prob(w[k:]) for k in ks)
            Sd1 = sum((m - k) * ch.prob(w[k:]) for k in ks)
            c1 = Pw * (2 * S1 - 1 - (2 * m - 1) * Pw)
            c2 = Pw * ((m - 1) * (3 * m - 1) * Pw - (m - 1) * (2 * S1 - 1) - 2 * Sd1)
            for n in range(max(2 * m - 2, m), 3 * m + 6):
                cases += 1
                if var641(ch, w, n) != n * c1 + c2:
                    bad += 1; print('mismatch', ch.name, w, n, var641(ch, w, n), n * c1 + c2)
            # Q(1) of ch. 6 equals S(1) of ch. 7
            Q1 = 1 + sum(Pw / ch.prob(w[:l - p]) for p in periods(w))
            cases += 1
            if Q1 != S1: bad += 1; print('Q1 != S1', ch.name, w)
print('cross-chapter: %d cases, %d mismatches' % (cases, bad))
