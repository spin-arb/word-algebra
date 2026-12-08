"""S3: Problem 6.2.9. For codes Y (over {a,b}) and Z (over the first Card(Y) letters,
Alph(Z) = that alphabet) with bounded delays, X = Y o Z is a code (Prop. 6.2.10) with
delay d_X <= d_Y + d_Z. Usage: python3 compose_delay.py LY LZ (max total lengths)."""
import sys, time
from collections import Counter
import lib

LY, LZ = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
Ys = [Y for c in (2, 3) for L in range(c, LY + 1) for Y in lib.sets_by_total_length("ab", c, L)
      if lib.is_code(Y)]
fails, n, tight, slack = 0, 0, 0, Counter()
ex_tight = None
zcache = {}
for Y in Ys:
    dY = lib.delay_graph(Y)
    if dY == lib.INF:
        continue
    B = lib.LETTERS[:len(Y)]
    if B not in zcache:
        zcache[B] = [(Z, lib.delay_graph(Z)) for c in (1, 2, 3, 4) for L in range(c, LZ + 1)
                     for Z in lib.sets_by_total_length(B, c, L)
                     if lib.alph(Z) == frozenset(B) and lib.is_code(Z)]
    for Z, dZ in zcache[B]:
        if dZ == lib.INF:
            continue
        X = lib.compose(Y, Z)
        n += 1
        if not lib.is_code(X):
            fails += 1; print("FAIL 6.2.10 code", sorted(Y), sorted(Z)); continue
        dX = lib.delay_graph(X)
        if dX > dY + dZ:
            fails += 1; print("FAIL 6.2.9", sorted(Y), dY, sorted(Z), dZ, sorted(X), dX)
        slack[dY + dZ - dX] += 1
        if dX == dY + dZ and dY > 0 and dZ > 0 and ex_tight is None:
            ex_tight = (sorted(Y), dY, sorted(Z), dZ, sorted(X), dX)
print("pairs", n, "slack distribution", dict(sorted(slack.items())))
print("first tight example with dY,dZ>0:", ex_tight)
print(f"S3 LY={LY} LZ={LZ} failures={fails} time={time.time()-t0:.1f}s")
