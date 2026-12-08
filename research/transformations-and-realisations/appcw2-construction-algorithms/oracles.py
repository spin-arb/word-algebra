"""Independent oracles: everything is derived from the factor set of y,
never from an on-line construction (frozen rule R1)."""


def factors(y):
    n = len(y)
    return {y[i:j] for i in range(n + 1) for j in range(i, n + 1)}


def trie_words(adj, root=0):
    """Map state -> label of its path from the root, for a trie whose
    adj[p] is letter -> state."""
    word = {root: ''}
    stack = [root]
    while stack:
        p = stack.pop()
        for a, q in adj[p].items():
            if q in word:
                raise AssertionError('not a tree')
            word[q] = word[p] + a
            stack.append(q)
    return word


def tree_words(y, adj, root=0):
    """Same for a compact tree with labels (j, l)."""
    word = {root: ''}
    stack = [root]
    while stack:
        p = stack.pop()
        for (j, l), q in adj[p].items():
            if q in word:
                raise AssertionError('not a tree')
            if l < 1 or j < 0 or j + l > len(y):
                raise AssertionError('bad label %r' % ((j, l),))
            word[q] = word[p] + y[j:j + l]
            stack.append(q)
    return word


def right_ext(y, F):
    ext = {u: set() for u in F}
    for u in F:
        if u:
            ext[u[:-1]].add(u[-1])
    return ext


def trie_forks(y, F=None):
    """Forks of T(y) (p. 103): out-degree >= 2, or out-degree 1 and terminal."""
    if F is None:
        F = factors(y)
    ext = right_ext(y, F)
    suff = {y[i:] for i in range(len(y) + 1)}
    return {u for u in F if len(ext[u]) >= 2 or (len(ext[u]) == 1 and u in suff)}


def compact_nodes(y, F=None):
    """Nodes of S(y): the initial state, the forks and the terminal nodes."""
    if F is None:
        F = factors(y)
    suff = {y[i:] for i in range(len(y) + 1)}
    return trie_forks(y, F) | suff | {''}


def minimal_suffix_automaton(y):
    """Moore minimisation of the suffix trie T(y) (accepting = suffixes).
    Returns (cls, trans, terminal, initial) with cls: factor -> class id."""
    F = sorted(factors(y), key=lambda u: (len(u), u))
    suff = {y[i:] for i in range(len(y) + 1)}
    alphabet = sorted(set(y))
    Fs = set(F)
    cls = {u: (1 if u in suff else 0) for u in F}
    while True:
        sig = {}
        new = {}
        for u in F:
            key = (cls[u],) + tuple(cls.get(u + a, -1) if (u + a) in Fs else -1
                                    for a in alphabet)
            if key not in sig:
                sig[key] = len(sig)
            new[u] = sig[key]
        if len(set(new.values())) == len(set(cls.values())):
            cls = new
            break
        cls = new
    trans = {}
    for u in F:
        for a in alphabet:
            if u + a in Fs:
                trans[(cls[u], a)] = cls[u + a]
    terminal = {cls[u] for u in suff}
    return cls, trans, terminal, cls['']


def canon(initial, trans_of, terminal_set):
    """Canonical BFS numbering of a deterministic accessible automaton.
    trans_of(p) -> sorted list of (a, q)."""
    order = {initial: 0}
    queue = [initial]
    edges = []
    for p in queue:
        for a, q in trans_of(p):
            if q not in order:
                order[q] = len(order)
                queue.append(q)
            edges.append((order[p], a, order[q]))
    term = sorted(order[p] for p in terminal_set if p in order)
    return len(order), sorted(edges), term, order
