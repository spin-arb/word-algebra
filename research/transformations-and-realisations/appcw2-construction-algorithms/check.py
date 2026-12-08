"""Exhaustive checks H1-H6, H8 (frozen in LOG.md) and exact cost maxima.

usage: python3 check.py K N   (all words over at most K letters, up to
renaming, of every length 0..N)."""
import random
import sys
from collections import defaultdict

import algos
import oracles as O

LET = 'abcd'


def normal_forms(K, n):
    """Restricted growth words: letter j may appear only after j-1."""
    out = []

    def rec(w, m):
        if len(w) == n:
            out.append(w)
            return
        for j in range(min(m + 1, K)):
            rec(w + LET[j], max(m, j + 1))
    rec('', 0)
    return out


FAIL = []


def fail(tag, y, msg):
    FAIL.append((tag, y, msg))
    if len(FAIL) < 30:
        print('FAIL', tag, repr(y), msg)


def check_trie(tag, y, M, F):
    word = O.trie_words(M.adj)
    if set(word.values()) != F or len(word) != len(F):
        fail(tag, y, 'states are not Fact(y)')
        return word
    n = len(y)
    for p, u in word.items():
        exp = None
        if u == y[n - len(u):]:
            exp = n - len(u)
        if M.output[p] != exp:
            fail(tag, y, 'output of %r is %r, expected %r' % (u, M.output[p], exp))
    return word


def check_H1(y, F, maxima):
    cnt = {}
    M = algos.suffix_trie(y, cnt)
    check_trie('H1', y, M, F)
    n = len(y)
    if cnt['slowfind'] + cnt['graft'] != n * (n + 1) // 2:
        fail('H1-count', y, cnt)


def check_H2(y, F, maxima):
    cnt = {}
    try:
        M = algos.suffix_trie_bis(y, cnt)
    except algos.Undefined as e:
        fail('H2-undefined', y, str(e))
        return
    word = check_trie('H2', y, M, F)
    inv = {u: p for p, u in word.items()}
    for p, s in M.sl.items():
        u = word[p]
        exp = inv[u[1:]] if u else inv['']
        if s != exp:
            fail('H2-sl', y, 'sl[%r] wrong' % u)
    forks = O.trie_forks(y, F)
    need = set()
    for u in forks:
        for k in range(1, len(u) + 1):
            need.add(u[:k])
    missing = [u for u in need if inv[u] not in M.sl]
    if missing:
        fail('H2-coverage', y, 'no link on fork/ancestor %r' % sorted(missing)[:3])
    extra = [word[p] for p in M.sl if word[p] not in need and word[p] != '']
    maxima['H2-links-beyond-forks'] = max(maxima.get('H2-links-beyond-forks', 0), len(extra))
    Q = len(F)
    if cnt['inner'] > Q:
        fail('H2-inner', y, (cnt, Q))
    tot = cnt['outer'] + cnt['inner'] + cnt['graft'] + len(y)
    r = tot / Q
    key = 'H2-ratio-n%d' % len(y)
    if r > maxima.get(key, (0,))[0]:
        maxima[key] = (r, y, dict(cnt), Q)


def check_H3(y, F, maxima):
    cnt = {}
    try:
        M = algos.suffix_tree(y, cnt)
    except algos.Undefined as e:
        fail('H3-undefined', y, str(e))
        return
    word = O.tree_words(y, M.adj)
    nodes = O.compact_nodes(y, F)
    if set(word.values()) != nodes or len(word) != len(nodes):
        fail('H3', y, 'nodes %r vs %r' % (sorted(word.values()), sorted(nodes)))
        return
    n = len(y)
    for p, u in word.items():
        exp = n - len(u) if u == y[n - len(u):] else None
        if M.output[p] != exp:
            fail('H3-output', y, u)
    inv = {u: p for p, u in word.items()}
    for p, s in M.sl.items():
        u = word[p]
        if word[s] != u[1:] and u:
            fail('H3-sl', y, u)
    # every internal fork has a link at the end, except possibly the last fork
    # (Lemma 2.2.4 / Prop 2.2.3 are statements about the final tree)
    forks = O.trie_forks(y, F)
    for u in forks:
        if u and u[1:] not in forks:
            fail('Prop2.2.3', y, u)
    n_unlinked = sum(1 for u in forks if u and inv[u] not in M.sl)
    maxima['H3-unlinked-forks'] = max(maxima.get('H3-unlinked-forks', 0), n_unlinked)
    for key, val in (('fast', cnt['fast_stages']), ('slow', cnt['slow_edges']),
                     ('letters', cnt['slow_letters']),
                     ('fast+slow', cnt['fast_stages'] + cnt['slow_edges'])):
        k = 'H3-%s-n%d' % (key, n)
        if val > maxima.get(k, (-1,))[0]:
            maxima[k] = (val, y)
    if cnt['fast_stages'] > n + cnt['fast_calls']:
        fail('H3-fast-bound', y, cnt)


