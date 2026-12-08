#!/usr/bin/env python3
"""Checks for the forbidden-word trie automaton (LOG.md, entries 1-2).

Tags:
  F  finite words y (L = Fact(y)): H1 (trie proper prefixes == S(L)),
     H2 (state count of trimmed A(MF(L)) == |S(L)|, number of distinct futures
     == minimal automaton size, minimal iff fut injective on S(L)), H3.
  X  finite sets of two words (L = Fact(X)): same quantities, failures counted.
  R  finite antifactorial sets M (L = Av(M), regular): A(M) built, Moore-
     minimised exactly; non-minimal cases listed.
Infinite words are in check_infinite.py.
"""
import itertools, sys
from collections import deque

def factors(words):
    F = set()
    for y in words:
        for i in range(len(y) + 1):
            for j in range(i, len(y) + 1):
                F.add(y[i:j])
    return F

def mf_finite(L, A):
    """Minimal forbidden words of the finite factorial language L over A."""
    M = {a for a in A if a not in L}
    for u in L:
        for a in A:
            if a + u not in L:
                continue
            for b in A:
                if u + b in L and a + u + b not in L:
                    M.add(a + u + b)
    return M

def fut(L, w):
    return frozenset(x[len(w):] for x in L if x.startswith(w))

def S_set(L):
    S = {''}
    for w in L:
        if w and fut(L, w) != fut(L, w[1:]):
            S.add(w)
    return S

def avoidance_automaton(I, A):
    """Construction 2: failure-completed trie of I, bad states deleted.
    Returns (states, delta) with delta partial on good states."""
    states = {''}
    for w in I:
        for k in range(len(w) + 1):
            states.add(w[:k])
    order = sorted(states, key=len)
    phi = {'': ''}
    Delta = {}
    bad = {}
    for s in order:  # breadth-first by length
        if s:
            # failure: longest proper suffix that is a state
            for k in range(1, len(s) + 1):
                if s[k:] in states:
                    phi[s] = s[k:]
                    break
        bad[s] = (s in I) or (s != '' and bad[phi[s]])
    def D(s, a):
        while True:
            if s + a in states:
                return s + a
            if s == '':
                return ''
            s = phi[s]
    good = [s for s in order if not bad[s]]
    delta = {}
    for s in good:
        for a in A:
            t = D(s, a)
            if not bad[t]:
                delta[(s, a)] = t
    # reachable from root
    seen = {''}; q = deque([''])
    while q:
        s = q.popleft()
        for a in A:
            t = delta.get((s, a))
            if t is not None and t not in seen:
                seen.add(t); q.append(t)
    return seen, {k: v for k, v in delta.items() if k[0] in seen}

def moore_classes(states, delta, A):
    """Number of Myhill-Nerode classes of a partial DFA, all states accepting
    (sink added implicitly). Returns (num_classes, class_of)."""
    states = list(states)
    cls = {s: 0 for s in states}
    SINK = -1
    while True:
        sig = {}
        new = {}
        for s in states:
            key = (cls[s],) + tuple(cls[delta[(s, a)]] if (s, a) in delta else SINK for a in A)
            new[s] = sig.setdefault(key, len(sig))
        if len(sig) == len(set(cls.values())):
            return len(sig), new
        cls = new

def accepted_upto(states, delta, A, n):
    out = {''}; frontier = {('', '')}
    for _ in range(n):
        nxt = set()
        for w, s in frontier:
            for a in A:
                t = delta.get((s, a))
                if t is not None:
                    nxt.add((w + a, t))
        out |= {w for w, _ in nxt}
        frontier = nxt
    return out

def analyse_finite(L, A, maxlen):
    M = mf_finite(L, A)
    trie_internal = {w[:k] for w in M for k in range(len(w))}
    S = S_set(L)
    states, delta = avoidance_automaton(M, A)
    acc = accepted_upto(states, delta, A, maxlen + 1)
    futs = {fut(L, w) for w in L}
    futS = {fut(L, w) for w in S}
    nmin, _ = moore_classes(states, delta, A)
    return dict(
        H1=(trie_internal == S),
        lang=(acc == L),
        states=len(states), S=len(S), futures=len(futs), moore=nmin,
        injective=(len(futS) == len(S)),
        reach_all=(states == S),
        minimal=(nmin == len(states)),
    )

