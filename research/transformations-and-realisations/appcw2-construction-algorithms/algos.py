"""Literal realisations of the construction algorithms of appcw ch. 2.

Each procedure follows the numbered lines of the manuscript pseudo-code
(appcw-ms pp. 104-107, 111-113, 126-127); comments give the line numbers.
States are integers allocated by NewState in creation order, initial = 0.
Counters record exactly the loop iterations named in the complexity proofs.
No oracle code lives here (see oracles.py).
"""


class Undefined(Exception):
    pass


# --------------------------------------------------------------- tries ----

class Trie:
    def __init__(self):
        self.adj = [dict()]          # adj[p]: letter -> state
        self.output = [None]
        self.sl = {}                 # suffix-link table s-ell
        self.initial = 0

    def new_state(self):
        self.adj.append(dict())
        self.output.append(None)
        return len(self.adj) - 1

    def target(self, p, a):
        return self.adj[p].get(a)


def suffix_trie(y, cnt=None):
    """SuffixTrie(y, n), p. 105, with SlowFind."""
    if cnt is None:
        cnt = {}
    cnt.setdefault('slowfind', 0)
    cnt.setdefault('graft', 0)
    n = len(y)
    M = Trie()                                   # 1

    def slow_find(p, i):                         # SlowFind(p, i)
        for k in range(i, n):                    # 1
            if M.target(p, y[k]) is None:        # 2
                return p, k                      # 3
            cnt['slowfind'] += 1
            p = M.target(p, y[k])                # 4
        return p, n                              # 5

    for i in range(n):                           # 2
        fork, k = slow_find(M.initial, i)        # 3
        p = fork                                 # 4
        for j in range(k, n):                    # 5
            q = M.new_state()                    # 6
            M.adj[p][y[j]] = q                   # 7
            cnt['graft'] += 1
            p = q                                # 8
        M.output[p] = i                          # 9
    M.output[M.initial] = n                      # 10
    return M                                     # 11


def suffix_trie_bis(y, cnt=None, snapshots=None):
    """SuffixTrie-bis(y, n), p. 107, with SlowFind-bis, p. 106.

    snapshots, if a dict, receives a deep copy of (adj, output, sl) after
    the insertion of each suffix i (key i)."""
    if cnt is None:
        cnt = {}
    for key in ('outer', 'inner', 'graft', 'root_default'):
        cnt.setdefault(key, 0)
    n = len(y)
    M = Trie()                                   # 1
    sl = M.sl
    sl[M.initial] = M.initial                    # 2

    def slow_find_bis(p, k):                     # SlowFind-bis(p, k)
        while k < n and M.target(p, y[k]) is not None:   # 1
            cnt['outer'] += 1
            q = M.target(p, y[k])                # 2
            e, f = p, q                          # 3
            while e != M.initial and f not in sl:          # 4
                cnt['inner'] += 1
                if e not in sl:
                    raise Undefined('sl[e] undefined at line 5, e=%d' % e)
                t = M.target(sl[e], y[k])
                if t is None:
                    raise Undefined('Target(sl[e], y[k]) undefined at line 5')
                sl[f] = t                        # 5
                e, f = sl[e], sl[f]              # 6
            if f not in sl:                      # 7
                cnt['root_default'] += 1
                sl[f] = M.initial                # 8
            p, k = q, k + 1                      # 9
        return p, k                              # 10

    fork, k = M.initial, 0                       # 3
    for i in range(n):                           # 4
        k = max(k, i)                            # 5
        if fork not in sl:
            raise Undefined('sl[fork] undefined at line 6, fork=%d' % fork)
        fork, k = slow_find_bis(sl[fork], k)     # 6
        p = fork                                 # 7
        for j in range(k, n):                    # 8
            q = M.new_state()                    # 9
            M.adj[p][y[j]] = q                   # 10
            cnt['graft'] += 1
            p = q                                # 11
        M.output[p] = i                          # 12
        if snapshots is not None:
            snapshots[i] = ([dict(d) for d in M.adj], list(M.output), dict(sl))
    M.output[M.initial] = n                      # 13
    return M                                     # 14


# ---------------------------------------------------------- suffix tree ----

class Tree:
    def __init__(self):
        self.adj = [dict()]     # adj[p]: (j, l) -> q   (edge labels as pairs)
        self.parent = [None]
        self.output = [None]
        self.sl = {}
        self.initial = 0

    def new_state(self):
        self.adj.append(dict())
        self.parent.append(None)
        self.output.append(None)
        return len(self.adj) - 1

    def add_edge(self, p, lab, q):
        self.adj[p][lab] = q
        self.parent[q] = p

    def remove_edge(self, p, lab):
        del self.adj[p][lab]

    def label(self, p, q):
        for lab, r in self.adj[p].items():
            if r == q:
                return lab
        raise Undefined('no edge (%d, %d)' % (p, q))


