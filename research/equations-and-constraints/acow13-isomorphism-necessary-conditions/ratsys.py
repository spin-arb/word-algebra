"""Rational systems of word equations: solution certificates by free-group potentials.

acow ch. 13, sec. 13.2.2 (manuscript p. 397): Lemma 13.2.3 and Theorem 13.2.4.

Unknowns are integers 0..n-1. Words over the unknowns are tuples. Words over the
target alphabet are strings of lowercase letters; in the free group a letter's
inverse is its uppercase form.
"""
from collections import deque
from itertools import permutations, product


# ---------------------------------------------------------------- free group
def inv(g):
    return g[::-1].swapcase()


def mul(*gs):
    out = []
    for g in gs:
        for c in g:
            if out and out[-1] == c.swapcase():
                out.pop()
            else:
                out.append(c)
    return "".join(out)


# ------------------------------------------------------- automata over pairs
class PairAutomaton:
    """Finite automaton whose edges carry pairs (alpha, beta) of unknown-words."""

    def __init__(self, initial, finals, edges):
        self.initial = initial
        self.finals = set(finals)
        self.edges = edges  # list of (p, (alpha, beta), q)

    def trim(self):
        fwd, bwd = {}, {}
        for e in self.edges:
            fwd.setdefault(e[0], []).append(e)
            bwd.setdefault(e[2], []).append(e)
        reach = {self.initial}
        dq = deque([self.initial])
        while dq:
            p = dq.popleft()
            for _, _, q in fwd.get(p, []):
                if q not in reach:
                    reach.add(q)
                    dq.append(q)
        co = set(self.finals)
        dq = deque(self.finals)
        while dq:
            q = dq.popleft()
            for p, _, _ in bwd.get(q, []):
                if p not in co:
                    co.add(p)
                    dq.append(p)
        keep = reach & co
        return PairAutomaton(self.initial, self.finals & keep,
                             [e for e in self.edges if e[0] in keep and e[2] in keep])

    def states(self):
        s = {self.initial} | set(self.finals)
        for p, _, q in self.edges:
            s.add(p)
            s.add(q)
        return s

    def access(self):
        """BFS tree: state -> (u, v) read along a shortest path from the initial state."""
        acc = {self.initial: ((), ())}
        fwd = {}
        for e in self.edges:
            fwd.setdefault(e[0], []).append(e)
        dq = deque([self.initial])
        order = [self.initial]
        while dq:
            p = dq.popleft()
            for _, (a, b), q in fwd.get(p, []):
                if q not in acc:
                    u, v = acc[p]
                    acc[q] = (u + a, v + b)
                    dq.append(q)
                    order.append(q)
        return acc, order

    def coaccess(self):
        """state -> (u, v) read along a shortest path to some final state."""
        co = {f: ((), ()) for f in self.finals}
        bwd = {}
        for e in self.edges:
            bwd.setdefault(e[2], []).append(e)
        dq = deque(self.finals)
        while dq:
            q = dq.popleft()
            for p, (a, b), _ in bwd.get(q, []):
                if p not in co:
                    u, v = co[q]
                    co[p] = (a + u, b + v)
                    dq.append(p)
        return co


def image(sigma, word):
    return "".join(sigma[x] for x in word)


def solves_pair(sigma, pair):
    return image(sigma, pair[0]) == image(sigma, pair[1])


def potentials(aut, sigma):
    """H1. Returns (True, h) or (False, violating pair). aut must be trim and
    every accepted pair must have both sides nonempty."""
    acc, order = aut.access()
    co = aut.coaccess()
    h = {}
    for p in order:
        u, v = acc[p]
        h[p] = mul(inv(image(sigma, v)), image(sigma, u))
    for p, (a, b), q in aut.edges:
        if mul(inv(image(sigma, b)), h[p], image(sigma, a)) != h[q]:
            # one of the two pairs through q fails (injectivity of g -> B^-1 g A)
            cu, cv = co[q]
            for pair in ((acc[q][0] + cu, acc[q][1] + cv),
                         (acc[p][0] + a + cu, acc[p][1] + b + cv)):
                if not solves_pair(sigma, pair):
                    return False, pair
            raise AssertionError("inconsistent potential without a failing pair")
    for f in aut.finals:
        if h[f] != "":
            pair = acc[f]
            assert not solves_pair(sigma, pair)
            return False, pair
    return True, h


