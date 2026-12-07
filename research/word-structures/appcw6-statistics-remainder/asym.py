"""Exact asymptotic covariances of word counts in a stationary first-order chain (independent of the source's formulas).

gamma(x, y) = lim Cov(N(x), N(y))/n = sum over shifts k in Z of P(x at 0, y at k) - mu(x) mu(y), the far tail summed
through Zt = (I - Pi + Pi^inf)^{-1} - I = sum_{d >= 1} (Pi^d - Pi^inf).
Works with Fractions (exact) or floats (C8)."""
from fractions import Fraction as F

def inverse(M, one=F(1), zero=F(0)):
    n = len(M)
    m = [list(M[i]) + [one if i == j else zero for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[piv] = m[piv], m[c]
        pv = m[c][c]
        m[c] = [x / pv for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [row[n:] for row in m]

class Asym:
    def __init__(self, alpha, P, mu1, one=F(1), zero=F(0)):
        self.alpha, self.P, self.mu1 = alpha, P, mu1
        n = len(alpha)
        M = [[(one if i == j else zero) - P[a][b] + mu1[b] for j, b in enumerate(alpha)] for i, a in enumerate(alpha)]
        Z0 = inverse(M, one, zero)
        self.Zt = {a: {b: Z0[i][j] - (one if i == j else zero) for j, b in enumerate(alpha)} for i, a in enumerate(alpha)}
    def prob(self, s):
        p = self.mu1[s[0]]
        for a, b in zip(s, s[1:]):
            p *= self.P[a][b]
        return p
    def joint(self, x, y, k):
        """P(x at 0, y at k) for 0 <= k < len(x) (overlap or containment), by merging."""
        L = max(len(x), k + len(y))
        s = [None] * L
        for i, c in enumerate(x):
            s[i] = c
        for i, c in enumerate(y):
            if s[k + i] is not None and s[k + i] != c:
                return 0
            s[k + i] = c
        return self.prob(''.join(s))
    def gamma(self, x, y):
        mx, my = self.prob(x), self.prob(y)
        g = sum(self.joint(x, y, k) - mx * my for k in range(len(x)))
        g += sum(self.joint(y, x, k) - mx * my for k in range(1, len(y)))
        g += mx * my * self.Zt[x[-1]][y[0]] / self.mu1[y[0]]
        g += mx * my * self.Zt[y[-1]][x[0]] / self.mu1[x[0]]
        return g
    def lin(self, w, m):
        """Delta-method linearisation of N(w) - N^_m(w) (6.4.2): list of (coefficient, word)."""
        l, mu = len(w), self.prob(w)
        terms = [(1, w)]
        terms += [(-mu / self.prob(w[j:j + m + 1]), w[j:j + m + 1]) for j in range(l - m)]
        terms += [(mu / self.prob(w[j:j + m]), w[j:j + m]) for j in range(1, l - m)]
        return terms
    def Sigma(self, w, v, m):
        return sum(a * b * self.gamma(x, y) for a, x in self.lin(w, m) for b, y in self.lin(v, m))

def sigma_l2_printed(prob, w, v):
    """Sigma_{l-2}(w, v) as printed on p. 295, equal lengths."""
    I = lambda a, b: 1 if a == b else 0
    return prob(w) * prob(v) * (I(w, v) / prob(w) - I(w[:-1], v[:-1]) / prob(w[:-1]) - I(w[1:], v[1:]) / prob(w[1:])
                                + I(w[1:-1], v[1:-1]) / prob(w[1:-1]))
