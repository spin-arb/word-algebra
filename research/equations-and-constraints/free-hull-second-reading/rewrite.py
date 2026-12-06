"""Independent implementation of the hull rewriting (own witness search; no code shared with hulls.py).
A step (x, y) with y a proper prefix of x is admissible for 'free' iff a meeting is reachable from the
dangling suffix y^-1 x, and for 'omega' (on a code) iff a cycle is reachable from it."""
def _succ(S, d):
    for z in S:
        if z == d: yield ""
        elif d.startswith(z): yield d[len(z):]
        elif z.startswith(d): yield z[len(d):]

def _reach(S, d0):
    seen, stack = {d0}, [d0]
    while stack:
        d = stack.pop()
        for e in _succ(S, d):
            if e not in seen:
                seen.add(e); stack.append(e)
    return seen

def _has_cycle(S, nodes):
    # nodes: reachable nonempty suffixes (S a code, so "" unreachable); DFS colouring
    colour = {}
    def dfs(u):
        colour[u] = 1
        for v in _succ(S, u):
            if v == "": continue
            c = colour.get(v, 0)
            if c == 1: return True
            if c == 0 and dfs(v): return True
        colour[u] = 2
        return False
    return any(colour.get(u, 0) == 0 and dfs(u) for u in nodes)

def _pairs(S):
    for x in S:
        for y in S:
            if x != y and x.startswith(y):
                yield x, y

def step(S, mode):
    if mode == "ru":
        for x, y in _pairs(S): return x, x[len(y):]
        return None
    for x, y in _pairs(S):
        if "" in _reach(S, x[len(y):]): return x, x[len(y):]
    if mode == "free": return None
    for x, y in _pairs(S):
        if _has_cycle(S, [x[len(y):]]): return x, x[len(y):]
    if mode == "omega": return None
    R = {s[::-1] for s in S}
    st = step(R, "omega")
    if st is None: return None
    x, w = st
    return x[::-1], w[::-1]

def hull(X, mode):
    S = set(X)
    n = 0
    while True:
        st = step(S, mode)
        if st is None: return S, n
        S.discard(st[0]); S.add(st[1]); n += 1
