"""(S) symmetric case, extended: depth of g(m) = w_1^m ... w_L^m, i.e. the least m >= 1 with
g(m) not in r^* where r = primitive root of g(1); reports the histogram of depths (m <= 9)."""
import itertools, sys, time
from search import prim_root, words, in_root
def depth(ws, mmax=9):
    g1 = "".join(ws)
    if not g1: return None
    r = prim_root(g1)
    for m in range(2, mmax+1):
        if not in_root("".join(w*m for w in ws), r): return m
    return None  # >= mmax+1 (includes all-powers-of-r families)
for (L, ml, alph) in [(4, 3, "ab"), (5, 3, "ab"), (6, 2, "ab"), (4, 4, "ab"), (3, 3, "abc"), (5, 2, "abc")]:
    t = time.time(); hist = {}; ex = {}
    W = [w for w in words(ml, alph) if w]   # empty words only shorten L
    for ws in itertools.product(W, repeat=L):
        d = depth(ws)
        hist[d] = hist.get(d, 0) + 1
        ex.setdefault(d, ws)
    print(f"L={L} |w|<={ml} alphabet {alph}: depth histogram {dict(sorted(hist.items(), key=lambda x: (x[0] is None, x[0] or 0)))}; examples {ex} ({time.time()-t:.0f}s)", flush=True)
