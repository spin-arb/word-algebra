"""Exact stationary Markov models (M0 and M1) over small alphabets, with rational
probabilities, and brute-force enumeration of all words of length n.

Conventions follow appcw ch. 6 (manuscript, June 23, 2004): positions are 1-based,
occurrences are indexed by their START position, mu(w) is the stationary probability
of w at a fixed position, Pi^d(a, b) is the d-step transition probability.
"""
from fractions import Fraction as F
from itertools import product


class Model:
    def __init__(self, alphabet, pi, mu):
        self.A = alphabet
        self.pi = pi          # dict (a, b) -> Fraction
        self.mu1 = mu         # stationary letter law
        for a in alphabet:
            assert sum(pi[a, b] for b in alphabet) == 1
        for b in alphabet:
            assert sum(mu[a] * pi[a, b] for a in alphabet) == mu[b], "not stationary"

    def mu(self, w):
        if not w:
            return F(1)
        p = self.mu1[w[0]]
        for a, b in zip(w, w[1:]):
            p *= self.pi[a, b]
        return p

    def pi_d(self, d):
        """d-step transition matrix as a dict."""
        M = {(a, b): F(int(a == b)) for a in self.A for b in self.A}
        for _ in range(d):
            M = {(a, c): sum(M[a, b] * self.pi[b, c] for b in self.A) for a in self.A for c in self.A}
        return M

    def words(self, n):
        """All words of length n with their exact probabilities."""
        for t in product(self.A, repeat=n):
            w = ''.join(t)
            p = self.mu(w)
            if p:
                yield w, p


def m0(alphabet, weights):
    tot = sum(weights)
    mu = {a: F(x, tot) for a, x in zip(alphabet, weights)}
    pi = {(a, b): mu[b] for a in alphabet for b in alphabet}
    return Model(alphabet, pi, mu)


def m1(alphabet, rows):
    """rows: list of integer rows (one per letter); stationary law solved exactly."""
    k = len(alphabet)
    pi = {}
    for a, row in zip(alphabet, rows):
        s = sum(row)
        for b, x in zip(alphabet, row):
            pi[a, b] = F(x, s)
    # solve mu P = mu, sum mu = 1 by Gaussian elimination over Fractions
    M = [[pi[alphabet[j], alphabet[i]] - (1 if i == j else 0) for j in range(k)] for i in range(k)]
    M[-1] = [F(1)] * k
    rhs = [F(0)] * (k - 1) + [F(1)]
    x = solve(M, rhs)
    return Model(alphabet, pi, dict(zip(alphabet, x)))


def solve(M, rhs):
    n = len(M)
    A = [list(r) + [b] for r, b in zip(M, rhs)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]


def det(M):
    n = len(M)
    A = [list(r) for r in M]
    d = F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return d


def occ(x, w):
    """1-based start positions of (overlapping) occurrences of w in x."""
    return [i + 1 for i in range(len(x) - len(w) + 1) if x[i:i + len(w)] == w]


def P(w1, w2):
    """P(w1, w2) of appcw p. 295: offsets p in 1..l1-1 at which w2 can start inside w1."""
    l1, l2 = len(w1), len(w2)
    return [p for p in range(1, l1) if all(w2[i] == w1[i + p] for i in range(min(l1 - p, l2)))]


MODELS = {
    'M0 binary (1/3,2/3)': lambda: m0('ab', [1, 2]),
    'M1 binary [[1,2],[3,1]]': lambda: m1('ab', [[1, 2], [3, 1]]),
    'M1 ternary [[1,1,2],[2,1,1],[1,3,1]]': lambda: m1('abc', [[1, 1, 2], [2, 1, 1], [1, 3, 1]]),
}
