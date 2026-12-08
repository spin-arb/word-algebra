#!/usr/bin/env python3
"""Brute-force occurrence search (evidence only, R2(c) and R3).

bf.py WORD FORMULA N M [K] : search the length-N prefix of WORD (tm, b4, hb4) for an
occurrence of FORMULA (fragments over variables a-h, constants 0-9) with every
variable image of length between K (default 1) and M.  Prints the first occurrence found or NONE.
Written independently of desub.py: it builds the prefix by iterating the
morphisms and tests factors with Python substring search.
"""
import sys

PHI = {'0': '01', '1': '21', '2': '03', '3': '23'}
H = {'0': '00112', '1': '10122', '2': '00221', '3': '20211'}
MU = {'0': '01', '1': '10'}


def fixed(m, n):
    s = '0'
    while len(s) < n:
        s = ''.join(m[c] for c in s)
    return s


def word(name, n):
    if name == 'tm':
        return fixed(MU, n)
    if name == 'b4':
        return fixed(PHI, n)
    if name == 'hb4':
        return ''.join(H[c] for c in fixed(PHI, n // 5 + 1))[:n]
    raise SystemExit('unknown word')


def search(y, formula, M, K=1):
    frags = formula.split('.')
    vs = []
    for f in frags:
        for c in f:
            if c.isalpha() and c not in vs:
                vs.append(c)
    facs = sorted({y[i:i + k] for k in range(K, M + 1) for i in range(len(y) - k + 1)}, key=len)
    img = {}

    def inst(f):
        return ''.join(img.get(c, c) if c.isalpha() else c for c in f)

    def ok():
        for f in frags:
            if all((not c.isalpha()) or c in img for c in f):
                if inst(f) not in y:
                    return False
        return True

    def rec(i):
        if i == len(vs):
            return dict(img)
        for u in facs:
            img[vs[i]] = u
            if ok():
                r = rec(i + 1)
                if r:
                    return r
            del img[vs[i]]
        return None

    return rec(0)


if __name__ == '__main__':
    name, formula, N, M = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    K = int(sys.argv[5]) if len(sys.argv) > 5 else 1  # minimum image length
    y = word(name, N)
    r = search(y, formula, M, K)
    print(name, formula, 'prefix', N, 'max image', M, '->', r if r else 'NONE')
