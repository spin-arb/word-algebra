"""R6 supplement (added after R6 output, before running it): ternary maximum preprocessing delay for n = 12, 13
and the Fibonacci-derived words g_m c x (g_m = left factor of f_m of length lambda_m - 2) for m <= 14."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from words import fib_words, words
_src = open(__file__.rsplit('/', 1)[0] + '/r5_r6_borders.py').read().split('# ---- 1.1.3a,b')[0]
exec(_src)  # definitions only (psi_alg, r_of, lam)
for n in (12, 13):
    best = (-1, None)
    for w in words('abc', n):
        _, run, _ = psi_alg(w, False)
        if run > best[0]:
            best = (run, w)
    print('ternary n =', n, 'max delay', best, 'r(n) =', r_of(n))
f = fib_words(20)
for m in range(5, 15):
    g = f[m][:len(f[m]) - 2]
    for x in 'abc':
        w = g + 'c' + x
        _, run, _ = psi_alg(w, False)
        print('m', m, 'n = |g_m c x| =', len(w), 'lambda_m =', lam[m], 'x =', x, 'delay', run, 'r(n) =', r_of(len(w)))
