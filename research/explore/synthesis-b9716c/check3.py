"""Third-freeze check K9 of LOG.md. Run: python3 check3.py > check3.out"""
from collections import Counter
from common import *

rearr, biword, bb = lib()
FAIL = Counter()


def stdC(w):
    n = len(w); y = sorted(w)
    start = {}
    for i, a in enumerate(y, 1):
        start.setdefault(a, i)  # block starts at L+1
    def key(i):  # i is 1-based position
        a = w[i - 1]; L1 = start[a]
        return (a, 0 if i >= L1 else 1, i)
    order = sorted(range(1, n + 1), key=key)
    s = [0] * n
    for r, i in enumerate(order, 1):
        s[i - 1] = r
    return tuple(s)


den_w = lambda w: biword.den_via_circuit(w, max(w) if w else 1)
den_p = lambda s: biword.den_via_circuit(s, len(s) if s else 1)
ex = {}
nw = 0
for w in W():
    s = stdC(w)
    if exc(w) != exc(s):
        FAIL["K9.exc"] += 1; ex.setdefault("K9.exc", (w, s))
    if den_w(w) != den_p(s):
        FAIL["K9.den"] += 1; ex.setdefault("K9.den", (w, s, den_w(w), den_p(s)))
    nw += 1
ncl = 0; desc = Counter()
for n in range(1, 9):
    P = perms(n) if n <= 6 else None
    full = frozenset(range(1, n))
    for c in compositions(n):
        R = rearrangements(c)
        img = {stdC(w) for w in R}
        if len(img) != len(R):
            FAIL["K9.injective"] += 1
        if n <= 6:
            S = partial_sums(c)
            desc["iDes"] += img == {s for s in P if iDes(s) <= S}
            desc["iAsc"] += img == {s for s in P if (full - iDes(s)) <= S}
            desc["total"] += 1
        ncl += 1
print(f"K9: {nw} words; {ncl} classes; failures {dict(FAIL)}; first examples {ex}")
print(f"  reported: images equal to iDes-fibre {desc['iDes']} of {desc['total']}, to iAsc-fibre {desc['iAsc']} of {desc['total']} (n<=6)")
