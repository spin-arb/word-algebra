"""Q7 follow-up (not a changed rule): Problem 8.2.2 with <= in place of < (V1), and whether both
alternatives are attained (so neither bound can be tightened). Binary n <= 14, ternary n <= 9."""
import sys
sys.path.insert(0, '.')
from finite import rhos, period, words
from fractions import Fraction as Fr
bad, eq_attained, ge_attained, cnt = [], 0, 0, 0
for k, nmax in ((2, 14), (3, 9)):
    for n in range(3, nmax + 1):
        for w in words(k, n):
            r = rhos(w, Fr(2))
            for j in range(2, n):
                rj = r[j - 1]
                for i in range(1, j):
                    u = w[i - 1:j]
                    pu = period(u)
                    cnt += 1
                    if not (rj <= pu or rj >= len(u) + 1):
                        bad.append((w, i, j))
                    eq_attained += (rj == pu)
                    ge_attained += (rj == len(u) + 1)
print('instances', cnt, 'V1 failures', len(bad), bad[:3])
print('rho2 = p(u) attained', eq_attained, 'times; rho2 = |u|+1 attained', ge_attained, 'times')
