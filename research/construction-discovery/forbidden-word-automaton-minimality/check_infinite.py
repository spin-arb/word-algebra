#!/usr/bin/env python3
"""Infinite words (LOG.md entry 1, rule R2; tag I).

For each word x, factor sets are computed from a prefix of length N, checked
for saturation against the prefix of length N//2 at the largest length used.
For |w| <= NS, fut_M(w) = {z in A^M : wz in Fact(x)}. Since Fact(x) of a
recurrent word is right-extendable, fut(w) != fut(v) iff fut_M differ for
some M; so differences found are exact certificates, and S_M (words w with
fut_M(w) != fut_M(w')) is a subset of S(L).
Reports, per word: |S_M| by length; pairs of S_M words with equal fut_M
(no witness up to M; not a proof of equality); the shortest certificate length
needed over all pairs.
"""
import sys
from collections import defaultdict

def iterate(morph, start, N):
    w = start
    while len(w) < N:
        w = ''.join(morph[c] for c in w)
    return w[:N]

def words(N):
    W = {}
    W['fibonacci'] = iterate({'a': 'ab', 'b': 'a'}, 'a', N)
    W['thue-morse'] = iterate({'a': 'ab', 'b': 'ba'}, 'a', N)
    W['period-doubling'] = iterate({'a': 'ab', 'b': 'aa'}, 'a', N)
    W['tribonacci'] = iterate({'a': 'ab', 'b': 'ac', 'c': 'a'}, 'a', N)
    pf = iterate({'a': 'ab', 'b': 'cb', 'c': 'ad', 'd': 'cd'}, 'a', N)
    W['paperfolding'] = pf.translate(str.maketrans('abcd', 'aabb'))
    W['chacon'] = iterate({'a': 'aaba', 'b': 'b'}, 'a', N)
    W['eventually-periodic ab^w'] = 'a' + 'b' * (N - 1)
    W['periodic (aab)^w'] = ('aab' * N)[:N]
    return W

def facs(x, n):
    return {x[i:i + n] for i in range(len(x) - n + 1)}

def analyse(name, x, NS, M):
    top = NS + M
    sat = len(facs(x, top)) == len(facs(x[:len(x) // 2], top))
    futM = defaultdict(set)
    for n in range(NS + 1):
        for f in facs(x, n + M):
            futM[f[:n]].add(f[n:])
    futM = {k: frozenset(v) for k, v in futM.items()}
    # pinned certificate length: smallest m at which two futures differ
    def diff_len(u, v):
        for m in range(M + 1):
            if {z[:m] for z in futM[u]} != {z[:m] for z in futM[v]}:
                return m
        return None
    S = [''] + [w for w in futM if w and futM[w] != futM[w[1:]]]
    bylen = defaultdict(int)
    for w in S:
        bylen[len(w)] += 1
    groups = defaultdict(list)
    for w in S:
        groups[futM[w]].append(w)
    merged = [sorted(g, key=lambda s: (len(s), s)) for g in groups.values() if len(g) > 1]
    maxcert = 0
    for i, u in enumerate(S):
        for v in S[i + 1:]:
            d = diff_len(u, v)
            if d is not None:
                maxcert = max(maxcert, d)
    # S_M words at the top length NS may fail to be states only because longer
    # witnesses are needed: report also the minimal m distinguishing w from w'
    shrink = max((diff_len(w, w[1:]) for w in S if w), default=0)
    print(f'I {name}: prefix {len(x)}, saturated at length {top}: {sat}; '
          f'|S_M| by length 0..{NS}: {[bylen[n] for n in range(NS + 1)]}; '
          f'complexity p(0..{NS}): {[len(facs(x, n)) for n in range(NS + 1)]}')
    print(f'  pairs of S_M words with no witness up to M={M}: {len(merged)}'
          + (f' e.g. {merged[:4]}' if merged else '')
          + f'; longest certificate needed between distinct-future pairs: {maxcert}; '
          f'longest w-vs-w\' witness: {shrink}')
    # Theorem C check: S_M minus epsilon == {cv : v left special, cv factor},
    # and the futures fut_M(cv) of the left extensions of each left-special v
    # are pairwise non-nested (an exact certificate at finite M).
    A = sorted(set(x))
    Sset = set(S)
    exts_ok = True; nested = 0; formula = []
    for n in range(1, NS + 1):
        Fn1 = facs(x[:len(x)], n - 1)
        LS = {v: [c for c in A if c + v in futM] for v in Fn1}
        LS = {v: e for v, e in LS.items() if len(e) >= 2}
        pred = {c + v for v, e in LS.items() for c in e}
        got = {w for w in Sset if len(w) == n}
        if pred != got:
            exts_ok = False
        formula.append(sum(len(e) for e in LS.values()))
        for v, e in LS.items():
            for c in e:
                for d in e:
                    if c != d and futM[c + v] <= futM[d + v]:
                        nested += 1
    print(f'  Theorem C: S_M\\{{eps}} == left extensions of left-special factors at every length <= {NS}: {exts_ok}; '
          f'sum of left valences of LS_(n-1), n=1..{NS}: {formula}; nested pairs: {nested}')
    return sat, merged

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1 << 17
    NS = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    M = int(sys.argv[3]) if len(sys.argv) > 3 else 64
    for name, x in words(N).items():
        analyse(name, x, NS, M)
