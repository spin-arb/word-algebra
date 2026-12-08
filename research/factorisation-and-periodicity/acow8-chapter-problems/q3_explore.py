"""Q3 follow-up (not a changed rule): the set of (n, p, q) where Problem 8.1.4 fails, binary n <= 16."""
import sys
sys.path.insert(0, '.')
from finite import periodic_words
from math import gcd
from collections import defaultdict
fails = defaultdict(list)
for k, nmax in ((2, 16), (3, 10)):
    for n in range(2, nmax + 1):
        for p in range(1, n):
            for q in range(1, n):
                if p == q or p + q > n:
                    continue
                Ws = set(periodic_words(k, n, q))
                for v in periodic_words(k, n, p):
                    for t in range(n):
                        for c in 'abc'[:k]:
                            if c == v[t]:
                                continue
                            w = v[:t] + c + v[t + 1:]
                            if w in Ws:
                                fails[(k, n, p, q)].append((v, w, t + 1))
for key in sorted(fails):
    print(key, len(fails[key]), fails[key][:2])
