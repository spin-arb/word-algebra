"""Checks for Lothaire II Problem 4.5.3 (weakly permutable vs permutable).

B: the Brandt semigroup of matrix units e_ij (i, j indices) with a zero.
C: the bicyclic monoid <p, q | pq = 1>, element q^a p^b written (a, b),
   (a,b)(c,d) = (a - b + m, d - c + m), m = max(b, c).
Every test prints PASS/FAIL; the script exits non-zero on any FAIL.
"""
import itertools, random, sys

FAILS = []
def report(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok: FAILS.append(name)

def bmul(x, y):
    if x is None or y is None: return None
    return (x[0], y[1]) if x[1] == y[0] else None
def brandt(k):
    return [None] + [(i, j) for i in range(k) for j in range(k)]

def cmul(x, y):
    a, b = x; c, d = y; m = max(b, c)
    return (a - b + m, d - c + m)

def prod(seq, mul):
    r = seq[0]
    for s in seq[1:]: r = mul(r, s)
    return r
def ordering_values(seq, mul):
    n = len(seq)
    return {p: prod([seq[i] for i in p], mul) for p in itertools.permutations(range(n))}
def weakly_ok(seq, mul):
    v = list(ordering_values(seq, mul).values())
    return len(set(v)) < len(v)
def permutable(seq, mul):
    n = len(seq); ident = tuple(range(n)); t = prod(seq, mul)
    return any(prod([seq[i] for i in p], mul) == t for p in itertools.permutations(range(n)) if p != ident)
def least_perm(els, mul, cap):
    for n in range(2, cap + 1):
        if all(permutable(s, mul) for s in itertools.product(els, repeat=n)): return n
    return None

# B1: B is not weakly 2-permutable (non-commutative).
report("B1 Brandt not weakly 2-permutable", not weakly_ok([(0, 0), (0, 1)], bmul))
# B2: every triple of B_omega has two orderings with equal products.
# A triple uses at most 6 indices, and an injective relabelling of indices is an
# isomorphism of the generated Brandt subsemigroups, so B_6 is exhaustive.
els = brandt(6)
bad = [s for s in itertools.product(els, repeat=3) if not weakly_ok(s, bmul)]
report("B2 B_omega weakly 3-permutable (exhaustive on B_6, %d triples)" % len(els) ** 3, not bad, str(bad[:1]))
# B3: the chain e_{01}, e_{12}, ..., e_{n-1,n} is not permutable, n = 2..8.
ok = all(not permutable([(i, i + 1) for i in range(n)], bmul) for n in range(2, 9))
report("B3 Brandt chain non-permutable for n = 2..8", ok)
# B4: least n with B_k n-permutable, small k (finite, hence permutable).
for k, cap in ((1, 3), (2, 4), (3, 5)):
    print("INFO pi(B_%d) = %s (None means above the cap %d; the chain gives pi >= %d)" % (k, least_perm(brandt(k), bmul, cap), cap, k))

# C1: the walk formula. Product of (a_i, b_i) is (-M, D - M) with D = sum(b_i - a_i)
# and M = min_k (P_{k-1} - a_k), P the prefix sums of b_i - a_i.
def walk(seq):
    P = 0; M = 0
    for a, b in seq:
        M = min(M, P - a); P += b - a
    return (-M, P - M)
rng = random.Random(20261208)
ok = True
for _ in range(20000):
    n = rng.randint(1, 7)
    seq = [(rng.randint(0, 9), rng.randint(0, 9)) for _ in range(n)]
    if prod(seq, cmul) != walk(seq): ok = False; break
report("C1 bicyclic walk formula (20000 random tuples, length 1-7)", ok)
# C2: not weakly 3-permutable: all six orderings distinct.
w = [(0, 2), (1, 3), (4, 0)]
report("C2 bicyclic not weakly 3-permutable, witness %s" % w, not weakly_ok(w, cmul),
       str(sorted(ordering_values(w, cmul).values())))
# C3: weakly 4-permutable: exhaustive on 4-tuples of distinct elements of [0,W]^2,
# plus random tuples with large entries, plus the proof's specific pair.
W = 5
grid = [(a, b) for a in range(W + 1) for b in range(W + 1)]
bad = None; count = 0
for s in itertools.combinations(grid, 4):
    count += 1
    if not weakly_ok(s, cmul): bad = s; break
report("C3a bicyclic weakly 4-permutable on all %d 4-sets from [0,%d]^2" % (count, W), bad is None, str(bad))
def proof_pair(seq):
    """The two orderings named in the proof: S* (others with negative net) then e, then the rest."""
    n = len(seq); best = None
    for e in range(n):
        S = [i for i in range(n) if i != e and seq[i][1] - seq[i][0] < 0]
        val = sum(seq[i][1] - seq[i][0] for i in S) - seq[e][0]
        if best is None or val < best[0]: best = (val, e, S)
    val, e, S = best
    R = [i for i in range(n) if i != e and i not in S]
    base = S + [e] + R
    if len(S) >= 2: other = [S[1], S[0]] + S[2:] + [e] + R
    else: other = S + [e] + [R[1], R[0]] + R[2:]
    return val, base, other
ok = True
for _ in range(20000):
    n = rng.randint(4, 7)
    seq = [(rng.randint(0, 40), rng.randint(0, 40)) for _ in range(n)]
    val, o1, o2 = proof_pair(seq)
    p1 = prod([seq[i] for i in o1], cmul); p2 = prod([seq[i] for i in o2], cmul)
    allmin = max(walk([seq[i] for i in p])[0] for p in itertools.permutations(range(n))) if n <= 5 else None
    if o1 == o2 or p1 != p2 or p1[0] != -val or (allmin is not None and allmin != -val):
        ok = False; print("  counterexample", seq, o1, o2); break
report("C3b proof's two orderings agree and attain the least minimum (20000 random tuples, n = 4..7, entries <= 40)", ok)
# C4: (k, k+1), k = 0..n-1, i.e. p, q p^2, q^2 p^3, ..., is not permutable.
ok = all(not permutable([(k, k + 1) for k in range(n)], cmul) for n in range(2, 9))
report("C4 bicyclic staircase (k, k+1) non-permutable for n = 2..8", ok)

# M: mutation checks. A permutability test that also admits the identity permutation
# must make B3 fail; a wrong bicyclic product (min instead of max) must break C1.
def mut_permutable(seq, mul):
    t = prod(seq, mul)
    return any(prod([seq[i] for i in p], mul) == t for p in itertools.permutations(range(len(seq))))
mut_c = lambda x, y: (x[0] - x[1] + min(x[1], y[0]), y[1] - y[0] + min(x[1], y[0]))
report("M1 identity-admitting permutability test detected by B3", mut_permutable([(i, i + 1) for i in range(3)], bmul))
report("M2 mutation of bicyclic product detected by C1",
       any(prod(s, mut_c) != walk(s) for s in [[(1, 0), (0, 1)], [(0, 2), (3, 1)]]))
sys.exit(1 if FAILS else 0)
