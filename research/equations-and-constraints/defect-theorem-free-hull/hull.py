"""Exact reference implementation: the free hull of a finite set of words, computed by flattening.

Words are Python strings; the empty word is ''. Standard library only.

Operations
- completion(w, Y)      -> (q, r) with q, r tuples over Y and w*prod(q) == prod(r), or None
- defect_step(Y)        -> (y, y2, w, q, r) with y2 == y + w, w != '', y + w*q == y2 ... a relation, or None
- is_code(Y)            -> bool (Y finite subset of A+)
- free_hull(X)          -> (Y, trace): Y the base of the free hull of X, trace the certified steps
- factorise(x, Y)       -> the unique Y-factorisation of x (Y a code), or None
- hull_factorisation(X) -> (Y, phi, Z): X = phi(Z), phi: B -> Y bijective, Z hull-full over B
- dependency_components(X) -> connected components of the dependency graph G_X (acow Prop 6.2.3)
"""
from collections import deque


def _prod(ws):
    return "".join(ws)


def completion(w, Y):
    """Find q, r in Y* (as tuples of words of Y) with w + prod(q) == prod(r), r nonempty.

    Breadth-first search over states (side, d): one side is ahead of the other by the word d.
    side 'L' means the left product (w q) is ahead; 'R' means the right product r is ahead.
    Every reachable d is a suffix of w or of a word of Y, so the search is finite.
    Returns the shortest witness found (by number of steps), or None.
    """
    Y = sorted(set(Y))
    if w == "":
        return ((), ())
    start = ("L", w)
    parent = {start: None}
    dq = deque([start])
    while dq:
        side, d = dq.popleft()
        for y in Y:
            # the side that is behind appends y
            if y.startswith(d):          # behind side overtakes or ties
                nd = y[len(d):]
                nside = "R" if side == "L" else "L"
                if nd == "":
                    nstate = ("E", "")
                else:
                    nstate = (nside, nd)
            elif d.startswith(y):        # behind side stays behind
                nstate = (side, d[len(y):])
            else:
                continue
            if nstate in parent:
                continue
            parent[nstate] = ((side, d), y)
            if nstate[0] == "E":
                return _reconstruct(parent, nstate, w)
            dq.append(nstate)
    return None


def _reconstruct(parent, state, w):
    moves = []
    while parent[state] is not None:
        prev, y = parent[state]
        moves.append((prev[0], y))
        state = prev
    moves.reverse()
    q, r = [], []
    for side, y in moves:
        # the behind side appended y: if left was ahead, right appended, and vice versa
        (r if side == "L" else q).append(y)
    assert w + _prod(q) == _prod(r), (w, q, r)
    return tuple(q), tuple(r)


def defect_step(Y):
    """A certified non-code witness: y, y2 in Y, y2 = y w (w != ''), and q, r in Y* with w q = r.

    Then y r = y2 q is a nontrivial relation over Y (first factors y != y2).  Returns None iff Y is
    a code (Theorem H2 of the record).
    """
    Ys = sorted(set(Y), key=lambda s: (len(s), s))
    for y in Ys:
        for y2 in Ys:
            if y2 != y and y2.startswith(y):
                w = y2[len(y):]
                c = completion(w, Ys)
                if c is not None:
                    q, r = c
                    assert y + _prod(r) == y2 + _prod(q)
                    return (y, y2, w, q, r)
    return None


def is_code(Y):
    Y = set(Y)
    assert "" not in Y
    return defect_step(Y) is None


def free_hull(X):
    """Flattening: while Y is not a code, replace y2 = y w by w.  Returns (base, trace).

    Each trace entry (y, y2, w, q, r) certifies, by stability (cow Prop 1.2.3), that w lies in every
    free submonoid containing the current Y: p = y, p w = y2 and w q = prod(r) all lie in it, and
    q lies in it.
    """
    Y = set(x for x in X if x != "")
    trace = []
    while True:
        s = defect_step(Y)
        if s is None:
            return frozenset(Y), trace
        y, y2, w, q, r = s
        trace.append(s)
        Y.discard(y2)
        Y.add(w)


def factorise(x, Y):
    """All Y-factorisations of x (as a list of tuples); for a code there is at most one."""
    Y = set(Y)
    n = len(x)
    ways = [[] for _ in range(n + 1)]
    ways[0] = [()]
    for i in range(n):
        if not ways[i]:
            continue
        for y in Y:
            if x.startswith(y, i):
                for f in ways[i]:
                    ways[i + len(y)].append(f + (y,))
        if len(ways[n]) > 4:
            pass
    return ways[n]


def hull_factorisation(X, letters="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    """X = phi(Z) with Y = base of the free hull, phi: B -> Y a bijection, Z subset of B+.

    B is named in shortlex order of Y so that the output is canonical.
    """
    Y, _ = free_hull(X)
    Ys = sorted(Y, key=lambda s: (len(s), s))
    phi = {letters[i]: y for i, y in enumerate(Ys)}
    inv = {y: b for b, y in phi.items()}
    Z = set()
    for x in X:
        fs = factorise(x, Y)
        assert len(fs) == 1
        Z.add("".join(inv[y] for y in fs[0]))
    return Y, phi, frozenset(Z)


def apply_morphism(theta, w):
    return "".join(theta[c] for c in w)


def dependency_components(X):
    """Components of G_X: edge x -- x2 iff x z = x2 z2 for some z, z2 in X*."""
    Xs = sorted(set(X))
    par = {x: x for x in Xs}

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a

    for x in Xs:
        for x2 in Xs:
            if x2 != x and x2.startswith(x):
                if completion(x2[len(x):], Xs) is not None:
                    par[find(x)] = find(x2)
    comps = {}
    for x in Xs:
        comps.setdefault(find(x), []).append(x)
    return sorted(comps.values())


def rank(X):
    return len(free_hull(X)[0])
