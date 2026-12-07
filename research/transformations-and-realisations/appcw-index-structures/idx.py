"""Suffix index structures of a word, computed two independent ways.

Words are tuples (or strings) over small integer/char alphabets.  Nothing here
is transcribed from the source; definitions follow appcw-ms ch. 2 as restated
in LOG.md.

(a) by definition: the right-context congruence of Suff(y) is computed from the
    explicit set of end positions of every factor (u ~ v iff they have the same
    set of end positions, equivalently the same right context in Suff(y));
(b) by the standard on-line (letter-by-letter) suffix automaton construction
    with suffix links and cloning, written independently of (a).
"""
from collections import defaultdict


def factors(y):
    n = len(y)
    return {y[i:j] for i in range(n + 1) for j in range(i, n + 1)}


def endpos(y):
    """factor -> frozenset of end positions (index of last letter; -1 for eps
    stands for 'all cut points' so eps gets the set of every cut 0..n)."""
    n = len(y)
    d = defaultdict(set)
    for j in range(n + 1):  # cut point j: prefix y[:j]
        for i in range(j + 1):
            d[y[i:j]].add(j)
    return {u: frozenset(s) for u, s in d.items()}


# ---------- (a) suffix automaton by definition ----------
def sa_by_definition(y):
    ep = endpos(y)
    cls = {}  # endpos set -> state id
    state_of = {}
    for u in sorted(ep, key=len):
        s = ep[u]
        if s not in cls:
            cls[s] = len(cls)
        state_of[u] = cls[s]
    edges = set()
    alph = sorted(set(y))
    for u in ep:
        for a in alph:
            ua = u + (a if isinstance(y, str) else (a,))
            if ua in ep:
                edges.add((state_of[u], a, state_of[ua]))
    n = len(y)
    terminal = {state_of[y[i:]] for i in range(n + 1)}
    return {
        "states": len(cls),
        "edges": edges,
        "terminal": terminal,
        "init": state_of[y[:0]],
        "state_of": state_of,
    }


# ---------- (b) on-line construction ----------
def sa_online(y):
    nxt = [dict()]
    link = [-1]
    length = [0]
    last = 0
    for c in y:
        cur = len(nxt)
        nxt.append({})
        length.append(length[last] + 1)
        link.append(0)
        p = last
        while p != -1 and c not in nxt[p]:
            nxt[p][c] = cur
            p = link[p]
        if p != -1:
            q = nxt[p][c]
            if length[p] + 1 == length[q]:
                link[cur] = q
            else:
                cl = len(nxt)
                nxt.append(dict(nxt[q]))
                length.append(length[p] + 1)
                link.append(link[q])
                while p != -1 and nxt[p].get(c) == q:
                    nxt[p][c] = cl
                    p = link[p]
                link[q] = cl
                link[cur] = cl
        last = cur
    terminal = set()
    p = last
    while p != -1:
        terminal.add(p)
        p = link[p]
    edges = {(p, a, q) for p in range(len(nxt)) for a, q in nxt[p].items()}
    return {
        "states": len(nxt),
        "edges": edges,
        "terminal": terminal,
        "init": 0,
        "nxt": nxt,
        "link": link,
        "len": length,
        "last": last,
    }


def canon(aut):
    """Canonical form of an accessible deterministic automaton (BFS order on
    sorted letters) for isomorphism testing."""
    adj = defaultdict(dict)
    for p, a, q in aut["edges"]:
        adj[p][a] = q
    order = {aut["init"]: 0}
    queue = [aut["init"]]
    out = []
    for p in queue:
        for a in sorted(adj[p]):
            q = adj[p][a]
            if q not in order:
                order[q] = len(order)
                queue.append(q)
            out.append((order[p], a, order[q]))
    term = sorted(order[t] for t in aut["terminal"])
    return (len(order), tuple(out), tuple(term))


# ---------- suffix trie, suffix tree, compactions ----------
def trie_stats(y):
    """Suffix trie T(y): nodes = factors.  Returns node count, fork count,
    compact suffix tree S(y) node count (forks + terminal nodes; nodes of
    out-degree 1 that are not terminal are removed)."""
    F = factors(y)
    n = len(y)
    suff = {y[i:] for i in range(n + 1)}
    outdeg = defaultdict(int)
    for u in F:
        if len(u) > 0:
            outdeg[u[:-1]] += 1
    forks = [u for u in F if outdeg[u] >= 2 or (outdeg[u] == 1 and u in suff)]
    snodes = [u for u in F if u in suff or outdeg[u] != 1]
    return {"trie": len(F), "forks": len(forks), "stree": len(snodes)}


