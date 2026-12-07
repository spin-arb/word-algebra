"""Index operations on suffix structures and forbidden-word automata
(appcw-ms ch. 2, sections 2.6-2.7), each checked against a brute-force oracle.

Definitions are restated in LOG.md; no source text or code is transcribed.
Positions are 0-based left positions, as in the source.
Words are Python strings over small alphabets.
"""
from collections import deque
from functools import lru_cache
import itertools


# ---------------------------------------------------------------- oracle
def occurrences(y):
    """factor -> sorted list of left positions (every factor, eps included)."""
    occ = {}
    n = len(y)
    for i in range(n + 1):
        for j in range(i, n + 1):
            occ.setdefault(y[i:j], []).append(i)
    return occ


def minimal_forbidden(y, alphabet):
    """I(y) by its definition: non-factors all of whose proper factors are
    factors. A minimal forbidden word has length <= |y| + 1, so the candidates
    are a.u and u.b over factors u."""
    F = set(occurrences(y))
    out = set()
    for u in F:
        for a in alphabet:
            w = a + u
            if w not in F and w[:-1] in F and w[1:] in F:
                out.add(w)
    return out


# ---------------------------------------------------------- suffix automaton
class SA:
    """On-line suffix automaton A(y): states 0..m-1, 0 initial; nxt[p] dict;
    link[p] the suffix link f; ln[p] the length of the longest word of p."""

    def __init__(self, y):
        self.y = y
        self.nxt = [dict()]
        self.link = [-1]
        self.ln = [0]
        last = 0
        for a in y:
            cur = self._new(self.ln[last] + 1)
            p = last
            while p != -1 and a not in self.nxt[p]:
                self.nxt[p][a] = cur
                p = self.link[p]
            if p == -1:
                self.link[cur] = 0
            else:
                q = self.nxt[p][a]
                if self.ln[p] + 1 == self.ln[q]:
                    self.link[cur] = q
                else:
                    c = self._new(self.ln[p] + 1)
                    self.nxt[c] = dict(self.nxt[q])
                    self.link[c] = self.link[q]
                    while p != -1 and self.nxt[p].get(a) == q:
                        self.nxt[p][a] = c
                        p = self.link[p]
                    self.link[q] = c
                    self.link[cur] = c
            last = cur
        self.terminal = set()
        p = last
        while p != -1:
            self.terminal.add(p)
            p = self.link[p]

    def _new(self, length):
        self.nxt.append(dict())
        self.link.append(-1)
        self.ln.append(length)
        return len(self.nxt) - 1

    def run(self, u, start=0):
        p = start
        for a in u:
            p = self.nxt[p].get(a)
            if p is None:
                return None
        return p

    def edges(self):
        """(p, label, q) with label a word (length 1 here)."""
        return [(p, a, q) for p, d in enumerate(self.nxt) for a, q in d.items()]


class Compact:
    """A_C(y): keep the initial state, terminal states and forks (out-degree
    >= 2) of A(y); every other state is non-terminal of out-degree 1 and is
    absorbed into a maximal unary path. Edge labels are words (stored here
    explicitly; the source stores (position, length) pairs into y)."""

    def __init__(self, sa):
        self.sa = sa
        keep = {0} | sa.terminal | {p for p, d in enumerate(sa.nxt) if len(d) >= 2}
        self.keep = keep
        self.out = {p: {} for p in keep}
        for p in keep:
            for a, q in sa.nxt[p].items():
                lab = a
                while q not in keep:
                    (b, q2), = sa.nxt[q].items()
                    lab += b
                    q = q2
                self.out[p][a] = (lab, q)
        self.terminal = sa.terminal

    def end(self, x):
        """end(initial, x): the state reached at or just after x, and the
        overshoot w (x w labels a path from the initial state to it)."""
        p, i = 0, 0
        while i < len(x):
            e = self.out[p].get(x[i])
            if e is None:
                return None
            lab, q = e
            k = min(len(lab), len(x) - i)
            if lab[:k] != x[i:i + k]:
                return None
            i += k
            p = q
            if k < len(lab):
                return p, lab[k:]
        return p, ""

    def longest_prefix_factor(self, x):
        p, i = 0, 0
        while i < len(x):
            e = self.out[p].get(x[i])
            if e is None:
                return x[:i]
            lab, q = e
            k = 0
            while k < len(lab) and i + k < len(x) and lab[k] == x[i + k]:
                k += 1
            if k < len(lab):
                return x[:i + k]
            i += k
            p = q
        return x


