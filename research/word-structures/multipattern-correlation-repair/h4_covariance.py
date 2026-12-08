"""H4 (LOG.md): the finite-n covariance of two counts from all placement strata, for any
pair of words (factor relations and u = v allowed), against brute-force enumeration
with models.py of research/word-structures/appcw6-sections-6-6-to-6-8/."""
import sys, os
from fractions import Fraction as F
from itertools import product
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'appcw6-sections-6-6-to-6-8'))
sys.path.insert(0, HERE)
import models as m
from placement import placements

def cov_formula(M, u, v, n):
    lu, lv = len(u), len(v)
    tot = F(0)
    for s, st, w in placements(u, v):
        span = max(lu, s + lv) - min(0, s)
        tot += max(0, n - span + 1) * M.mu(w)
    for x, y in ((u, v), (v, u)):   # y starts g >= 1 letters after x ends
        lx, ly = len(x), len(y)
        for g in range(1, n + 1):
            cnt = n - lx - ly - g + 2
            if cnt <= 0:
                break
            tot += cnt * M.mu(x) * M.mu(y) * M.pi_d(g)[x[-1], y[0]] / M.mu1[y[0]]
    EU = max(0, n - lu + 1) * M.mu(u)
    EV = max(0, n - lv + 1) * M.mu(v)
    return tot - EU * EV

def cov_brute(texts, u, v):
    E = sum(p * len(m.occ(x, u)) for x, p in texts)
    G = sum(p * len(m.occ(x, v)) for x, p in texts)
    EUV = sum(p * len(m.occ(x, u)) * len(m.occ(x, v)) for x, p in texts)
    return EUV - E * G

def _main():
  fails = 0
  for name, nmax in (('M0 binary (1/3,2/3)', 9), ('M1 binary [[1,2],[3,1]]', 9), ('M1 ternary [[1,1,2],[2,1,1],[1,3,1]]', 6)):
      M = m.MODELS[name]()
      pool = [''.join(t) for L in (1, 2, 3) for t in product(M.A, repeat=L)]
      pairs = [(u, v) for i, u in enumerate(pool) for v in pool[i:]]
      ok = cases = nonred = 0
      first = None
      for n in range(1, nmax + 1):
          texts = list(M.words(n))
          for u, v in pairs:
              a, b = cov_formula(M, u, v, n), cov_brute(texts, u, v)
              cases += 1
              nonred += (u in v or v in u)
              if a == b:
                  ok += 1
              elif first is None:
                  first = (u, v, n, str(a), str(b))
      fails += cases - ok
      print(f'{name}: {cases} (pair, n) cases, {nonred} with a factor relation (incl. u = v); formula = brute force: {ok}/{cases}'
            + ('' if first is None else f'; first failure {first}'))
  print('H4 failures:', fails)


if __name__ == '__main__':
    _main()
