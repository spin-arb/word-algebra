"""H1 and H2 (LOG.md): the competing-renewal system from K^+, against the exact stationary
rates of research/word-structures/appcw6-sections-6-6-to-6-8/r2_renewals.py, and the
identity delta + e_{r,s} = K^+/mu(w^r) for the printed (6.6.6) matrix."""
import sys, os
from fractions import Fraction as F
from itertools import product, combinations
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'appcw6-sections-6-6-to-6-8'))
sys.path.insert(0, HERE)
import models as m
from r2_renewals import stationary_rate, Pr
from placement import Kplus, placements

tot_fail = 0
for name, mk in m.MODELS.items():
    M = mk()
    pool = [''.join(t) for L in (1, 2, 3) for t in product(M.A, repeat=L)]
    fams = [list(f) for q in (1, 2, 3) for f in combinations(pool, q)
            if all(u == v or (u not in v and v not in u) for u in f for v in f)]
    h1 = h2 = 0
    first = None
    printed_decomp = 0
    eqlen_idx = [0, 0]
    for f in fams:
        q = len(f)
        Mx = [[Kplus(f[r], f[s], M.mu) / M.mu(f[r]) for s in range(q)] for r in range(q)]
        MT = [[Mx[r][s] for r in range(q)] for s in range(q)]
        rho = m.solve(MT, [M.mu(w) for w in f])
        ex = stationary_rate(M, f)
        ok = rho == [ex[w] for w in f]
        h1 += ok
        if not ok and first is None:
            first = (f, rho, ex)
        # H2: delta + e_{r,s} (printed (6.6.6), suffix over the last letter of w^r)
        E = [[F(int(r == s)) + sum(M.mu(f[s][len(f[r]) - p - 1:]) / M.mu1[f[r][-1]] for p in m.P(f[r], f[s]))
              for s in range(q)] for r in range(q)]
        h2 += E == Mx
        # printed p.302 matrix = K^+/mu + [r != s] (weight of the inconsistent offset-0 'placement')
        # with the printed index; separately record: printed index weight == F weight ratio iff equal lengths
        for r in range(q):
            for s in range(q):
                for p in m.P(f[r], f[s]):
                    w_true = M.mu(f[r][:p] + f[s]) / M.mu(f[r])
                    w_print = Pr(M, f[s], p)
                    if len(f[r]) == len(f[s]):
                        eqlen_idx[0] += 1; eqlen_idx[1] += w_true == w_print
        # D+F strata of K^+: for reduced families no D off the diagonal, no I/O at all
        printed_decomp += all(st in ('D', 'F', 'B') for r in range(q) for s in range(q) for _, st, _ in placements(f[r], f[s]))
    tot_fail += len(fams) - h1
    print(f'{name}: {len(fams)} reduced families')
    print(f'  H1 K^+ system = exact stationary rate: {h1}/{len(fams)}' + ('' if first is None else f'; first failure {first}'))
    print(f'  H2 delta + e_(r,s) == K^+/mu(w^r) entrywise: {h2}/{len(fams)}')
    print(f'  families with no I/O placement (reduced => none): {printed_decomp}/{len(fams)}')
    print(f'  equal-length cross-overlaps where printed P_s(p) equals the F-weight ratio: {eqlen_idx[1]}/{eqlen_idx[0]}')
print('H1 failures:', tot_fail)
