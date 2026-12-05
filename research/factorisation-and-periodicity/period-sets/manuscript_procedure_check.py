"""Exploratory check (not a frozen rule) of the manuscript's letter-by-letter Case 1 procedure.

Run from this directory: python3 -I manuscript_procedure_check.py
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from witness import least_period  # noqa: E402
# Manuscript procedure (p.243-245): build u letter by letter, each new letter placed at the
# centre of the current filler; after inserting i letters, w u_i w must have no period < |w|+i.
# Read p.245: order a1, a_m, a2, a_{m-1}, ... i.e. filler grows outside-in? We test both readings.
def outside_in(w, m):
    left, right = '', ''
    for i in range(m):
        ok = None
        for c in 'ab':
            nl, nr = (left + c, right) if i % 2 == 0 else (left, c + right)
            u = nl + nr
            if least_period(w + u + w) == len(w) + len(u):
                ok = (nl, nr); break
        if ok is None:
            return None
        left, right = ok
    return left + right
def centre_insert(w, m):
    u = ''
    for i in range(m):
        pos = (len(u) + 1) // 2
        for c in 'ab':
            v = u[:pos] + c + u[pos:]
            if least_period(w + v + w) == len(w) + len(v):
                u = v; break
        else:
            return None
    return u
stuck_oi, stuck_ci, tot = [], [], 0
for k in range(1, 12):
    for t in itertools.product('ab', repeat=k):
        w = ''.join(t)
        for m in range(1, k + 4):
            tot += 1
            if outside_in(w, m) is None: stuck_oi.append((w, m))
            if centre_insert(w, m) is None: stuck_ci.append((w, m))
print('cases', tot, 'outside-in greedy stuck', len(stuck_oi), stuck_oi[:5], 'centre-insert greedy stuck', len(stuck_ci), stuck_ci[:5])
