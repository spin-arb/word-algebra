#!/usr/bin/env python3
"""Probe S1: does a per-block involution explain #(C1 only) = #(C2 only)?

For a block of size m and evaluation run count r >= r_x(sigma), record
(alpha, alpha') = (std of sigma on the exit sub-block, std of the exit map tau).
If, for both blocks, the stratified counts (by m, r_x, r) were invariant under an
involution T with T(alpha, alpha') = (g(alpha'), g'(alpha)) compatible with the
(C1)/(C2) equations, the equality would follow.  Tested T: swap, swap+invert,
invert.  Independent of the original investigation's code.
"""
import sys
from collections import Counter
from independent_check import cycles, des, std, exit_map


def a_side(m):
    out = {}
    for s in cycles(m):
        rx = m - 1 - min(des(s)) if m >= 2 else 1
        for r in range(max(1, rx), m + 1):
            al = std([s[x] for x in range(m - r, m)])
            al2 = std(exit_map(s, set(range(m - r))))
            out.setdefault((rx, r), Counter())[(al, al2)] += 1
    return out


def b_side(m):
    out = {}
    for s in cycles(m):
        rx = 1 + max(des(s)) if m >= 2 else 1
        for r in range(max(1, rx), m + 1):
            be = std([s[y] for y in range(r)])
            be2 = std(exit_map(s, set(range(r, m))))
            out.setdefault((rx, r), Counter())[(be, be2)] += 1
    return out


def inv(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return tuple(q)


TRANSFORMS = {
    'swap': lambda x, y: (y, x),
    'swap+invert': lambda x, y: (inv(y), inv(x)),
    'invert': lambda x, y: (inv(x), inv(y)),
}

if __name__ == '__main__':
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for name, T in TRANSFORMS.items():
        bad = 0
        for m in range(2, M + 1):
            for f in (a_side, b_side):
                for key, c in f(m).items():
                    for (x, y), v in c.items():
                        bad += c[T(x, y)] != v
        print(f'{name}: asymmetric stratum entries for 2<=m<={M}: {bad}')
