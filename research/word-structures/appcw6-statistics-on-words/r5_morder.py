"""R5: clumps of W in the m-order embedding, appcw-ms pp. 288-289. Exact enumeration in an M2 chain."""
from itertools import product
from fractions import Fraction as F
from words import periods, principal, clumps

alpha = 'ab'
# second-order chain pi(xy, z), fixed before the run
pi = {'aa': {'a': F(1, 3), 'b': F(2, 3)}, 'ab': {'a': F(3, 4), 'b': F(1, 4)},
      'ba': {'a': F(2, 5), 'b': F(3, 5)}, 'bb': {'a': F(1, 2), 'b': F(1, 2)}}
# stationary distribution on pairs: solve mu(yz) = sum_x mu(xy) pi(xy, z) by power iteration in exact arithmetic is slow; solve linear system
from chains import stationary
pairs = ['aa', 'ab', 'ba', 'bb']
Pm = [[(pi[u][v[1]] if u[1] == v[0] else F(0)) for v in pairs] for u in pairs]
mup = dict(zip(pairs, stationary(pairs, Pm)))
def prob(s):
    if len(s) < 2: raise ValueError
    p = mup[s[:2]]
    for i in range(2, len(s)):
        p *= pi[s[i - 2:i]][s[i]]
    return p
def texts(n):
    for t in product(alpha, repeat=n):
        s = ''.join(t); yield s, prob(s)

m = 2
res = []
# tatatatat example (letters t,a): occurrences/clumps
ex = 'tatatatat'; W = [ex[i:i + 2] for i in range(len(ex) - 1)]
res.append('example: clumps of ata in tatatatat = %d; clumps of (at)(ta) in pair sequence = %d' % (
    len(clumps(ex, 'ata')), len(clumps(W, ['at', 'ta']))))
for l in range(3, 6):
    for tw in product(alpha, repeat=l):
        w = ''.join(tw)
        Ww = [w[i:i + 2] for i in range(l - 1)]
        mu = prob(w)
        # periods of W as a word over A^2
        PW = [p for p in range(1, len(Ww)) if all(Ww[i] == Ww[i + p] for i in range(len(Ww) - p))]
        check_periods = PW == [p for p in periods(w) if p < l - m + 1]
        Pp = principal(w)
        A_union = sum(prob(w[:p] + w) for p in sorted(set(Pp) | set(range(1, l - m + 1)))) / mu
        A_inter = sum(prob(w[:p] + w) for p in Pp if p <= l - m) / mu
        for k in (1, 2, 3):
            margin = l
            L = margin + l + (k + 1) * (l - 1) + margin
            if L > 20: continue
            i0 = margin + 1
            tot = F(0)
            for s, pr in texts(L):
                P2 = [s[i:i + 2] for i in range(L - 1)]
                for c in clumps(P2, Ww):
                    if c[0] == i0 and len(c) == k and c[-1] + len(Ww) - 1 <= L - 1 - margin:
                        tot += pr
            fu = (1 - A_union) ** 2 * A_union ** (k - 1) * mu
            fi = (1 - A_inter) ** 2 * A_inter ** (k - 1) * mu
            res.append('%s k=%d periods_ok=%s exact=%s printed(U)=%s %s intersect=%s %s' % (
                w, k, check_periods, tot, fu, 'MATCH' if fu == tot else 'differs', fi, 'MATCH' if fi == tot else 'differs'))
for r in res: print(r)
