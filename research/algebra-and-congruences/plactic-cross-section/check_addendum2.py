"""Addendum checks A5-A6 (rule frozen in log.md, 2026-12-05 21:00 UTC)."""
import itertools
import sys
from check_plactic import P, key, shape

ok = True
for n, M in ((3, 9), (4, 7)):
    good = True
    for m in range(M + 1):
        byP, byChain = {}, {}
        for w in itertools.product(range(1, n + 1), repeat=m):
            chain = tuple(shape(P(tuple(x for x in w if x <= c))) for c in range(1, n + 1))
            byP.setdefault(key(P(w)), set()).add(chain)
            byChain.setdefault(chain, set()).add(key(P(w)))
        if any(len(s) != 1 for s in byP.values()) or any(len(s) != 1 for s in byChain.values()):
            good = False
    print('PASS' if good else 'FAIL', f'A5 shape chain characterises classes, n={n}, m<={M}'); ok &= good
found = None
for m in range(10):
    seen = {}
    for w in itertools.product((1, 2, 3), repeat=m):
        sig = (tuple(w.count(c) for c in (1, 2, 3)),
               key(P(tuple(x for x in w if x <= 2))), key(P(tuple(x for x in w if x >= 2))))
        t = key(P(w))
        if sig in seen and seen[sig][0] != t:
            found = (seen[sig][1], w); break
        seen.setdefault(sig, (t, w))
    if found: break
print('A6 adjacent two-letter restrictions + evaluation separate classes on {1,2,3}^<=9:',
      'NO, counterexample ' + str(found) if found else 'no collision found (evidence only)')
sys.exit(0 if ok else 1)
