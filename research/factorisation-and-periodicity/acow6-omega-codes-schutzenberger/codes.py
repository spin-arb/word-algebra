"""Decision procedures for finite sets of words: code, omega-code, Amb_X, sigma_X,
number of infinite words with two factorisations, completeness.

Two independent omega-code tests (dangling-suffix graph; product of prefix automata),
as frozen in LOG.md. Words are Python strings; X is a collection of nonempty strings.
"""
from itertools import product as iproduct


def rev(w):
    return w[::-1]


def revset(X):
    return frozenset(rev(x) for x in X)


def first(X):
    return {x[0] for x in X}


def last(X):
    return {x[-1] for x in X}


def alph(X):
    return set("".join(X))


def is_prefix_code(X):
    X = list(X)
    return not any(x != y and y.startswith(x) for x in X for y in X)


# ---------------------------------------------------------------- method (i)
def dangling(X):
    """Dangling-suffix graph. Returns (starts, edges, eps_reachable).

    starts: list of (y, d) with y = x d, x != y in X, d nonempty (word read so far is y,
    the x-side lags by d). edges: dict d -> list of (d', label) where label is the
    letters by which the frontier advances (empty when the lagging side stays behind).
    """
    X = list(X)
    starts = [(y, y[len(x):]) for x in X for y in X if x != y and y.startswith(x)]
    edges, seen, stack, eps = {}, set(), [d for _, d in starts], False
    while stack:
        d = stack.pop()
        if d in seen:
            continue
        seen.add(d)
        out = []
        for z in X:
            if z == d:
                eps = True
            elif d.startswith(z):
                out.append((d[len(z):], ""))
            elif z.startswith(d):
                out.append((z[len(d):], z[len(d):]))
        edges[d] = out
        stack.extend(n for n, _ in out)
    return starts, edges, eps


def _has_cycle(edges):
    colour = {}
    for s in edges:
        if s in colour:
            continue
        stack = [(s, iter(edges[s]))]
        colour[s] = 1
        while stack:
            node, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                colour[node] = 2
                stack.pop()
                continue
            n = nxt[0]
            c = colour.get(n, 0)
            if c == 1:
                return True
            if c == 0:
                colour[n] = 1
                stack.append((n, iter(edges[n])))
    return False


def is_code(X):
    return not dangling(X)[2]


def is_omega_code_i(X):
    starts, edges, eps = dangling(X)
    return (not eps) and not _has_cycle(edges)


# ---------------------------------------------------------------- method (ii)
def _star_step(X, p, a):
    """Prefix automaton of X^omega: state p = proper prefix of a word of X ('' boundary)."""
    q = p + a
    out = set()
    if any(x.startswith(q) and x != q for x in X):
        out.add(q)
    if q in X:
        out.add("")
    return out


def _forced_step(X, st, a):
    """State st = (forced, p): forced is the unread rest of the initial word."""
    forced, p = st
    if forced:
        if forced[0] != a:
            return set()
        rest = forced[1:]
        return {(rest, "")} if rest else {("", "")}
    return {("", q) for q in _star_step(X, p, a)}


def amb_automaton(X, x, y):
    """Product automaton for Amb = Pref(xX^w) ∩ Pref(yX^w); returns (start, delta)."""
    A = sorted(alph(X))
    start = ((x, ""), (y, ""))
    delta, stack, seen = {}, [start], {start}
    while stack:
        s = stack.pop()
        delta[s] = {}
        for a in A:
            n1 = _forced_step(X, s[0], a)
            n2 = _forced_step(X, s[1], a)
            nxt = [(u, v) for u in n1 for v in n2]
            delta[s][a] = nxt
            for n in nxt:
                if n not in seen:
                    seen.add(n)
                    stack.append(n)
    return start, delta


def _nfa_has_cycle(start, delta):
    edges = {s: [(n, "") for a in delta[s] for n in delta[s][a]] for s in delta}
    # restrict to reachable from start (delta built by reachability already)
    return _has_cycle(edges)


def is_omega_code_ii(X):
    if not is_code(X):
        return False
    X = list(X)
    for x in X:
        for y in X:
            if x < y:  # unordered pairs
                s, d = amb_automaton(set(X), x, y)
                if _nfa_has_cycle(s, d):
                    return False
    return True


