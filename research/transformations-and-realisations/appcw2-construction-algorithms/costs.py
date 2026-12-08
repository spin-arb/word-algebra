"""Exact worst-case operation counts (H3, H6) over all words up to renaming,
counters only (correctness is established by check.py on the same code).
Also checks the potentials of the proof of Thm 2.2.7 (p. 116):
FastFind stage positions j never decrease over the whole run and strictly
increase inside a call; SlowFindC positions k strictly increase over the run.

usage: python3 costs.py K N"""
import sys
from collections import defaultdict

import algos
from check import normal_forms

K, N = int(sys.argv[1]), int(sys.argv[2])
keys = ['tree.fast', 'tree.slow', 'tree.letters', 'tree.fast+slow', 'tree.fastcalls',
        'sa.loop1', 'sa.loop2', 'sa.loop1+loop2', 'sa.clones', 'sa.case3']
bad = defaultdict(int)
for n in range(N + 1):
    best = {k: (-1, None, 0) for k in keys}
    for y in normal_forms(K, n):
        c, tr = {}, []
        algos.suffix_tree(y, c, trace=tr)
        fj = [(cid, j) for t, *rest in tr if t == 'F' for cid, j in [rest]]
        for (c1, j1), (c2, j2) in zip(fj, fj[1:]):
            if j2 < j1:
                bad['fast-j-decreases'] += 1
            if c1 == c2 and j2 <= j1:
                bad['fast-j-not-strict-in-call'] += 1
        sk = [rest[0] for t, *rest in tr if t == 'S']
        for k1, k2 in zip(sk, sk[1:]):
            if k2 <= k1:
                bad['slow-k-not-strict'] += 1
        d = {}
        algos.suffix_automaton(y, d)
        vals = {'tree.fast': c['fast_stages'], 'tree.slow': c['slow_edges'],
                'tree.letters': c['slow_letters'],
                'tree.fast+slow': c['fast_stages'] + c['slow_edges'],
                'tree.fastcalls': c['fast_calls'],
                'sa.loop1': d['loop1'], 'sa.loop2': d['loop2'],
                'sa.loop1+loop2': d['loop1'] + d['loop2'], 'sa.clones': d['clones'],
                'sa.case3': d['case3']}
        for k, v in vals.items():
            m, w, cntw = best[k]
            if v > m:
                best[k] = (v, y, 1)
            elif v == m:
                best[k] = (m, w, cntw + 1)
    print('n=%d' % n, '  '.join('%s=%d[%s x%d]' % (k, *best[k]) for k in keys), flush=True)
print('potential violations:', dict(bad) or 'none')
