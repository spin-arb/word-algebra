"""R6: sequencing by hybridisation, appcw-ms pp. 312-315."""
from itertools import product, permutations
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import factorial

def spectrum(s, l):
    return tuple(sorted(Counter(s[i:i + l] for i in range(len(s) - l + 1)).items()))

def obstructions(s, l):
    t = l - 1
    tup = [s[i:i + t] for i in range(len(s) - t + 1)]
    pos = defaultdict(list)
    for i, x in enumerate(tup): pos[x].append(i)
    rot = tup[0] == tup[-1]
    three = any(len(v) >= 3 for v in pos.values())
    inter = False
    reps = [x for x, v in pos.items() if len(v) == 2]
    for x in reps:
        for y in reps:
            if x != y:
                a1, a2 = pos[x]; b1, b2 = pos[y]
                if a1 < b1 < a2 < b2: inter = True
    return rot, three, inter

if __name__ == '__main__':
    out = []
    # (a) Example 6.7.1
    s1, s2 = 'acacactcac', 'acactcacac'
    out.append('Example 6.7.1: same 4-spectrum %s; spectrum %s' % (spectrum(s1, 4) == spectrum(s2, 4), dict(spectrum(s1, 4))))
    # (b) characterisation
    for alpha, nmax in (('ab', 14), ('abc', 9)):
        for l in (2, 3, 4):
            for n in range(l, nmax + 1):
                cls = defaultdict(list)
                for tt in product(alpha, repeat=n):
                    s = ''.join(tt); cls[spectrum(s, l)].append(s)
                disagree = Counter(); ex = {}
                for v in cls.values():
                    for s in v:
                        uniq = len(v) == 1
                        rot, three, inter = obstructions(s, l)
                        pred = not (rot or three or inter)
                        if uniq != pred:
                            key = ('unique but obstructed' if uniq else 'not unique but unobstructed', rot, three, inter)
                            disagree[key] += 1; ex.setdefault(key, (s, v[:3]))
                if disagree:
                    for k, c in disagree.items():
                        out.append('alpha=%s l=%d n=%d %s rot=%s three=%s inter=%s: %d words, e.g. %s' % (alpha, l, n, k[0], k[1], k[2], k[3], c, ex[k]))
    # (c) Catalan proportion
    for k in range(1, 8):
        # perfect matchings on 2k points: count all and non-crossing
        def matchings(pts):
            if not pts: yield []; return
            a = pts[0]
            for j in range(1, len(pts)):
                rest = pts[1:j] + pts[j + 1:]
                for m in matchings(rest): yield [(a, pts[j])] + m
        tot = nc = 0
        for m in matchings(list(range(2 * k))):
            tot += 1
            cross = any(a < c < b < d or c < a < d < b for (a, b) in m for (c, d) in m)
            nc += not cross
        out.append('k=%d: non-interleaved fraction %s, 2^k/(k+1)! = %s, %s' % (k, F(nc, tot), F(2 ** k, factorial(k + 1)), F(nc, tot) == F(2 ** k, factorial(k + 1))))
    # (d) E(Y_alpha), self-overlapping case, M0
    def pq(mu, q): return sum(x ** q for x in mu.values())
    for mu in ({'a': F(1, 3), 'b': F(2, 3)}, {'a': F(1, 2), 'b': F(1, 3), 'c': F(1, 6)}):
        al = ''.join(mu)
        for tt in range(1, 6):
            for d in range(1, tt + 1):
                q, r = divmod(tt + d, d)
                # i = 0 case: X_1..X_t = X_{d+1}..X_{d+t}; positions 1..d+t
                e0 = F(0); e1 = F(0)
                for x in product(al, repeat=d + tt + 1):   # x[0] is X_i (i >= 1), x[1..] are X_{i+1}..X_{i+d+t}
                    pr = 1
                    for c in x: pr *= mu[c]
                    match = all(x[1 + k] == x[1 + d + k] for k in range(tt))
                    if match:
                        e0 += pr
                        if x[0] != x[d]: e1 += pr
                f0 = pq(mu, q + 1) ** r * pq(mu, q) ** (d - r)
                f1 = (pq(mu, q) - pq(mu, q + 1)) ** r * pq(mu, q) ** (d - r)
                g1 = (pq(mu, q) - pq(mu, q + 1)) * pq(mu, q + 1) ** r * pq(mu, q) ** (d - r - 1)
                out.append('|A|=%d t=%d d=%d q=%d r=%d: i=0 exact %s printed %s %s; i!=0 exact %s printed %s %s; alt %s %s' % (
                    len(mu), tt, d, q, r, e0, f0, e0 == f0, e1, f1, e1 == f1, g1, e1 == g1))
    for o in out: print(o)
