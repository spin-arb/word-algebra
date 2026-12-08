"""S7: Problem 6.2.10(c). Search a finite maximal code containing X0 = {a, aba, babaab}:
randomised greedy completion with words of length <= W, accepted when Kraft sum = 1, then
confirmed complete by codes.is_complete. Usage: python3 maximal_completion.py W tries seed"""
import sys, random, time
from fractions import Fraction
from itertools import product
import lib, codes

W, tries, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
X0 = frozenset({"a", "aba", "babaab"})
rng = random.Random(seed)
words = ["".join(p) for n in range(1, W + 1) for p in product("ab", repeat=n)]
def kraft(X): return sum(Fraction(1, 2 ** len(x)) for x in X)
best = None
t0 = time.time()
for t in range(tries):
    X = set(X0)
    order = words[:]
    rng.shuffle(order)
    order.sort(key=len)  # shortest first, random within a length
    for w in order:
        if w in X:
            continue
        if kraft(X) + Fraction(1, 2 ** len(w)) > 1:
            continue
        if lib.is_code(X | {w}):
            X.add(w)
        if kraft(X) == 1:
            break
    if kraft(X) == 1:
        comp = codes.is_complete(frozenset(X), "ab")
        cand = (lib.Lg(X), len(X), sorted(X, key=lambda w: (len(w), w)))
        print("try", t, "maximal (Kraft 1); complete:", comp, cand)
        if comp and (best is None or cand < best):
            best = cand
print("best:", best)
print(f"S7 W={W} tries={tries} seed={seed} time={time.time()-t0:.1f}s")
