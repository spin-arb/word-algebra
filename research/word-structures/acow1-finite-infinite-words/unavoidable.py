"""Unavoidable sets (acow-ms ch. 1, sec. 1.6, manuscript pp. 29-35, 37-38).

Four deciders for a finite set X of words over a finite alphabet:
  ac_unavoidable  ground truth: Aho-Corasick automaton, terminal if some suffix is in X;
                  unavoidable iff the non-terminal part is acyclic (Prop. 1.6.3).
  g_unavoidable   the graph of Prop. 1.6.7 taken literally (longest suffix in the prefix set).
  d_unavoidable   search for a derivation to {eps} (Prop. 1.6.11, cases (i), (ii)).
  p_unavoidable   Prop. 1.6.6: every periodic two-sided word has a factor in X.
"""
import itertools
import sys
from functools import lru_cache


def words(alpha, maxlen, minlen=0):
    out = []
    for n in range(minlen, maxlen + 1):
        out += ["".join(t) for t in itertools.product(alpha, repeat=n)]
    return out


# ---------- D-AC ----------
def ac_states(X, alpha):
    """Return (states, delta, terminal) of the automaton recognising A*X with
    states = prefixes of X, delta(p,a) = longest suffix of pa that is a prefix,
    terminal(p) = some suffix of p is in X."""
    X = set(X)
    P = {""}
    for x in X:
        for i in range(len(x) + 1):
            P.add(x[:i])
    term = {p: any(p[i:] in X for i in range(len(p) + 1)) for p in P}
    delta = {}
    for p in P:
        for a in alpha:
            w = p + a
            for i in range(len(w) + 1):
                if w[i:] in P:
                    delta[(p, a)] = w[i:]
                    break
    return P, delta, term


def ac_longest_avoider(X, alpha):
    """Length of the longest word avoiding X, or None if infinitely many avoid it."""
    if "" in X:
        return -1
    P, delta, term = ac_states(X, alpha)
    # longest path in DAG of good states from "" ; detect cycles
    state = {}
    longest = {}

    sys.setrecursionlimit(100000)

    def dfs(p):
        st = state.get(p)
        if st == 1:
            raise ValueError("cycle")
        if st == 2:
            return longest[p]
        state[p] = 1
        best = 0
        for a in alpha:
            q = delta[(p, a)]
            if not term[q]:
                best = max(best, 1 + dfs(q))
        state[p] = 2
        longest[p] = best
        return best

    try:
        # every good state is reachable from "" (it is the longest suffix of itself)
        return dfs("")
    except ValueError:
        return None


def ac_unavoidable(X, alpha):
    return ac_longest_avoider(X, alpha) is not None


# ---------- D-G (Prop. 1.6.7 literal) ----------
def g_unavoidable(X, alpha):
    X = set(X)
    if "" in X:
        return True
    P, delta, term = ac_states(X, alpha)
    # graph on all prefixes; X unavoidable iff every cycle contains a vertex of X,
    # i.e. the graph restricted to P - X is acyclic (only cycles reachable from eps matter;
    # every prefix is reachable from eps).
    V = [p for p in P if p not in X]
    adj = {p: [delta[(p, a)] for a in alpha if delta[(p, a)] not in X] for p in V}
    color = {}

    def has_cycle(u):
        color[u] = 1
        for v in adj[u]:
            c = color.get(v, 0)
            if c == 1:
                return True
            if c == 0 and has_cycle(v):
                return True
        color[u] = 2
        return False

    for v in V:
        if color.get(v, 0) == 0 and has_cycle(v):
            return False
    return True


# ---------- D-D (derivations, Prop. 1.6.11) ----------
def elementary_derivations(X, alpha):
    X = frozenset(X)
    out = []
    # (i) remove v having a proper factor u in X
    for v in X:
        for u in X:
            if u != v and u in factors_of(v):
                out.append(X - {v})
                break
    # (ii) x = y a in X, for each letter b a suffix z of y with z b in X
    for x in X:
        if not x:
            continue
        y = x[:-1]
        ok = all(any(y[i:] + b in X for i in range(len(y) + 1)) for b in alpha)
        if ok:
            out.append((X - {x}) | {y})
    return out


@lru_cache(maxsize=None)
def factors_of(v):
    return frozenset(v[i:j] for i in range(len(v) + 1) for j in range(i, len(v) + 1))


def d_unavoidable(X, alpha):
    start = frozenset(X)
    target = frozenset([""])
    seen = {start}
    frontier = [start]
    while frontier:
        nxt = []
        for S in frontier:
            if S == target:
                return True
            for T in elementary_derivations(S, alpha):
                if T not in seen:
                    seen.add(T)
                    nxt.append(T)
        frontier = nxt
    return False


# ---------- D-P (Prop. 1.6.6) ----------
def is_primitive(u):
    n = len(u)
    return n > 0 and all(not (n % d == 0 and u[:d] * (n // d) == u) for d in range(1, n))


def periodic_has_factor(u, X):
    m = max((len(x) for x in X), default=0)
    s = u * (m // len(u) + 3)
    return any(x in s for x in X)


def p_unavoidable(X, alpha, maxperiod=None):
    if "" in X:
        return True
    if not X:
        return False
    n = max(len(x) for x in X)
    k = len(alpha)
    if maxperiod is None:
        maxperiod = k ** n + n
    for L in range(1, maxperiod + 1):
        for t in itertools.product(alpha, repeat=L):
            u = "".join(t)
            if is_primitive(u) and not periodic_has_factor(u, X):
                return False
    return True


def minimal_unavoidable(X, alpha):
    X = set(X)
    return ac_unavoidable(X, alpha) and all(not ac_unavoidable(X - {x}, alpha) for x in X)


def g_reach_unavoidable(X, alpha):
    """Prop. 1.6.7 graph, read charitably: only cycles reachable from eps along
    vertices not in X (the proof's 'paths from eps')."""
    X = set(X)
    if "" in X:
        return True
    P, delta, term = ac_states(X, alpha)
    color = {}

    def has_cycle(u):
        color[u] = 1
        for a in alpha:
            v = delta[(u, a)]
            if v in X:
                continue
            c = color.get(v, 0)
            if c == 1:
                return True
            if c == 0 and has_cycle(v):
                return True
        color[u] = 2
        return False

    return not has_cycle("")


def d_greedy(X, alpha):
    """Follow any elementary derivation until none applies. Every elementary derivation
    lowers the total length, so this terminates. Reaching {eps} certifies unavoidability
    by Prop. 1.6.10; getting stuck certifies avoidability by Prop. 1.6.11 applied to the
    current (equivalent) set. Returns (verdict, sequence of sets)."""
    S = frozenset(X)
    seq = [S]
    while S != frozenset([""]):
        nxt = elementary_derivations(S, alpha)
        if not nxt:
            return False, seq
        S = min(nxt, key=lambda T: (sum(map(len, T)), sorted(T)))
        seq.append(S)
    return True, seq
