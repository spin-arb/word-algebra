"""Mutation test (post-freeze, appended in LOG.md): each mutant of the frozen formulas must be
caught by the same oracles. Also prints sample values as a sanity check."""
import sys, os
from fractions import Fraction as F
from itertools import product, combinations
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'appcw6-statistics-remainder'))
sys.path.insert(0, HERE)
from chains import CHAINS
from c4c5_clumps_renewals import window_rate, mixed_clump_starts_verbal, renewal_rates, solve
import placement as P

def fams_of(ch, lmax=3):
    pool = [''.join(t) for L in range(1, lmax + 1) for t in product(ch.alpha, repeat=L)]
    return [list(f) for q in (1, 2, 3) for f in combinations(pool, q)
            if all(u == v or (u not in v and v not in u) for u in f for v in f)]

def exact_clumps(ch, f):
    return [window_rate(ch, f, lambda s, L, w=w: L in mixed_clump_starts_verbal(s, f) and s[L - 1:L - 1 + len(w)] == w) for w in f]

def clump_all_F(f, prob):  # mutant 1: drop the principal condition
    return [prob(ws) - sum(prob(m) for wr in f for s, st, m in P.placements(wr, ws) if st == 'F' and s > 0) for ws in f]

def clump_inner_only(f, prob):  # mutant 2: principal w.r.t. the word itself only (single-word principal periods)
    return [prob(ws) - sum(prob(m) for wr in f for s, st, m in P.placements(wr, ws)
                           if st == 'F' and s > 0 and not P.occurs_strictly_between(m, [wr, ws], 0, s)) for ws in f]

def renew_K(f, prob, strata):
    q = len(f)
    MT = [[P.K(f[r], f[s], prob, strata) / prob(f[r]) for r in range(q)] for s in range(q)]
    return solve(MT, [prob(w) for w in f])

ch = CHAINS[0]
print('sanity', ch.name, 'aa: clump', P.clump_rate(['aa'], ch.prob), 'exact', exact_clumps(ch, ['aa']))
print('sanity', ch.name, "['ab','ba']: clump", [str(v) for v in P.clump_rate(['ab', 'ba'], ch.prob)], 'exact', [str(v) for v in exact_clumps(ch, ['ab', 'ba'])])
for ch in CHAINS[:3:2]:
    fs = fams_of(ch)
    caught = {'clump: all F (no principal)': 0, 'clump: principal w.r.t. pair only': 0, 'renewal: F only (no D)': 0, 'renewal: D+F+B': 0}
    for f in fs:
        ex = exact_clumps(ch, f)
        caught['clump: all F (no principal)'] += clump_all_F(f, ch.prob) != ex
        caught['clump: principal w.r.t. pair only'] += clump_inner_only(f, ch.prob) != ex
        rr = renewal_rates(ch, f)
        try:
            caught['renewal: F only (no D)'] += renew_K(f, ch.prob, 'F') != rr
        except StopIteration:
            caught['renewal: F only (no D)'] += 1
        try:
            caught['renewal: D+F+B'] += renew_K(f, ch.prob, 'DFB') != rr
        except StopIteration:
            caught['renewal: D+F+B'] += 1
    print(ch.name, len(fs), 'families; mutant caught in', caught)

# H4 mutant: drop the I and O strata (the printed overlap shape) in the finite-n covariance
sys.path.insert(0, os.path.join(HERE, '..', 'appcw6-sections-6-6-to-6-8'))
import models as mm
import h4_covariance as h4
M = mm.MODELS['M1 binary [[1,2],[3,1]]']()
orig = h4.placements
h4.placements = lambda u, v: [t for t in orig(u, v) if t[1] not in 'IO']
pool = [''.join(t) for L in (1, 2, 3) for t in product(M.A, repeat=L)]
texts = list(M.words(7))
caught = fac = 0
for i, u in enumerate(pool):
    for v in pool[i:]:
        if any(t[1] in 'IO' for t in orig(u, v)):
            fac += 1
            caught += h4.cov_formula(M, u, v, 7) != h4.cov_brute(texts, u, v)
h4.placements = orig
print(f'H4 mutant (no I/O strata), M1 binary n = 7: caught on {caught}/{fac} pairs with an I/O placement (one word strictly inside the other)')

# q = 1 cross-check: the 'principal' F-placements of w with itself are the principal periods P'(w)
# of library/constructions/appcw6-clumps-and-principal-periods.md (not a strict multiple of the least period)
agree = tot = 0
for L in range(1, 11):
    for t in product('ab', repeat=L):
        w = ''.join(t)
        mine = {s for s, st, m in P.placements(w, w) if st == 'F' and s > 0 and not P.occurs_strictly_between(m, [w], 0, s)}
        per = [p for p in range(1, L) if all(w[i] == w[i + p] for i in range(L - p))]
        prin = {p for p in per if p % per[0] != 0 or p == per[0]} if per else set()
        tot += 1; agree += mine == prin
print(f"q = 1: principal F-placements = principal periods P'(w) for {agree}/{tot} binary words of length 1-10")
