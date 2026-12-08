#!/usr/bin/env python3
"""R3 sanity (evidence only): brute-force every closure state in a prefix of its level word.
r3.py CLOSURE N M"""
import sys
from multiprocessing import Pool
import bf

N, M = int(sys.argv[2]), int(sys.argv[3])
words = {lv: bf.word(lv, N) for lv in ('b4', 'hb4')}

def check(line):
    st = line.split(' -> ')[0]
    lv, form = st.split(':', 1)
    if not form:
        return st, 'EMPTY'
    r = bf.search(words[lv], form.lower(), M)
    return st, r

if __name__ == '__main__':
    lines = open(sys.argv[1]).read().splitlines()
    with Pool(4) as p:
        res = p.map(check, lines, chunksize=20)
    bad = [(s, r) for s, r in res if r]
    print('states', len(res), 'prefix', N, 'max image', M, 'occurrences found', len(bad))
    for s, r in bad[:20]:
        print('  ', s, r)
