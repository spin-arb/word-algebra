"""rewrite.py (own rewriting) vs indep.py oracle on 3000 random ternary sets (seed 1), all four modes."""
import random, sys
from itertools import product
sys.setrecursionlimit(10000)
from rewrite import hull
import indep as I
W = [''.join(p) for n in range(1, 6) for p in product('abc', repeat=n)]
random.seed(1); bad = 0
for t in range(3000):
    X = random.sample(W, random.randint(1, 5))
    for m in ['free', 'omega', 'zeta', 'ru']:
        Y, _ = hull(X, m)
        o = I.oracle_hull(X, m)
        if sorted(Y, key=lambda w: (len(w), w)) != o: bad += 1; print(m, X, Y, o)
print('random ternary len<=5 card<=5 sets: 3000, disagreements', bad)