def suffix_tree(y, cnt=None, snapshots=None, events=None, trace=None):
    """SuffixTree(y, n), p. 112, with SlowFindC (p. 112) and FastFind (p. 113).

    Target(p, a) is the state q such that the label of (p, q) begins with a.
    events, if a list, receives ('link', fork, target) and ('split', ...)."""
    if cnt is None:
        cnt = {}
    for key in ('fast_stages', 'fast_calls', 'slow_edges', 'slow_letters',
                'line11', 'splits_fast', 'splits_slow'):
        cnt.setdefault(key, 0)
    n = len(y)
    M = Tree()                                   # 1

    def target(p, a):
        for (j, l), q in M.adj[p].items():
            if y[j] == a:
                return q
        return None

    def slow_find_c(p, k):                       # SlowFindC(p, k)
        while k < n and target(p, y[k]) is not None:     # 1
            cnt['slow_edges'] += 1
            if trace is not None:
                trace.append(('S', k))
            q = target(p, y[k])                  # 2
            j, l = M.label(p, q)                 # 3
            i = j                                # 4
            while True:
                i += 1                           # 5
                k += 1                           # 6
                cnt['slow_letters'] += 1
                if not (i < j + l and k < n and y[i] == y[k]):   # 7
                    break
            if i < j + l:                        # 8
                M.remove_edge(p, (j, l))         # 9
                r = M.new_state()                # 10
                M.add_edge(p, (j, i - j), r)     # 11
                M.add_edge(r, (i, l - i + j), q)  # 12
                cnt['splits_slow'] += 1
                if events is not None:
                    events.append(('split-slow', p, q, r))
                return r, k                      # 13
            p = q                                # 14
        return p, k                              # 15

    def fast_find(r, j, k):                      # FastFind(r, j, k)
        while True:                              # (the tail recursion of line 7)
            if j >= k:                           # 2
                return r                         # 3
            cnt['fast_stages'] += 1
            if trace is not None:
                trace.append(('F', cnt['fast_calls'], j))
            q = target(r, y[j])                  # 4
            if q is None:
                raise Undefined('FastFind: Target undefined')
            jp, l = M.label(r, q)                # 5
            if j + l <= k:                       # 6
                r, j = q, j + l                  # 7
                continue
            M.remove_edge(r, (jp, l))            # 8
            p = M.new_state()                    # 9
            M.add_edge(r, (jp, k - j), p)        # 10
            M.add_edge(p, (jp + k - j, l - k + j), q)   # 11
            cnt['splits_fast'] += 1
            if events is not None:
                events.append(('split-fast', r, q, p))
            return p                             # 12

    sl = M.sl
    sl[M.initial] = M.initial                    # 2
    fork, k = M.initial, 0                       # 3
    for i in range(n):                           # 4
        k = max(i, k)                            # 5
        if fork not in sl:                       # 6
            t = M.parent[fork]                   # 7
            j, l = M.label(t, fork)              # 8
            if t == M.initial:                   # 9
                l = l - 1                        # 10
            if t not in sl:
                raise Undefined('sl[t] undefined at line 11')
            cnt['line11'] += 1
            cnt['fast_calls'] += 1
            sl[fork] = fast_find(sl[t], k - l, k)   # 11
            if events is not None:
                events.append(('link', fork, sl[fork]))
        fork, k = slow_find_c(sl[fork], k)       # 12
        if k < n:                                # 13
            q = M.new_state()                    # 14
            M.add_edge(fork, (k, n - k), q)      # 15
        else:
            q = fork                             # 16
        M.output[q] = i                          # 17
        if snapshots is not None:
            snapshots[i] = ([dict(d) for d in M.adj], list(M.output), dict(sl), fork)
    M.output[M.initial] = n                      # 18
    return M                                     # 19


# ----------------------------------------------------- suffix automaton ----

class SA:
    def __init__(self):
        self.adj = [dict()]
        self.L = [0]
        self.f = [None]
        self.solid = [dict()]       # Boolean-solidity variant (pp. 130-131)
        self.initial = 0
        self.last = 0
        self.terminal = set()

    def new_state(self):
        self.adj.append(dict())
        self.L.append(None)
        self.f.append(None)
        self.solid.append(dict())
        return len(self.adj) - 1


