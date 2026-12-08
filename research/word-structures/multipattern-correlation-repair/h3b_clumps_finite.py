"""H3b (post-freeze, see LOG.md): exact finite-n E(N^c_n), the quantity (6.6.6) addresses:
  E N^c_n = sum_s (n - l_s + 1) mu(w^s) - sum over principal F-placements (n - span + 1)^+ mu(merged),
against brute-force enumeration of all texts with the verbal mixed-clump definition
(c4c5_clumps_renewals.mixed_clump_starts_verbal)."""
import sys, os
from fractions import Fraction as F
from itertools import product, combinations
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'appcw6-statistics-remainder'))
sys.path.insert(0, HERE)
from chains import CHAINS
from c4c5_clumps_renewals import mixed_clump_starts_verbal
from placement import placements, occurs_strictly_between

def EN_formula(f, prob, n):
    tot = sum((max(0, n - len(w) + 1) * prob(w) for w in f), F(0))
    for ws in f:
        for wr in f:
            for s, st, m in placements(wr, ws):
                if st == 'F' and s > 0 and not occurs_strictly_between(m, f, 0, s):
                    tot -= max(0, n - len(m) + 1) * prob(m)
    return tot

fails = 0
for ch, nmax in ((CHAINS[0], 10), (CHAINS[2], 10), (CHAINS[3], 6)):
    lmax = 3 if len(ch.alpha) == 2 else 2
    pool = [''.join(t) for L in range(1, lmax + 1) for t in product(ch.alpha, repeat=L)]
    fams = [list(f) for q in (1, 2, 3) for f in combinations(pool, q)
            if all(u == v or (u not in v and v not in u) for u in f for v in f)]
    ok = cases = 0
    first = None
    for n in range(1, nmax + 1):
        texts = list(ch.texts(n))
        for f in fams:
            br = sum((p * len(mixed_clump_starts_verbal(x, f)) for x, p in texts), F(0))
            fo = EN_formula(f, ch.prob, n)
            cases += 1
            if br == fo:
                ok += 1
            elif first is None:
                first = (f, n, str(fo), str(br))
    fails += cases - ok
    print(f'{ch.name}: {cases} (family, n) cases, n <= {nmax}; finite-n formula = brute force: {ok}/{cases}' + ('' if first is None else f'; first failure {first}'))
print('H3b failures:', fails)
