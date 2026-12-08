"""Census of BBWT as a permutation of A^n. Run: python3 census.py > census.out"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bbwt import *
RANGES = [(2, 16), (3, 9)]
s = lambda w: ''.join('abcd'[x] for x in w)
print('n q | fixed | BBWT(w)=rev(w) | orbits | longest orbit | orbit-length multiset (first 10)')
for q, N in RANGES:
    for n in range(1, N + 1):
        W = list(words(q, n)); img = {w: bbwt(w) for w in W}
        seen = set(); lens = Counter()
        for w in W:
            if w in seen: continue
            c = 0; x = w
            while x not in seen:
                seen.add(x); x = img[x]; c += 1
            lens[c] += 1
        rev = sum(img[w] == w[::-1] for w in W)
        print(n, q, '|', lens[1], '|', rev, '|', sum(lens.values()), '|', max(lens), '|', sorted(lens.items())[:10])
print()
print('binary fixed points with Lyndon factorisation, n <= 12')
for n in range(1, 13):
    fx = [w for w in words(2, n) if bbwt(w) == w]
    print(n, ' '.join(s(w) + '=' + '|'.join(s(f) for f in lyndon_factorisation(w)) for w in fx))
print()
print('symmetries: smallest n (and a witness) at which each identity fails; rev, comp (order-reversing letter map), rc = rev o comp')
for name, f in (('rev', lambda w, q: w[::-1]), ('comp', lambda w, q: tuple(q - 1 - x for x in w)),
                ('rc', lambda w, q: tuple(q - 1 - x for x in w[::-1]))):
    for lhs in ('B', 'Binv'):
        for rhs in ('B', 'Binv'):
            mp = {'B': bbwt, 'Binv': ibbwt}
            found = None
            for n in range(1, 13):
                for w in words(2, n):
                    if mp[lhs](f(w, 2)) != f(mp[rhs](w), 2):
                        found = (n, s(w)); break
                if found: break
            print(f'{lhs} o {name} = {name} o {rhs}: first failure', found)
print()
print('run counts, binary: max over w of r(BBWT(w)) - r(T(w)) and of r(T(w)) - r(BBWT(w)); max ratio r(BBWT(w))/r(BBWT(rev w))')
for n in range(2, 17):
    d1 = d2 = 0; rmax = (0, None)
    for w in words(2, n):
        a = run_count(bbwt(w)); b = run_count(T(w)); c = run_count(bbwt(w[::-1]))
        d1 = max(d1, a - b); d2 = max(d2, b - a)
        if a / c > rmax[0]: rmax = (a / c, s(w))
    print(n, d1, d2, round(rmax[0], 3), rmax[1])
