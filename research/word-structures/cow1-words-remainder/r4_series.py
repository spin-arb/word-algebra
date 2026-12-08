"""R4: Prop. 1.4.1 (star) and Prop. 1.4.2 (characteristic series of union, product, star)."""
import random, sys
from itertools import combinations
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from words import *
from series import *

random.seed(2)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1
        print('FAIL', m)

# Prop 1.4.1
for trial in range(300):
    alpha, L = (('ab', 8) if trial % 2 == 0 else ('abc', 6))
    ws = [w for w in words_upto(alpha, L, 1)]
    sigma = {w: random.randint(-3, 3) for w in random.sample(ws, 12)}
    sigma = {w: c for w, c in sigma.items() if c}
    st = star(sigma, L)
    one_minus = add({'': 1}, neg(sigma))
    check(eq(mul(one_minus, st, L), {'': 1}), 'left inverse')
    check(eq(mul(st, one_minus, L), {'': 1}), 'right inverse')
    # uniqueness: solve (1 - sigma) tau = 1 coefficientwise in length order
    tau = {}
    for w in sorted(words_upto(alpha, L), key=len):
        # <tau,w> = [w==''] + sum_{w=uv, u != ''} <sigma,u><tau,v>
        c = 1 if w == '' else 0
        for i in range(1, len(w) + 1):
            c += sigma.get(w[:i], 0) * tau.get(w[i:], 0)
        if c:
            tau[w] = c
    check(eq(tau, st), 'uniqueness solve')
print(f'R4 Prop 1.4.1: 300 random series (150 binary L=8, 150 ternary L=6); fails so far {fails}')

# Prop 1.4.2 (i), (ii)
def unambiguous(X, Y):
    seen = set()
    for x in X:
        for y in Y:
            if x + y in seen:
                return False
            seen.add(x + y)
    return True

small = list(words_upto('ab', 2))
subsets = [frozenset(c) for r in range(len(small) + 1) for c in combinations(small, r)]
ni = nii = 0
for X in subsets:
    for Y in subsets:
        Z = X | Y
        lhs = char(Z, 8); rhs = add(char(X, 8), char(Y, 8))
        check(eq(lhs, rhs) == (not (X & Y)), ('i', X, Y)); ni += 1
        Z2 = {x + y for x in X for y in Y}
        check(eq(char(Z2, 8), mul(char(X, 8), char(Y, 8), 8)) == unambiguous(X, Y), ('ii', X, Y)); nii += 1
medium = list(words_upto('ab', 4))
for _ in range(3000):
    X = frozenset(random.sample(medium, random.randint(0, 6)))
    Y = frozenset(random.sample(medium, random.randint(0, 6)))
    check(eq(char(X | Y, 8), add(char(X, 8), char(Y, 8))) == (not (X & Y)), 'i rand')
    Z2 = {x + y for x in X for y in Y}
    check(eq(char(Z2, 8), mul(char(X, 8), char(Y, 8), 8)) == unambiguous(X, Y), 'ii rand')
    ni += 1; nii += 1
print(f'R4 Prop 1.4.2 (i): {ni} pairs, (ii): {nii} pairs; fails so far {fails}')

# Prop 1.4.2 (iii)
L = 12
gens = list(words_upto('ab', 3, 1))
codes = noncodes = undecided = 0
undecided_ex = []
def submonoid(X, L):
    S = {''}
    frontier = {''}
    while frontier:
        new = {s + x for s in frontier for x in X if len(s) + len(x) <= L} - S
        S |= new
        frontier = new
    return S
def star_coeffs(X, L):
    """Coefficients of (char X)* on X*, via (1 - X) tau = 1 solved by the recursion of Prop. 1.4.1:
    <tau, w> = sum over x in X with w = x w' of <tau, w'> (the number of X-factorisations of w)."""
    tau = {'': 1}
    layer = {''}
    by_len = {0: {''}}
    for n in range(1, L + 1):
        cand = {x + w for x in X for w in by_len.get(n - len(x), ())} if True else set()
        by_len[n] = set()
        for w in cand:
            c = sum(tau[w[len(x):]] for x in X if w.startswith(x) and w[len(x):] in tau)
            if c:
                tau[w] = c
                by_len[n].add(w)
    return tau
# cross-check the fast recursion against the generic truncated star on 300 sets at L = 8
random.seed(3)
for _ in range(300):
    X = set(random.sample(gens, random.randint(1, 6)))
    check(star_coeffs(X, 8) == star(char(X, 8), 8), ('fast star', X))
for r in range(1, len(gens) + 1):
    for X in combinations(gens, r):
        X = set(X)
        code = sardinas_patterson(X)
        tau = star_coeffs(X, L)
        equal = all(c == 1 for c in tau.values())   # char(X*) has coefficient 1 exactly on X*
        if code:
            codes += 1
            check(equal, ('code but star differs', X))
        else:
            noncodes += 1
            if equal:
                undecided += 1
                undecided_ex.append(sorted(X))
print(f'R4 Prop 1.4.2 (iii): {codes} codes (star = char of X* to length {L} in all), {noncodes} non-codes, of which {undecided} undecided at truncation {L}: {undecided_ex[:5]}')
print('TOTAL FAILS', fails)