def check_potentials(aut, sigma, h):
    """Independent re-check of a potential table: edge identities and boundary values."""
    if h.get(aut.initial) != "":
        return False
    if any(h.get(f) != "" for f in aut.finals):
        return False
    for p, (a, b), q in aut.edges:
        lhs = mul(h[p], image(sigma, a))
        rhs = mul(image(sigma, b), h[q])
        if lhs != rhs:
            return False
    return True


def finite_subsystem(aut):
    """H2. {pi_p kappa_p} u {pi_p e kappa_q}; every pair is accepted by aut."""
    acc, _ = aut.access()
    co = aut.coaccess()
    sub = set()
    for p in aut.states():
        sub.add((acc[p][0] + co[p][0], acc[p][1] + co[p][1]))
    for p, (a, b), q in aut.edges:
        sub.add((acc[p][0] + a + co[q][0], acc[p][1] + b + co[q][1]))
    return sub


# --------------------------------------------------------- kernel automaton
def kernel_automaton(X):
    """H3. Trim automaton for ker rho_X = {(u, v) in Xi+ x Xi+ : rho_X(u) = rho_X(v)}."""
    n = len(X)
    I, E = ("I",), ("E",)
    edges = []
    seen = {I, E}
    dq = deque([I, E])
    while dq:
        p = dq.popleft()
        out = []
        if p in (I, E):
            for i in range(n):
                out.append((((i,), ()), ("T", X[i])))
        else:
            side, d = p
            for j in range(n):
                x = X[j]
                lab = ((), (j,)) if side == "T" else ((j,), ())
                if x == d:
                    q = E
                elif d.startswith(x):
                    q = (side, d[len(x):])
                elif x.startswith(d):
                    q = ("B" if side == "T" else "T", x[len(d):])
                else:
                    continue
                out.append((lab, q))
        for lab, q in out:
            edges.append((p, lab, q))
            if q not in seen:
                seen.add(q)
                dq.append(q)
    return PairAutomaton(I, {E}, edges).trim()


def accepts(aut, pair):
    """Membership by simulation (nondeterministic, pairs of unknown-words)."""
    u, v = pair
    fwd = {}
    for e in aut.edges:
        fwd.setdefault(e[0], []).append(e)
    cur = {(aut.initial, 0, 0)}
    seen = set(cur)
    while cur:
        nxt = set()
        for p, i, j in cur:
            if i == len(u) and j == len(v) and p in aut.finals:
                return True
            for _, (a, b), q in fwd.get(p, []):
                if u[i:i + len(a)] == a and v[j:j + len(b)] == b:
                    s = (q, i + len(a), j + len(b))
                    if s not in seen:
                        seen.add(s)
                        nxt.add(s)
        cur = nxt
    return False


# ---------------------------------------------------------- isomorphism
def is_base(X):
    """No element of X is a product of the others (X a set of distinct words)."""
    for k, x in enumerate(X):
        others = [y for j, y in enumerate(X) if j != k]
        reach = {0}
        dq = deque([0])
        while dq:
            i = dq.popleft()
            for y in others:
                if x.startswith(y, i) and i + len(y) not in reach:
                    reach.add(i + len(y))
                    dq.append(i + len(y))
        if len(x) in reach:
            return False
    return True


def isomorphic(X, Y, autX=None, autY=None):
    """H4. Returns (True, (phi, hX, hY)) or (False, [witnesses per bijection])."""
    if len(X) != len(Y):
        return False, "cardinality"
    autX = autX or kernel_automaton(X)
    autY = autY or kernel_automaton(Y)
    n = len(X)
    wit = []
    for phi in permutations(range(n)):
        sigY = {i: Y[phi[i]] for i in range(n)}       # X-unknown i -> Y[phi(i)]
        ok1, r1 = potentials(autX, sigY)
        if not ok1:
            wit.append((phi, "X->Y", r1))
            continue
        phinv = [0] * n
        for i in range(n):
            phinv[phi[i]] = i
        sigX = {j: X[phinv[j]] for j in range(n)}
        ok2, r2 = potentials(autY, sigX)
        if not ok2:
            wit.append((phi, "Y->X", r2))
            continue
        return True, (phi, r1, r2)
    return False, wit


def words(alph, lo, hi):
    for L in range(lo, hi + 1):
        for t in product(alph, repeat=L):
            yield "".join(t)