def canon_words(k, n):
    """Words of length n over exactly k letters, up to renaming (first-occurrence order)."""
    def rec(prefix, used):
        if len(prefix) == n:
            if used == k:
                yield prefix
            return
        for c in range(min(used + 1, k)):
            yield from rec(prefix + chr(97 + c), max(used, c + 1))
    yield from rec('', 0)

def run_F(ranges):
    tot = bad = 0
    maxratio = 0
    for k, N in ranges:
        A = [chr(97 + i) for i in range(k)]
        for n in range(1, N + 1):
            for y in canon_words(k, n):
                L = factors([y])
                r = analyse_finite(L, A, n)
                tot += 1
                ok = r['H1'] and r['lang'] and r['reach_all'] and r['injective'] and r['minimal'] \
                    and r['states'] == r['S'] == r['futures'] == r['moore']
                if not ok:
                    bad += 1
                    print('F FAIL', y, r)
        print(f'F k={k} lengths<= {N}: cumulative words {tot}, failures {bad}')
    return bad

def run_X():
    A = ['a', 'b']
    words = [''.join(p) for n in range(1, 6) for p in itertools.product(A, repeat=n)]
    tot = h1 = lang = nonmin = mism = 0
    examples = []
    for x, y in itertools.combinations(words, 2):
        L = factors([x, y])
        r = analyse_finite(L, A, max(len(x), len(y)))
        tot += 1
        h1 += r['H1']; lang += r['lang']
        # H2: minimal iff injective on S, and states == S
        if (r['minimal'] != r['injective']) or not r['reach_all'] or r['moore'] != r['futures']:
            mism += 1; print('X H2 FAIL', x, y, r)
        if not r['minimal']:
            nonmin += 1
            if len(examples) < 6:
                examples.append((x, y, r['states'], r['moore']))
    print(f'X pairs of words of length 1..5 over ab: {tot}; H1 holds {h1}; language correct {lang}; '
          f'H2 mismatches {mism}; non-minimal {nonmin}')
    for e in examples:
        print('  X non-minimal example: Fact{%s,%s}: %d states vs minimal %d' % e)
    return mism + (tot - h1) + (tot - lang)

def antifactorial(M):
    return all(not (u != v and u in v) for u in M for v in M)

def run_R():
    """Finite antifactorial M of 1-2 words of length <= 3 over abc: L = Av(M).
    H1 here: states of A(M) are the proper prefixes; compare with Moore classes."""
    A = ['a', 'b', 'c']
    words = [''.join(p) for n in range(2, 4) for p in itertools.product(A, repeat=n)]
    tot = nonmin = 0
    ex = []
    for r in (1, 2):
        for M in itertools.combinations(words, r):
            if not antifactorial(M):
                continue
            states, delta = avoidance_automaton(set(M), A)
            n, cls = moore_classes(states, delta, A)
            tot += 1
            if n != len(states):
                nonmin += 1
                if len(ex) < 8:
                    groups = {}
                    for s, c in cls.items():
                        groups.setdefault(c, []).append(s)
                    merged = [sorted(g) for g in groups.values() if len(g) > 1]
                    ex.append((M, len(states), n, merged))
    print(f'R antifactorial sets of 1-2 words of length 2-3 over abc: {tot}; non-minimal A(M): {nonmin}')
    for e in ex:
        print('  R', e)
    # the two named examples
    for M in (('acb', 'bcb'), ('bb',), ('aa', 'ba'), ('aa', 'bb')):
        states, delta = avoidance_automaton(set(M), A if 'c' in ''.join(M) else ['a', 'b'])
        n, cls = moore_classes(states, delta, A if 'c' in ''.join(M) else ['a', 'b'])
        print(f'  R named M={M}: {len(states)} states, minimal {n}')
    return 0

if __name__ == '__main__':
    quick = '--quick' in sys.argv
    rng = [(1, 18), (2, 14), (3, 10), (4, 8)] if not quick else [(1, 6), (2, 8), (3, 6)]
    bad = run_F(rng)
    bad += run_X()
    run_R()
    print('TOTAL hard failures', bad)