def is_omega_code(X):
    a, b = is_omega_code_i(X), is_omega_code_ii(X)
    assert a == b, ("omega-code methods disagree", sorted(X), a, b)
    return a


def is_zeta_code(X):
    return is_omega_code(X) and is_omega_code(revset(X))


def subset_chain(start, delta):
    """Subset construction of an all-accepting NFA. Returns (branches, infinite, word)
    where branches is True iff some reachable subset has two letters with nonempty
    successors; if not branching, word = (prefix, period) of the unique maximal word
    (period '' if finite)."""
    cur = frozenset([start])
    seen, letters, branches = {}, [], False
    while True:
        if cur in seen:
            i = seen[cur]
            return False, True, ("".join(letters[:i]), "".join(letters[i:]))
        seen[cur] = len(letters)
        succ = {}
        for s in cur:
            for a, ns in delta[s].items():
                if ns:
                    succ.setdefault(a, set()).update(ns)
        if len(succ) > 1:
            return True, None, None
        if not succ:
            return False, False, ("".join(letters), "")
        (a, ns), = succ.items()
        letters.append(a)
        cur = frozenset(ns)


def amb_words(X, x, y, maxlen):
    """All words of Amb_X up to maxlen (finite-word definition), by the product NFA."""
    s, d = amb_automaton(set(X), x, y)
    out, layer = {""}, {("", frozenset([s]))}
    for _ in range(maxlen):
        nl = set()
        for w, S in layer:
            succ = {}
            for st in S:
                for a, ns in d[st].items():
                    if ns:
                        succ.setdefault(a, set()).update(ns)
            for a, ns in succ.items():
                nl.add((w + a, frozenset(ns)))
        layer = nl
        out |= {w for w, _ in nl}
    return out


# --------------------------------------- infinite words with two factorisations
def ambiguous_infinite_nfa(X):
    """Letter NFA (with epsilon edges) whose infinite runs spell exactly the infinite
    words with two X-factorisations that begin with distinct words (X a code).
    Nodes: ('S',) start, ('d', d) dangling state, ('c', id, i) chain nodes."""
    starts, edges, eps = dangling(X)
    assert not eps
    nfa = {}  # node -> list of (label or '', node)
    cid = [0]

    def chain(src, label, dst):
        if not label:
            nfa.setdefault(src, []).append(("", dst))
            return
        prev = src
        for i, a in enumerate(label):
            nxt = dst if i == len(label) - 1 else ("c", cid[0], i)
            nfa.setdefault(prev, []).append((a, nxt))
            prev = nxt
        cid[0] += 1

    S = ("S",)
    nfa[S] = []
    for y, d in starts:
        chain(S, y, ("d", d))
    for d, out in edges.items():
        nfa.setdefault(("d", d), [])
        for d2, lab in out:
            chain(("d", d), lab, ("d", d2))
    for v in list(nfa):
        for _, n in nfa[v]:
            nfa.setdefault(n, [])
    # trim: keep nodes that can reach a cycle
    nodes = list(nfa)
    live = set()
    # nodes on cycles: Tarjan-free approach via repeated pruning of nodes with no live succ
    alive = set(nodes)
    changed = True
    while changed:
        changed = False
        for v in list(alive):
            if not any(n in alive for _, n in nfa[v]):
                alive.discard(v)
                changed = True
    live = alive
    trimmed = {v: [(a, n) for a, n in nfa[v] if n in live] for v in live}
    return S, trimmed


def _eclose(nfa, S):
    S, stack = set(S), list(S)
    while stack:
        v = stack.pop()
        for a, n in nfa.get(v, []):
            if a == "" and n not in S:
                S.add(n)
                stack.append(n)
    return frozenset(S)


