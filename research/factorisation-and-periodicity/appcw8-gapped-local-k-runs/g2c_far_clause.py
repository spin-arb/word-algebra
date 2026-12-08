"""Follow-up to g2b.out: is the far clause [c'_q+q..l_j-1] of Right-Local-Squares line 13 ever
needed? Search: all binary words n <= 16, then 200000 seeded random words (alphabet 2-3, n 17-60),
Fibonacci and Thue-Morse prefixes to 300. Reports the first word where dropping it changes the
output, else none found."""
import random
import g2_local as g
import g2b_sensitivity as m   # prints its own lines; reuse the mutant
from words import words, fib

def differs(w):
    g.right_local_squares = g.__dict__['_orig']
    a, _ = g.local_periods(w)
    g.right_local_squares = m.mutant_drop_far
    b, _ = g.local_periods(w)
    g.right_local_squares = g.__dict__['_orig']
    return a != b

g._orig = m.orig
found = None
for n in range(13, 17):
    for w in words('01', n):
        if differs(w): found = w; break
    if found: break
print('INFO exhaustive binary n = 13..16:', found)
rng = random.Random(20261208)
cnt = 0
if not found:
    for t in range(200000):
        k = rng.choice((2, 3)); n = rng.randint(17, 60)
        w = ''.join(rng.choice('012'[:k]) for _ in range(n))
        cnt += 1
        if differs(w): found = w; break
print('INFO random words tested %d, first difference: %s' % (cnt, found))
tm = ''.join(str(bin(i).count('1') % 2) for i in range(300))
print('INFO Fibonacci 300 differs:', differs(fib(15)[:300]), '; Thue-Morse 300 differs:', differs(tm))
