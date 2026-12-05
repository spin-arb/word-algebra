"""Addendum checks A1-A4 (rule frozen in log.md, 2026-12-05 20:40 UTC)."""
import itertools
import sys
from check_plactic import P, key, knuth_classes

ok = True
def eq(u, v): return key(P(u)) == key(P(v))
a, b = 1, 2
A1 = eq((a, b, a), (b, a, a)) and eq((b, a, b), (b, b, a)) and not eq((a, b), (b, a))
print('PASS' if A1 else 'FAIL', 'A1 non-cancellative both sides'); ok &= A1
cls = set()
for m in range(0, 9):
    for w in itertools.product((1, 2), repeat=m):
        if eq(w + (1,), (1,) + w) and eq(w + (2,), (2,) + w):
            cls.add(key(P(w)))
expected = {key(P((2, 1) * k)) for k in range(0, 5)}
A2 = cls == expected
print('PASS' if A2 else 'FAIL', 'A2 centre of Pl_2 up to length 8 =', sorted(cls)); ok &= A2
A3 = True
for n in (2, 3):
    found = None
    for m in range(0, 5):
        words = list(itertools.product(range(1, n + 1), repeat=m))
        for c in knuth_classes(words):
            imgs = {key(P(tuple(n + 1 - x for x in w))) for w in c}
            if len(imgs) > 1:
                found = sorted(c); break
        if found: break
    print('PASS' if found else 'FAIL', f'A3 complement-only fails on n={n}:', found); A3 &= bool(found)
ok &= A3
A4 = True
for m in range(0, 10):
    words = list(itertools.product((1, 2, 3), repeat=m))
    for c in knuth_classes(words):
        for cut in (1, 2, 3):
            for keep in (lambda x: x <= cut, lambda x: x >= cut):
                if len({key(P(tuple(x for x in w if keep(x)))) for w in c}) != 1:
                    A4 = False
print('PASS' if A4 else 'FAIL', 'A4 one-sided erasures descend on {1,2,3}^<=9'); ok &= A4
sys.exit(0 if ok else 1)
