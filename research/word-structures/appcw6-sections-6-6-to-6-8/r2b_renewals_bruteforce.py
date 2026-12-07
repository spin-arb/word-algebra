"""Second, independent implementation for R2 (competing renewal rates): brute-force
E R^c_{n+1} - E R^c_n over all texts (no Markov chain on states), for n = 13, compared with
the derived renewal system and with the printed Lambda K (appcw p. 302)."""
from fractions import Fraction as F
import models as m
from r2_renewals import competing_renewals, derived_rates, printed_rates

fams = [['a', 'bb'], ['b', 'aa'], ['aa', 'bb'], ['ab', 'bb'], ['aab', 'bb'], ['aba', 'bb'], ['aa', 'bab']]
for name in ['M0 binary (1/3,2/3)', 'M1 binary [[1,2],[3,1]]']:
    M = m.MODELS[name]()
    print(name)
    for f in fams:
        E = []
        for n in (13, 14):
            e = {w: F(0) for w in f}
            for x, p in M.words(n):
                r = competing_renewals(x, f)
                for w in f:
                    e[w] += p * len(r[w])
            E.append(e)
        inc = [float(E[1][w] - E[0][w]) for w in f]
        d = [float(v) for v in derived_rates(M, f)]
        p = printed_rates(M, f)
        p = None if p is None else [round(float(v), 6) for v in p]
        print(f'  {f}: brute increment {[round(v, 6) for v in inc]}; derived {[round(v, 6) for v in d]}; printed {p}')