def stree_by_compaction(y):
    """Independent route: build the trie as nested dicts by inserting suffixes,
    then compact by walking unary non-terminal chains."""
    root = {}
    term = {}
    n = len(y)
    for i in range(n + 1):
        node = root
        for c in y[i:]:
            node = node.setdefault(c, {})
        term[id(node)] = True
    count = 0
    edges = 0
    stack = [root]
    while stack:
        node = stack.pop()
        count += 1
        for c, child in node.items():
            edges += 1
            while len(child) == 1 and id(child) not in term:
                child = next(iter(child.values()))
            stack.append(child)
    return {"nodes": count, "edges": edges}


def compact_sa(aut):
    """Compact suffix automaton from a suffix automaton: keep initial, terminal
    and states of out-degree != 1; compress unary chains."""
    adj = defaultdict(dict)
    for p, a, q in aut["edges"]:
        adj[p][a] = q
    allstates = {aut["init"]} | {p for p, _, _ in aut["edges"]} | {q for _, _, q in aut["edges"]}
    keep = {p for p in allstates if p == aut["init"] or p in aut["terminal"] or len(adj[p]) != 1}
    cedges = set()
    for p in keep:
        for a, q in adj[p].items():
            while q not in keep:
                q = next(iter(adj[q].values()))
            cedges.add((p, a, q))
    return {"states": len(keep), "edges": len(cedges)}


def compact_sa_by_minimising_stree(y):
    """Independent route to AC(y): nodes of S(y) (forks and suffixes of the
    trie) identified when their right contexts in Suff(y) coincide; edges are
    (class, first letter) pairs."""
    n = len(y)
    F = factors(y)
    suff = [y[i:] for i in range(n + 1)]
    suffset = set(suff)
    outdeg = defaultdict(set)
    for u in F:
        if u:
            outdeg[u[:-1]].add(u[-1])
    snodes = [u for u in F if u in suffset or len(outdeg[u]) != 1]

    def ctx(u):
        k = len(u)
        return frozenset(s[k:] for s in suff if s[:k] == u)

    classes = {}
    for u in snodes:
        classes.setdefault(ctx(u), set()).add(u)
    edges = set()
    for c, members in classes.items():
        for u in members:
            for a in outdeg[u]:
                edges.add((c, a))
    return {"states": len(classes), "edges": len(edges)}


def minimal_forbidden(y, alphabet):
    """I(y) by direct enumeration: words a u b (or single letters) not factors
    of y whose maximal proper prefix and suffix are factors."""
    F = factors(y)
    one = (lambda a: a) if isinstance(y, str) else (lambda a: (a,))
    res = set()
    for a in alphabet:
        if one(a) not in F:
            res.add(one(a))
    for u in F:
        for a in alphabet:
            ua = u + one(a)
            if ua in F:
                continue
            if len(ua) >= 2 and ua[1:] in F and ua[:-1] in F:
                res.add(ua)
    return res


def factor_automaton_size(y):
    """Minimal DFA of Fact(y) (no sink): states = classes of factors under
    equality of u^{-1}Fact(y); edges between classes."""
    F = factors(y)
    Fl = list(F)

    def ctx(u):
        k = len(u)
        return frozenset(f[k:] for f in Fl if f[:k] == u)

    cls = {}
    sid = {}
    for u in F:
        c = ctx(u)
        sid[u] = cls.setdefault(c, len(cls))
    alph = sorted(set(y))
    one = (lambda a: a) if isinstance(y, str) else (lambda a: (a,))
    edges = set()
    for u in F:
        for a in alph:
            if u + one(a) in F:
                edges.add((sid[u], a, sid[u + one(a)]))
    return {"states": len(cls), "edges": edges, "sid": sid}


def position_tree_size(y):
    """Position tree (pruned suffix trie) under the reading recorded in LOG.md:
    eps plus every factor whose longest proper prefix occurs at least twice."""
    n = len(y)
    occ = defaultdict(int)
    for i in range(n):
        for j in range(i, n + 1):
            occ[y[i:j]] += 1
    occ[y[:0]] = n + 1  # the empty word occurs at every cut point
    F = factors(y)
    return sum(1 for u in F if len(u) == 0 or occ[u[:-1]] >= 2)
