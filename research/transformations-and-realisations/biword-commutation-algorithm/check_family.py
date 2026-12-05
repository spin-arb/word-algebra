"""R5 (frozen in README section 1, attempt 3, before running): the family of commutation rules.

Q is taken bi-symmetric off the diagonal; values with z = t are irrelevant to Com.
Claims tested:
  F1  for every Q with Q => Q_H (on z != t), exc w = des T(w, Q) on every word;
  F2  T(., Q_true) is the identity map;
  F3  (local) exc is Com_Q-invariant on all circuits iff Q => Q_H on z != t, x != y;
  F4  (local) den is Com_Q-invariant on all circuits iff Q = Q_H on z != t;
  F5  for each single-orbit flip Q of Q_H, whether (exc, den) w = (des, maj) T(w, Q) still holds.
Ranges: r = 3, all words of length <= 6; F1 on 300 random Q below Q_H (seed 20261206);
F3/F4 locally over {1..r}^4 plus one prefix letter, r <= 5.
"""
import itertools
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from biword import Q_H, Q_false, Q_true, Q_CF, T, com, den_circuit, den_closed, des, exc, exc_circuit, maj_classical  # noqa: E402

r = 3
X = list(range(1, r + 1))
quads = list(itertools.product(X, repeat=4))


def orbit(q):
    x, y, z, t = q
    return min([(x, y, z, t), (y, x, z, t), (x, y, t, z), (y, x, t, z)])


orbits = sorted({orbit(q) for q in quads if q[2] != q[3]})
print(f"r = {r}: {len(orbits)} relevant bi-symmetric orbits (z != t); Q_H true on {sum(Q_H(*o) for o in orbits)}")


def from_set(true_orbits):
    s = set(true_orbits)
    return lambda x, y, z, t: (z == t) or (orbit((x, y, z, t)) in s)


classes = defaultdict(list)
for m in range(0, 7):
    for w in itertools.product(X, repeat=m):
        classes[tuple(sorted(w))].append(w)
allwords = [w for c in classes.values() for w in c]


def is_bijective(q):
    return all(len({T(w, q) for w in c}) == len(c) for c in classes.values())


# F2
print("F2 T(., Q_true) = id on all words:", all(T(w, Q_true) == w for w in allwords))

# F1
rng = random.Random(20261206)
H_true = [o for o in orbits if Q_H(*o)]
f1_ok = 0
for k in range(300):
    sub = [o for o in H_true if rng.random() < 0.5]
    q = from_set(sub)
    if is_bijective(q) and all(exc(w) == des(T(w, q)) for w in allwords):
        f1_ok += 1
print(f"F1 random Q below Q_H: {f1_ok}/300 bijective with exc -> des")
for name, q in (("Q_false", Q_false), ("Q_CF", Q_CF), ("Q_H", Q_H)):
    print(f"F1 {name}: bijective {is_bijective(q)}, exc->des {all(exc(w) == des(T(w, q)) for w in allwords)}")


# F3/F4 local characterisations, r <= 5
def local_invariance(q, rr, stat):
    XX = range(1, rr + 1)
    for a, x, y, z, t in itertools.product(XX, repeat=5):
        if z == t:
            continue
        hh, cc = (rr, x, y), (a, z, t)
        h2, c2 = com(hh, cc, 2, q)
        if stat(hh, cc, rr) != stat(h2, c2, rr):
            return False
    return True


exc_stat = lambda h, c, rr: exc_circuit(h, c)
den_stat = lambda h, c, rr: den_circuit(h, c, rr)
f3 = f4 = True
for rr in range(2, 6):
    XX = range(1, rr + 1)
    rel = sorted({orbit(q) for q in itertools.product(XX, repeat=4) if q[2] != q[3]})
    for o in rel:
        # flip one orbit of Q_H and of Q_false-below-Q_H and test both directions
        flipped = (lambda o: lambda x, y, z, t: (z == t) or (Q_H(x, y, z, t) != (orbit((x, y, z, t)) == o)))(o)
        single_true = (lambda o: lambda x, y, z, t: (z == t) or orbit((x, y, z, t)) == o)(o)
        # F3: exc-invariance of 'single_true' holds iff Q_H(o) (or x == y)
        if local_invariance(single_true, rr, exc_stat) != (Q_H(*o) or o[0] == o[1]):
            f3 = False
            print("F3 mismatch", rr, o)
        # F4: den-invariance fails for every single flip of Q_H
        if local_invariance(flipped, rr, den_stat):
            f4 = False
            print("F4 mismatch", rr, o)
    if not local_invariance(Q_H, rr, den_stat):
        f4 = False
print(f"F3 (exc invariant iff Q => Q_H off-diagonal; x = y orbits free): {f3}")
print(f"F4 (den invariant only for Q = Q_H off-diagonal, single flips break it): {f4}")

# F5 global transport for single-orbit flips of Q_H
surv = []
for o in orbits:
    q = (lambda o: lambda x, y, z, t: (z == t) or (Q_H(x, y, z, t) != (orbit((x, y, z, t)) == o)))(o)
    bij = is_bijective(q)
    transport = all((exc(w), den_closed(w)) == (des(T(w, q)), maj_classical(T(w, q))) for w in allwords)
    surv.append((o, bij, transport))
print("F5 single-orbit flips of Q_H (orbit, bijective, (exc,den)->(des,maj) on all words len<=6):")
for s in surv:
    print("  ", s)

# R6 (added after F5, frozen before running): relevance of x = y.
# F6  every commutation performed inside T and inside SORTB (from Delta(T(w))) has distinct top letters;
# F7  T(., Q_CF) = T(., Q_false) on the full R1 range of check.py.
import biword as _bw  # noqa: E402

_orig = _bw.com
seen_equal_tops = [0]


def _spy(h, b, i, q):
    if h[i - 1] == h[i]:
        seen_equal_tops[0] += 1
    return _orig(h, b, i, q)


_bw.com = _spy
R1 = [(rr, m) for rr in (1, 2, 3) for m in range(0, 9)] + [(4, m) for m in range(0, 8)] + [(5, m) for m in range(0, 7)]
n = same = 0
for rr, m in R1:
    for w in itertools.product(range(1, rr + 1), repeat=m):
        for q in (_bw.Q_CF, _bw.Q_H, _bw.Q_false):
            hT, beta = _bw.T(w, q, full=True)
            _bw.sortb(hT, beta, q)
        n += 1
        same += _bw.T(w, _bw.Q_CF) == _bw.T(w, _bw.Q_false)
_bw.com = _orig
print(f"F6 commutations with equal top letters inside T/SORTB over R1 ({n} words x 3 rules): {seen_equal_tops[0]}")
print(f"F7 T(w, Q_CF) == T(w, Q_false): {same}/{n}")
