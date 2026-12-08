"""Checks E1-E8 for bbwt-ends-and-fixed-points. Run: python3 check.py > check.out"""
import os, sys, itertools, random
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ends import *  # noqa

RANGES = [(2, 14), (3, 9), (4, 7)]   # frozen in LOG.md
fails = Counter(); counts = Counter(); first = {}
def ok(tag, cond, ex=None):
    counts[tag] += 1
    if not cond:
        fails[tag] += 1; first.setdefault(tag, ex)

def lead(w, x): return len(w) - len(tuple(itertools.dropwhile(lambda y: y == x, w)))
def trail(w, x): return lead(w[::-1], x)

# E1 greatest-letter run law: trailing z-run of BBWT(w) = leading z-run of w; dually leading a-run of BBWT(w) = trailing a-run of w
for q, N in RANGES:
    for n in range(1, N + 1):
        for w in words(q, n):
            L = bbwt(w)
            ok('E1a trail_z(BBWT w) = lead_z(w)', trail(L, q - 1) == lead(w, q - 1), w)
            ok('E1b lead_a(BBWT w) = trail_a(w)', lead(L, 0) == trail(w, 0), w)
            if q == 2:
                ok('E2 binary: BBWT(w)[-1] = w[0]', L[-1] == w[0], w)
            if L == w:
                x = w[0]
                if x in (0, q - 1):
                    ok('E3 fixed point, end letter extreme: equal end runs', lead(w, x) == trail(w, x), w)
                else:
                    ok('E3x fixed point, middle end letter: equal end runs (observation; may fail)', lead(w, x) == trail(w, x), w)

# E4 ternary middle-letter counterexample
cx = (1, 1, 0, 1, 2, 1, 1, 0, 1)
ok('E4 bbabcbbab is a fixed point with end runs 2 and 1', bbwt(cx) == cx and lead(cx, 1) == 2 and trail(cx, 1) == 1, cx)

# E5 rank laws on all binary words n <= 14
for n in range(1, 15):
    for w in words(2, n):
        L = bbwt(w)
        ok('E5a b-side rank law', bbwt_rank_b(w) == L, w)
        ok('E5b a-side rank law', bbwt_rank_a(w) == L, w)

# E6 cone affinity (r = 1..4, both letters) and exact fixed-point systems
rnd = random.Random(1)
cone_out = []
solutions = {}
for side in 'ba':
    F = F_b if side == 'b' else F_a; tgt = target_b if side == 'b' else target_a
    for r in range(1, 5):
        sols = []
        for wo in weak_orders(r):
            A = affine_fit(F, wo, r); c = len(wo)
            for _ in range(25):
                p = [rnd.randint(0, 9)] + [rnd.randint(1, 9) for _ in range(c - 1)]
                ok(f'E6 F_{side} affine on each weak-order cone (r={r})', F(gaps_from(p, wo, r)) == eval_affine(A, p, r), (wo, p))
            M, rhs, G = fixed_system(A, wo, r, tgt)
            sol = solve_affine(M, rhs)
            if r <= 3:
                cone_out.append((side, r, [[t + 1 for t in cl] for cl in wo], A, sol))
            sols.append((wo, A, sol))
        solutions[(side, r)] = sols

# E7 brute-force fixed points with exactly r occurrences vs cone solutions (affine maps only, no BBWT)
def cone_fixed(side, r, N):
    out = set()
    for wo, A, sol in solutions[(side, r)]:
        if sol is None: continue
        c = len(wo); tgt = target_b if side == 'b' else target_a
        def params(prefix, total):
            if len(prefix) == c:
                yield prefix; return
            lo = 0 if not prefix else 1
            for x in range(lo, N + 1 - total):
                yield from params(prefix + [x], total + x)
        for p in params([], 0):
            g = gaps_from(p, wo, r)
            word = fixed_word_b(g) if side == 'b' else fixed_word_a(g)
            if len(word) > N: continue
            if eval_affine(A, p, r) == tgt(g):
                out.add(word)
    return out
BF = {3: 40, 4: 28}
brute_counts = {}
for side in 'ba':
    x = 1 if side == 'b' else 0
    for r, N in BF.items():
        bf = set()
        for n in range(r, N + 1):
            for P in itertools.combinations(range(n), r):
                w = [1 - x] * n
                for i in P: w[i] = x
                w = tuple(w)
                if bbwt(w) == w: bf.add(w)
        cf = cone_fixed(side, r, N)
        ok(f'E7 fixed points with exactly {r} {"b" if x else "a"}s, n <= {N}: brute force = cone solutions', bf == cf, (sorted(bf ^ cf)[:3]))
        brute_counts[(side, r)] = sorted(Counter(len(w) for w in bf).items())

# E8 the r = 3 families as stated in the record, against brute force
def fam_b(N):
    s = set()
    for m in range(N):
        for (i, j, k) in [(0, m, 2 * m), (3 * m + 1, m, 4 * m + 1), (3 * m + 1, m, 2 * m), (6 * m + 2, 3 * m + 1, 2 * m)]:
            w = fixed_word_b([i, j, k])
            if len(w) <= N: s.add(w)
    return s
def fam_a(N):
    s = set()
    for m in range(N):
        for g in [(2 * m, m, 0), (2 * m, 3 * m, 6 * m + 1), (4 * m + 1, m, 3 * m + 1), (2 * m + 1, m, 3 * m + 2)]:
            w = fixed_word_a(list(g))
            if len(w) <= N: s.add(w)
    return s
for side, fam in (('b', fam_b), ('a', fam_a)):
    ok(f'E8 r = 3 {side}-families = cone solutions, n <= 40', fam(40) == cone_fixed(side, 3, 40))

# E9 staircase corollary of R1: with G1 >= ... >= Gr the gaps of u = a^g1 b ... a^gr b sorted decreasingly (G(r+1) = 0),
# BBWT(u) = b a^x1 b ... b a^xr with x_t - t (G_t - G_(t+1)) in [-r, r-2] for t < r and x_r - r G_r in [0, r-1]
for n in range(1, 15):
    for w in words(2, n):
        if not w or w[-1] != 1: continue
        g = []; run = 0
        for x in w:
            if x == 0: run += 1
            else: g.append(run); run = 0
        r = len(g); G = sorted(g, reverse=True) + [0]
        L = bbwt(w); p = [i for i, x in enumerate(L) if x == 1]
        xs = [p[t + 1] - p[t] - 1 for t in range(r - 1)] + [len(L) - 1 - p[-1]]
        good = all(-r <= xs[t] - (t + 1) * (G[t] - G[t + 1]) <= r - 2 for t in range(r - 1)) and 0 <= xs[-1] - r * G[r - 1] <= r - 1
        ok('E9 staircase bounds', good, w)

def fmt(w): return ''.join('ab'[x] for x in w)
print('Cone data, r <= 3 (classes listed from smallest gap to largest; F = const + sum_k p_k col_k; fixed-point solution set in p over Q)')
for side, r, wo, A, sol in cone_out:
    s = 'none' if sol is None else 'p = ' + str([str(x) for x in sol[0]]) + ' + span' + str([[str(x) for x in v] for v in sol[1]])
    print(f'  {side} r={r} {wo}: const {A[0]} cols {A[1]} | {s}')
print()
print('Fixed points by length (brute force):')
for k, v in brute_counts.items(): print(' ', k, v)
print()
for tag in sorted(counts):
    print(f'{tag}: {counts[tag]} cases, {fails[tag]} failures' + (f'  first: {first[tag]}' if tag in first else ''))
print('TOTAL failures (excluding E3x observation)', sum(v for k, v in fails.items() if not k.startswith('E3x')))
