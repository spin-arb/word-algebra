#!/usr/bin/env python3
"""Sanity (evidence only): brute-force every closure state of desub_run.py in a prefix of
its level word, with bf.search of research/equations-and-constraints/acow3-bacbc-desubstitution
(imported read-only).  r3_run.py CLOSURE N M"""
import os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'acow3-bacbc-desubstitution'))
import bf

HC = {'0': '00110', '1': '02102', '2': '01220', '3': '22112'}
HA = {'0': '0011', '1': '0022', '2': '0121', '3': '0212'}
N, M = int(sys.argv[2]), int(sys.argv[3])
b4 = bf.word('b4', N)
words = {'b4': b4, 'hb4c': ''.join(HC[c] for c in b4)[:N], 'hb4a': ''.join(HA[c] for c in b4)[:N]}

def check(line):
    st = line.split(' -> ')[0]
    lv, form = st.split(':', 1)
    if not form:
        return st, 'EMPTY'
    return st, bf.search(words[lv], form.lower(), M)

if __name__ == '__main__':
    lines = open(sys.argv[1]).read().splitlines()
    with Pool(4) as p:
        res = p.map(check, lines, chunksize=20)
    bad = [(s, r) for s, r in res if r]
    print('states', len(res), 'prefix', N, 'max image', M, 'occurrences found', len(bad))
    for s, r in bad[:20]:
        print('  ', s, r)