# ------------------------------------------------------ section 2.6 tables
def tables(out, terminal):
    """LC, SC, NB, CS on a structure given as out[p] = {a: (label, q)}.
    The recurrences are those of the proof of Prop. 2.6.2 and p. 140,
    with an edge's length the length of its label."""
    LC, SC, NB, CS = {}, {}, {}, {}

    order = []
    seen = set()

    def dfs(p):  # post-order, iterative to avoid recursion limits
        stack = [(p, iter(out[p].values()))]
        seen.add(p)
        while stack:
            s, it = stack[-1]
            for lab, q in it:
                if q not in seen:
                    seen.add(q)
                    stack.append((q, iter(out[q].values())))
                    break
            else:
                stack.pop()
                order.append(s)

    dfs(0)
    for p in order:
        es = list(out[p].values())
        if not es:
            LC[p] = 0
            CS[p] = 1
        else:
            LC[p] = max(len(l) + LC[q] for l, q in es)
            CS[p] = 1 + sum(len(l) - 1 + CS[q] for l, q in es)
        if p in terminal:
            SC[p] = 0
            NB[p] = 1 + sum(NB[q] for l, q in es)
        else:
            SC[p] = min(len(l) + SC[q] for l, q in es)
            NB[p] = sum(NB[q] for l, q in es)
    return LC, SC, NB, CS


def sa_out(sa):
    return {p: {a: (a, q) for a, q in d.items()} for p, d in enumerate(sa.nxt)}


def list_positions(out, terminal, p, n, xw_len):
    """Prop. 2.6.3 traversal from p: every path to a terminal state of total
    label length l gives the occurrence |y| - l - |xw|. Returns (positions,
    edges traversed)."""
    res, cost = [], 0
    stack = [(p, 0)]
    while stack:
        s, l = stack.pop()
        if s in terminal:
            res.append(n - l - xw_len)
        for lab, q in out[s].values():
            cost += 1
            stack.append((q, l + len(lab)))
    return sorted(res), cost


# ----------------------------------------------- transducer of positions
def position_transducer(sa):
    """T(y): edge (p, a, q) gets output LC[p] - LC[q] - 1; terminal state p
    gets output LC[p] (p. 141-142)."""
    LC, _, _, _ = tables(sa_out(sa), sa.terminal)
    edge_out = {(p, a): LC[p] - LC[q] - 1 for p, d in enumerate(sa.nxt) for a, q in d.items()}
    term_out = {p: LC[p] for p in sa.terminal}
    return edge_out, term_out, LC


def transduce(sa, edge_out, u):
    p, s = 0, 0
    for a in u:
        s += edge_out[(p, a)]
        p = sa.nxt[p][a]
    return p, s


# ------------------------------------------------ section 2.7.1 regularities
def is_fork(sa, p):
    d = len(sa.nxt[p])
    return d >= 2 or (d >= 1 and p in sa.terminal)


def longest_repeat_by_fork(sa):
    """Deepest fork (maximal ln) of A(y) (p. 143)."""
    best = max((sa.ln[p] for p in range(len(sa.nxt)) if is_fork(sa, p)), default=None)
    return best


def longest_k_repeat_by_nb(sa, NB, k):
    return max((sa.ln[p] for p in NB if NB[p] >= k), default=None)


def shortest_word_depth(sa):
    """BFS distance from the initial state = length of the shortest word of
    each state."""
    dist = {0: 0}
    dq = deque([0])
    while dq:
        p = dq.popleft()
        for a in sorted(sa.nxt[p]):
            q = sa.nxt[p][a]
            if q not in dist:
                dist[q] = dist[p] + 1
                dq.append(q)
    return dist


def marker_by_automaton(sa, NB, k):
    """Closest state to the initial state with fewer than k accepting paths
    (p. 144); returns the length of a shortest marker among factors."""
    dist = shortest_word_depth(sa)
    c = [dist[p] for p in NB if NB[p] < k]
    return min(c) if c else None


# ------------------------------------------------ section 2.7.2 ForbiddenWords
def forbidden_words_trie(sa, alphabet):
    """Algorithm ForbiddenWords (p. 145), restated: breadth-first traversal of
    A(y); trie M with a node per state of A(y) on the BFS spanning tree, plus a
    terminal leaf for every (p, a) with delta(p, a) undefined and (p initial or
    delta(f[p], a) defined). Returns (children, terminal leaves, node->state)."""
    children = [dict()]
    term = set()
    node_state = {0: 0}
    reached = {0}
    L = deque([(0, 0)])
    while L:
        p, pp = L.popleft()
        for a in alphabet:
            t = sa.nxt[p].get(a)
            if t is None and (p == 0 or a in sa.nxt[sa.link[p]]):
                children.append(dict())
                q = len(children) - 1
                term.add(q)
                children[pp][a] = q
            elif t is not None and t not in reached:
                reached.add(t)
                children.append(dict())
                q = len(children) - 1
                children[pp][a] = q
                node_state[q] = t
                L.append((t, q))
    return children, term, node_state