def suffix_automaton(y, cnt=None, after_each=None, matrix=None):
    """SuffixAutomaton(y, n), p. 126, with Extension and Clone, p. 127.

    The Boolean-solidity marks of pp. 130-131 are maintained alongside L
    (first edge created by each of the two loops solid, all others not).
    after_each(M, i) is called after each Extension.
    If matrix is given (a SparseMatrix), every edge operation is mirrored
    into it so that the two representations can be compared (Thm. 2.4.9)."""
    if cnt is None:
        cnt = {}
    for key in ('loop1', 'loop2', 'clones', 'case1', 'case2', 'case3'):
        cnt.setdefault(key, 0)
    M = SA()                                     # 1
    M.L[M.initial] = 0                           # 2
    M.last = M.initial                           # 3

    def set_edge(p, a, q, solid):
        M.adj[p][a] = q
        M.solid[p][a] = solid
        if matrix is not None:
            matrix.set(p, a, q)

    def del_edge(p, a):
        del M.adj[p][a]
        del M.solid[p][a]
        if matrix is not None:
            matrix.unset(p, a)

    def clone_(p, a, q):                         # Clone(p, a, q)
        cnt['clones'] += 1
        clone = M.new_state()                    # 1
        M.L[clone] = M.L[p] + 1                  # 2
        for b, qp in list(M.adj[q].items()):     # 3
            set_edge(clone, b, qp, False)        # 4  (created edges: non-solid)
        M.f[clone] = M.f[q]                      # 5
        M.f[q] = clone                           # 6
        first = True
        while True:
            cnt['loop2'] += 1
            del_edge(p, a)                       # 7
            set_edge(p, a, clone, first)         # 8
            first = False
            p = M.f[p]                           # 9
            if not (p is not None and M.adj[p].get(a) == q):   # 10
                break
        return clone                             # 11

    def extension(a):                            # Extension(a)
        new = M.new_state()                      # 1
        M.L[new] = M.L[M.last] + 1               # 2
        p = M.last                               # 3
        first = True
        while True:
            cnt['loop1'] += 1
            set_edge(p, a, new, first)           # 4
            first = False
            p = M.f[p]                           # 5
            if not (p is not None and M.adj[p].get(a) is None):  # 6
                break
        if p is None:                            # 7
            cnt['case1'] += 1
            M.f[new] = M.initial                 # 8
        else:
            q = M.adj[p][a]                      # 9
            if M.L[p] + 1 == M.L[q]:             # 10
                cnt['case2'] += 1
                M.f[new] = q                     # 11
            else:
                cnt['case3'] += 1
                c = clone_(p, a, q)              # 12
                M.f[new] = c                     # 13
        M.last = new                             # 14

    for i, a in enumerate(y):                    # 4
        extension(a)                             # 6
        if after_each is not None:
            after_each(M, i)
    p = M.last                                   # 7
    while True:
        M.terminal.add(p)                        # 8
        p = M.f[p]                               # 9
        if p is None:                            # 10
            break
    return M                                     # 11


class SparseMatrix:
    """Transition matrix as a sparse table used without initialisation
    (the technique named in the proof of Thm. 2.4.9, p. 132): an entry
    (p, a) is valid iff its slot index s satisfies s < top and back[s] ==
    (p, a).  The arrays are allocated but never cleared; garbage is
    simulated by filling them with arbitrary values."""

    def __init__(self, nstates, alphabet, rng):
        self.alpha = {a: i for i, a in enumerate(sorted(alphabet))}
        self.k = len(self.alpha)
        size = nstates * self.k
        self.val = [rng.randrange(-5, 50) for _ in range(size)]
        self.when = [rng.randrange(0, size + 3) for _ in range(size)]
        self.back = [rng.randrange(0, size + 3) for _ in range(size)]
        self.top = 0
        self.reads = 0
        self.writes = 0

    def _idx(self, p, a):
        return p * self.k + self.alpha[a]

    def _valid(self, x):
        s = self.when[x]
        self.reads += 2
        return 0 <= s < self.top and self.back[s] == x

    def get(self, p, a):
        x = self._idx(p, a)
        if self._valid(x) and self.val[x] is not None:
            self.reads += 1
            return self.val[x]
        return None

    def set(self, p, a, q):
        x = self._idx(p, a)
        if not self._valid(x):
            self.when[x] = self.top
            self.back[self.top] = x
            self.top += 1
            self.writes += 2
        self.val[x] = q
        self.writes += 1

    def unset(self, p, a):
        x = self._idx(p, a)
        if self._valid(x):
            self.val[x] = None
            self.writes += 1