def ambiguous_infinite_words(X):
    """Returns ('none'|'one'|'many', word) where word=(prefix, period) when 'one'."""
    S, nfa = ambiguous_infinite_nfa(X)
    if S not in nfa:
        return "none", None
    cur = _eclose(nfa, {S})
    seen, letters = {}, []
    while True:
        if cur in seen:
            i = seen[cur]
            return "one", ("".join(letters[:i]), "".join(letters[i:]))
        seen[cur] = len(letters)
        succ = {}
        for v in cur:
            for a, n in nfa[v]:
                if a:
                    succ.setdefault(a, set()).add(n)
        if len(succ) > 1:
            return "many", None
        assert succ, "trimmed NFA has a dead subset"
        (a, ns), = succ.items()
        letters.append(a)
        cur = _eclose(nfa, ns)


# ---------------------------------------------------------- words and periods
def primitive_root(w):
    n = len(w)
    for q in range(1, n + 1):
        if n % q == 0 and w[:q] * (n // q) == w:
            return w[:q]


def normalise_up(prefix, period):
    """Return (prefix, primitive period) with the shortest prefix for u v^omega."""
    v = primitive_root(period)
    u = prefix
    while u and u[-1] == v[-1]:
        u, v = u[:-1], v[-1] + v[:-1]
    return u, v


def is_purely_periodic(prefix, period):
    return normalise_up(prefix, period)[0] == ""


def in_star(w, X):
    ok = [True] + [False] * len(w)
    for i in range(1, len(w) + 1):
        ok[i] = any(ok[i - len(x)] and w[i - len(x):i] == x for x in X if len(x) <= i)
    return ok[len(w)]


def some_power_in_star(p, X):
    """Is p^k in X* for some k >= 1?  Subset iteration of the X* automaton on p."""
    cur, seen = frozenset([""]), set()
    while True:
        for a in p:
            nxt = set()
            for s in cur:
                nxt |= _star_step(X, s, a)
            cur = frozenset(nxt)
        if "" in cur:
            return True
        if not cur or cur in seen:
            return False
        seen.add(cur)


def star_words(X, maxlen):
    out, layer = {""}, {""}
    while layer:
        nl = {w + x for w in layer for x in X if len(w + x) <= maxlen}
        nl -= out
        out |= nl
        layer = nl
    return out


def lcp(u, v):
    i = 0
    while i < len(u) and i < len(v) and u[i] == v[i]:
        i += 1
    return u[:i]


# --------------------------------------------------------------- completeness
def is_complete(X, A):
    """Every word over A is a factor of X* (X finite, nonempty)."""
    X = set(X)
    states = {""} | {x[:i] for x in X for i in range(1, len(x))}
    cur = frozenset(states)
    seen, stack = {cur}, [cur]
    while stack:
        S = stack.pop()
        for a in A:
            nxt = set()
            for p in S:
                nxt |= _star_step(X, p, a)
            nxt = frozenset(nxt)
            if not nxt:
                return False
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return True


def kraft(X, k):
    from fractions import Fraction
    return sum(Fraction(1, k ** len(x)) for x in X)


# ------------------------------------------------- factorisations of x^omega
def periodic_factorisations_ge2(w, X):
    """Does w^omega have at least two X-factorisations?"""
    X = set(X)
    n = len(w)
    # state (pos mod n, partial p) ; edge on reading letter w[pos]
    def succ(st):
        i, p = st
        return [((i + 1) % n, q) for q in _star_step(X, p, w[i])]
    start = (0, "")
    graph, stack = {}, [start]
    while stack:
        s = stack.pop()
        if s in graph:
            continue
        graph[s] = succ(s)
        stack.extend(graph[s])
    alive = set(graph)
    changed = True
    while changed:
        changed = False
        for v in list(alive):
            if not any(n in alive for n in graph[v]):
                alive.discard(v)
                changed = True
    if start not in alive:
        return False  # no factorisation at all
    seen, stack = set(), [start]
    while stack:
        s = stack.pop()
        if s in seen:
            continue
        seen.add(s)
        live_succ = [t for t in graph[s] if t in alive]
        if len(live_succ) > 1:
            return True
        stack.extend(live_succ)
    return False


def words(A, n):
    return ["".join(t) for t in iproduct(A, repeat=n)]


def all_words(A, maxlen, minlen=1):
    out = []
    for n in range(minlen, maxlen + 1):
        out += words(A, n)
    return out