def check_H4_H5_H6(y, F, maxima, rng):
    cnt = {}
    trace = {'k1': [], 'k2': []}
    solid_bad = []

    def after(M, i):
        for p in range(len(M.adj)):
            for a, q in M.adj[p].items():
                if M.solid[p][a] != (M.L[p] + 1 == M.L[q]):
                    solid_bad.append((i, p, a, q))
    mat = algos.SparseMatrix(2 * max(len(y), 1) + 1, set(y) or {'a'}, rng)
    M = algos.suffix_automaton(y, cnt, after_each=after, matrix=mat)
    if solid_bad:
        fail('H5', y, solid_bad[0])
    # H8: matrix agrees with the lists
    for p in range(len(M.adj)):
        for a in sorted(set(y)):
            if mat.get(p, a) != M.adj[p].get(a):
                fail('H8', y, (p, a))
    cls, trans, term, init = O.minimal_suffix_automaton(y)
    c1 = O.canon(0, lambda p: sorted(M.adj[p].items()), M.terminal)
    tr = defaultdict(list)
    for (p, a), q in trans.items():
        tr[p].append((a, q))
    c2 = O.canon(init, lambda p: sorted(tr[p]), term)
    if c1[:3] != c2[:3] or c1[0] != len(M.adj):
        fail('H4', y, 'automaton differs')
        return
    # L and f
    longest = {}
    for u, c in cls.items():
        if c not in longest or len(u) > len(longest[c]):
            longest[c] = u
    o1, o2 = c1[3], c2[3]
    back2 = {v: k for k, v in o2.items()}
    for p in range(len(M.adj)):
        c = back2[o1[p]]
        u = longest[c]
        if M.L[p] != len(u):
            fail('H4-L', y, u)
        if p == 0:
            if M.f[p] is not None:
                fail('H4-f0', y, '')
            continue
        v = u[1:]
        while cls[v] == c:
            v = v[1:]
        if back2[o1[M.f[p]]] != cls[v]:
            fail('H4-f', y, u)
    n = len(y)
    for key in ('loop1', 'loop2', 'clones'):
        k = 'H6-%s-n%d' % (key, n)
        if cnt[key] > maxima.get(k, (-1,))[0]:
            maxima[k] = (cnt[key], y)
    k = 'H6-loop1+loop2-n%d' % n
    tot = cnt['loop1'] + cnt['loop2']
    if tot > maxima.get(k, (-1,))[0]:
        maxima[k] = (tot, y)
    k = 'H8-ops-per-letter-n%d' % n
    ops = (mat.reads + mat.writes)
    if n and ops / n > maxima.get(k, (-1,))[0]:
        maxima[k] = (ops / n, y)


def potentials(y):
    """H6: replay Extension and record the potentials named in the proof
    of Thm 2.4.8: k = |w| - L[p] at each test of line 6 with p defined,
    and |w| - L[p] at each test of Clone line 10 with p defined."""
    seq1, seq2 = [], []
    # Re-implement the two loops with probes; the automaton is rebuilt by
    # algos.suffix_automaton letter by letter for the state, but the probes
    # need the inner loop, so we replicate Extension here verbatim.
    M = algos.SA()
    M.L[0] = 0
    M.last = 0
    for i, a in enumerate(y):
        w = i
        new = M.new_state()
        M.L[new] = M.L[M.last] + 1
        p = M.last
        calls1 = []
        while True:
            M.adj[p][a] = new
            p = M.f[p]
            if p is not None:
                calls1.append(w - M.L[p])
            if not (p is not None and M.adj[p].get(a) is None):
                break
        seq1.append(calls1)
        calls2 = []
        if p is None:
            M.f[new] = 0
        else:
            q = M.adj[p][a]
            if M.L[p] + 1 == M.L[q]:
                M.f[new] = q
            else:
                clone = M.new_state()
                M.L[clone] = M.L[p] + 1
                M.adj[clone] = dict(M.adj[q])
                M.f[clone] = M.f[q]
                M.f[q] = clone
                while True:
                    M.adj[p][a] = clone
                    p = M.f[p]
                    if p is not None:
                        calls2.append(w - M.L[p])
                    if not (p is not None and M.adj[p].get(a) == q):
                        break
                M.f[new] = clone
        seq2.append(calls2)
        M.last = new
    return seq1, seq2


def check_potentials(y, maxima):
    seq1, seq2 = potentials(y)
    flat1 = [k for c in seq1 for k in c]
    for c in seq1:
        if any(b <= a for a, b in zip(c, c[1:])):
            fail('H6-k-strict', y, c)
    # across calls: first value of the next call >= last value of this call
    last = None
    for c in seq1:
        if c:
            if last is not None and c[0] < last:
                fail('H6-k-monotone', y, seq1)
                break
            last = c[-1]
    for c in seq2:
        if any(b <= a for a, b in zip(c, c[1:])):
            fail('H6-clone-pos-strict-within-call', y, c)
    last = None
    for c in seq2:
        if c:
            if last is not None:
                if c[0] < last:
                    fail('H6-clone-pos-decreases', y, seq2)
                elif c[0] == last:
                    maxima['H6-clone-pos-equal-at-call-boundary'] = maxima.get('H6-clone-pos-equal-at-call-boundary', 0) + 1
                    if 'H6-clone-pos-equal-first' not in maxima:
                        maxima['H6-clone-pos-equal-first'] = (y, seq2)
            last = c[-1]


def main():
    K, N = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(20261208)
    maxima = {}
    total = 0
    for n in range(N + 1):
        for y in normal_forms(K, n):
            total += 1
            F = O.factors(y)
            check_H1(y, F, maxima)
            check_H2(y, F, maxima)
            check_H3(y, F, maxima)
            check_H4_H5_H6(y, F, maxima, rng)
            check_potentials(y, maxima)
    print('words checked:', total, 'K =', K, 'N =', N)
    print('failures:', len(FAIL))
    tags = defaultdict(int)
    for t, _, _ in FAIL:
        tags[t] += 1
    for t, c in sorted(tags.items()):
        print('  fail-tag', t, c)
    for k in sorted(maxima, key=lambda s: (s.split('-n')[0], int(s.split('-n')[-1]) if s.split('-n')[-1].isdigit() else 0)):
        print(k, maxima[k])


if __name__ == '__main__':
    main()