def trie_words(children, term):
    out = []
    stack = [(0, "")]
    while stack:
        p, w = stack.pop()
        if p in term:
            out.append(w)
        for a, q in children[p].items():
            stack.append((q, w + a))
    return out


def useless_nodes(children, term):
    """Trie nodes with no terminal descendant (removable, Figure 2.22)."""
    useful = {}

    def f(p):
        if p in useful:
            return useful[p]
        r = p in term or any([f(q) for q in children[p].values()])
        useful[p] = r
        return r

    for p in range(len(children)):
        f(p)
    return {p for p, r in useful.items() if not r}


# ------------------------------------- Problem 2.7.3: avoidance automaton
def avoidance_automaton(I, alphabet):
    """Words avoiding every word of the finite set I. Build the trie of I
    (prefix closure), complete it with failure transitions in breadth-first
    order, and delete every state whose word has a suffix in I. The remaining
    states, all accepting, form a complete-on-its-domain DFA for the language
    of I-avoiding words. Returns (delta, states)."""
    goto = [dict()]
    word = [""]
    end = [False]
    for w in sorted(I):
        p = 0
        for a in w:
            if a not in goto[p]:
                goto.append(dict())
                word.append(word[p] + a)
                end.append(False)
                goto[p][a] = len(goto) - 1
            p = goto[p][a]
        end[p] = True
    m = len(goto)
    fail = [0] * m
    bad = list(end)
    delta = [dict() for _ in range(m)]
    order = [0]
    dq = deque([0])
    while dq:
        p = dq.popleft()
        for a in alphabet:
            if a in goto[p]:
                q = goto[p][a]
                fail[q] = delta[fail[p]][a] if p != 0 else 0
                bad[q] = bad[q] or bad[fail[q]]
                delta[p][a] = q
                dq.append(q)
                order.append(q)
            else:
                delta[p][a] = delta[fail[p]][a] if p != 0 else 0
    if bad[0]:  # I contains the empty word: nothing avoids it
        return {}, set()
    states = {p for p in range(m) if not bad[p]}
    d = {p: {a: q for a, q in delta[p].items() if q in states} for p in states}
    return d, states


def accepts(d, w):
    if 0 not in d:
        return False
    p = 0
    for a in w:
        p = d[p].get(a)
        if p is None:
            return False
    return True


def trim(d):
    """Reachable and co-reachable part (every state is accepting, so
    co-reachability is automatic); reachable from 0."""
    seen = {0}
    st = [0]
    while st:
        p = st.pop()
        for q in d[p].values():
            if q not in seen:
                seen.add(q)
                st.append(q)
    return {p: {a: q for a, q in d[p].items() if q in seen} for p in seen}


def minimal_states_fact(y):
    """Number of states of the minimal (non-completed) DFA of Fact(y): the
    number of distinct right languages u^{-1} Fact(y), u in Fact(y)."""
    F = set(occurrences(y))
    rl = set()
    for u in F:
        rl.add(frozenset(w[len(u):] for w in F if w.startswith(u)))
    return len(rl)


def minimise_count(d):
    """Moore partition refinement on a partial DFA with all states accepting
    (the missing transitions go to an implicit dead state)."""
    states = sorted(d)
    alph = sorted({a for p in d for a in d[p]})
    part = {p: 0 for p in states}
    while True:
        sig = {p: (part[p],) + tuple(part.get(d[p].get(a), -1) for a in alph) for p in states}
        ids = {}
        new = {p: ids.setdefault(sig[p], len(ids)) for p in states}
        if len(ids) == len(set(part.values())):
            return len(ids)
        part = new


def words(alphabet, n):
    for k in range(n + 1):
        for t in itertools.product(alphabet, repeat=k):
            yield "".join(t)


def normal_forms(k, n):
    """Words of length n over k letters up to renaming: first occurrences in
    order a, b, c, ..."""
    letters = "abcd"[:k]

    def rec(prefix, used):
        if len(prefix) == n:
            if used == k:
                yield prefix
            return
        for i in range(min(used + 1, k)):
            yield from rec(prefix + letters[i], max(used, i + 1))

    yield from rec("", 0)
