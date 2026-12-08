"""H6 follow-up: the number of tests of Clone line 10 with p defined, against
the bound n that a globally strict potential (proof of Thm 2.4.8, p. 131)
would give; and the binary loop2 maximisers.
usage: python3 clone_tests.py K N"""
import sys
from check import normal_forms, potentials
import algos

K, N = int(sys.argv[1]), int(sys.argv[2])
for n in range(1, N + 1):
    best, bw, over = -1, None, 0
    for y in normal_forms(K, n):
        s1, s2 = potentials(y)
        t = sum(len(c) for c in s2)
        if t > n:
            over += 1
        if t > best:
            best, bw = t, y
    print('n=%d max defined clone-loop tests=%d (%s); words with more than n: %d' % (n, best, bw, over), flush=True)
