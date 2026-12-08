#!/usr/bin/env python3
"""E1: the 2-chop of abacabca is {ab, ba, ac, ca, bc}, the simple formula of Problem 3.3.4.
Terminating search over 3 letters (avoid_search of chop3.py) would prove it 3-unavoidable.
E2: the square aa (2-chop of aa) and ab.ba.aa-type sanity: 2-letter search for the 2-chop of aa.
Run: python3 sharp.py > runs/sharp.out"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check as C, chop3 as D  # noqa: E402
p = (0, 1, 0, 2, 0, 1, 2, 0)
c = C.chop(p, 2)
print("E1 2-chop of abacabca:", sorted(D.name(f) for f in c), "locked:", C.locked(c))
t = time.time()
r = D.avoid_search(sorted(c), 3, target=200, node_cap=10**7, deadline=time.time() + 300)
print("E1 3-letter search:", r[0], r[1] if r[0] != 'long' else len(r[1]), f"({time.time() - t:.1f}s)")
for k in (2, 3):
    r = D.avoid_search([(0, 0)], k, target=60, node_cap=10**6, deadline=time.time() + 60)
    print(f"E2 square aa on {k} letters:", r[0], r[1] if r[0] != 'long' else len(r[1]))


# E1': independent brute force with check.encounter over all ternary words of lengths 7 and 8
def avoiders(frags, k, n):
    import itertools
    out = []
    for w in itertools.product(range(k), repeat=n):
        fs = C.factor_sets(w, n)
        by = {}
        for f in fs:
            by.setdefault(len(f), []).append(f)
        if C.encounter(frags, n, fs, by) is None:
            out.append(w)
    return out
for n in (7, 8):
    a = avoiders(set(c), 3, n)
    print(f"E1' ternary words of length {n} avoiding the formula (brute force): {len(a)}",
          ''.join('xyz'[i] for i in a[0]) if a else '')
