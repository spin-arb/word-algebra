"""H3 (LOG.md): the mixed-clump rate from principal F-placements, against the exact window
oracle of research/word-structures/appcw6-statistics-remainder/c4c5_clumps_renewals.py
(verbal definition), split by the word occurring at the clump start."""
import sys, os
from fractions import Fraction as F
from itertools import product, combinations
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'appcw6-statistics-remainder'))
sys.path.insert(0, HERE)
from chains import CHAINS
from c4c5_clumps_renewals import window_rate, mixed_clump_starts_verbal
from placement import clump_rate

fails = 0
for ch in CHAINS:
    lmax = 3 if len(ch.alpha) == 2 else 2
    pool = [''.join(t) for L in range(1, lmax + 1) for t in product(ch.alpha, repeat=L)]
    fams = [list(f) for q in (1, 2, 3) for f in combinations(pool, q)
            if all(u == v or (u not in v and v not in u) for u in f for v in f)]
    ok = 0
    first = None
    for f in fams:
        pred = clump_rate(f, ch.prob)
        ex = [window_rate(ch, f, lambda s, L, w=w: L in mixed_clump_starts_verbal(s, f) and s[L - 1:L - 1 + len(w)] == w)
              for w in f]
        good = pred == ex
        ok += good
        if not good and first is None:
            first = (f, [str(v) for v in pred], [str(v) for v in ex])
    fails += len(fams) - ok
    print(f'{ch.name}: {len(fams)} reduced families; principal-F clump rates = exact per-word rates: {ok}/{len(fams)}'
          + ('' if first is None else f'; first failure {first}'))
print('H3 failures:', fails)
