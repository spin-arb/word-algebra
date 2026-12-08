"""(S) Is every family with g(1), g(2), g(3) in r^* made of powers of r (H3)?
Exhaustive over the ranges below; prints counterexamples if any."""
import itertools, time
from search import prim_root, words, in_root
for (L, ml, alph) in [(4, 3, "ab"), (5, 3, "ab"), (6, 2, "ab"), (4, 4, "ab"), (3, 3, "abc"), (5, 2, "abc"), (3, 6, "ab"), (2, 8, "ab")]:
    t = time.time(); n3 = 0; bad = []
    W = [w for w in words(ml, alph) if w]
    for ws in itertools.product(W, repeat=L):
        r = prim_root("".join(ws))
        if all(in_root("".join(w*m for w in ws), r) for m in (2, 3)):
            n3 += 1
            if not all(in_root(w, r) for w in ws): bad.append(ws)
    print(f"L={L} |w|<={ml} alphabet {alph}: {len(W)**L} families, {n3} with g(1..3) in r^*, of which not all w_i in r^*: {len(bad)} {bad[:3]} ({time.time()-t:.0f}s)", flush=True)
