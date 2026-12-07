"""Exact rational Markov chains: values copied unchanged from research/word-structures/appcw6-statistics-on-words/chains.py at 9eff962."""
from fractions import Fraction as F
from itertools import product

def stationary(alpha, P):
    """Solve mu = mu P, sum mu = 1 exactly (Gaussian elimination over Q)."""
    n = len(alpha)
    # equations: for b: sum_a mu_a P[a][b] - mu_b = 0 (drop last), plus sum = 1
    rows = []
    for b in range(n - 1):
        rows.append([P[a][b] - (1 if a == b else 0) for a in range(n)] + [F(0)])
    rows.append([F(1)] * n + [F(1)])
    m = [r[:] for r in rows]
    for c in range(n):
        piv = next(r for r in range(c, n) if m[r][c] != 0)
        m[c], m[piv] = m[piv], m[c]
        pv = m[c][c]
        m[c] = [x / pv for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [m[i][n] for i in range(n)]

class Chain:
    """Stationary first-order chain on letters alphabet (M0 when rows equal)."""
    def __init__(self, name, alpha, P):
        self.name, self.alpha = name, alpha
        self.P = {a: {b: F(P[i][j]) for j, b in enumerate(alpha)} for i, a in enumerate(alpha)}
        mu = stationary(alpha, [[F(x) for x in r] for r in P])
        self.mu1 = dict(zip(alpha, mu))
    def prob(self, s):
        """Stationary probability that a given window reads s."""
        if not s:
            return F(1)
        p = self.mu1[s[0]]
        for a, b in zip(s, s[1:]):
            p *= self.P[a][b]
        return p
    def step(self, a, b, h):
        """h-step transition probability Pi^h(a,b)."""
        v = {x: F(1 if x == a else 0) for x in self.alpha}
        for _ in range(h):
            v = {y: sum(v[x] * self.P[x][y] for x in self.alpha) for y in self.alpha}
        return v[b]
    def texts(self, n):
        for t in product(self.alpha, repeat=n):
            s = ''.join(t)
            yield s, self.prob(s)

def M0(name, alpha, p):
    return Chain(name, alpha, [p for _ in alpha])

CHAINS = [
    M0('M0-bin', 'ab', [F(1, 3), F(2, 3)]),
    M0('M0-ter', 'abc', [F(1, 2), F(1, 3), F(1, 6)]),
    Chain('M1-bin', 'ab', [[F(1, 4), F(3, 4)], [F(3, 5), F(2, 5)]]),
    Chain('M1-ter', 'abc', [[F(1, 2), F(1, 4), F(1, 4)], [F(1, 5), F(1, 5), F(3, 5)], [F(2, 3), F(1, 6), F(1, 6)]]),
]
