"""R7: Problem 1.4.2, the series system (a.1), (a.2) and the W = {aba} recurrence."""
import sys
from itertools import combinations
from fractions import Fraction
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from words import *
from series import *
import sympy as sp

fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1
        if fails < 20:
            print('FAIL', m)

L = 12
ALL = list(words_upto('ab', L))
A = {'a': 1, 'b': 1}

def has_factor(w, W):
    return any(u in w for u in W)

def sets_for(W):
    P = {w for w in ALL if not has_factor(w, W)}
    X = {}
    for u in W:
        # X_u = A* u - A* W A+ : ends with u, no W-occurrence ending before the last position
        X[u] = {w for w in ALL if w.endswith(u) and not has_factor(w[:-1], W)}
    R = {}
    for u in W:
        for v in W:
            R[(u, v)] = {w[len(u):] for w in (u + t for t in words_upto('ab', max(len(x) for x in W)) ) if False}
    for u in W:
        for v in W:
            # R_{u,v} = {t in A+ - A* v : u t in A* v}; finite: t proper suffix-type, |t| <= |v|
            R[(u, v)] = {t for t in words_upto('ab', len(v), 1) if not t.endswith(v) and (u + t).endswith(v)}
    return P, X, R

def factor_free(W):
    return not any(u != v and u in v for u in W for v in W)

stats = {'ff': [0, 0, 0, 0], 'nff': [0, 0, 0, 0]}   # n, a1 ok, a2 reading R ok, a2 literal L ok
examples = {}
gens = list(words_upto('ab', 3, 1))
Ws = [set(c) for r in (1, 2, 3) for c in combinations(gens, r)]
for W in Ws:
    P, X, R = sets_for(W)
    cP = char(P, L)
    lhs1 = add({'': 1}, mul(cP, char({'a', 'b'}, L), L))
    rhs1 = cP
    for u in W:
        rhs1 = add(rhs1, char(X[u], L))
    a1 = eq(lhs1, rhs1)
    a2R = a2L = True
    Xall = {}
    for u in W:
        Xall = add(Xall, char(X[u], L))
    for u in W:
        lhs = mul(cP, {u: 1}, L)
        rhsR = char(X[u], L)
        rhsL = mul(Xall, {u: 1}, L) if False else char(X[u], L)
        for v in W:
            rhsR = add(rhsR, mul(char(X[v], L), char(R[(v, u)], L), L))
            rhsL = add(rhsL, mul(Xall, char(R[(v, u)], L), L))
        # truncation: compare only words of length <= L (both sides already truncated)
        a2R &= eq(lhs, rhsR)
        a2L &= eq(lhs, rhsL)
    key = 'ff' if factor_free(W) else 'nff'
    st = stats[key]
    st[0] += 1; st[1] += a1; st[2] += a2R; st[3] += a2L
    for name, ok in (('a1', a1), ('a2R', a2R), ('a2L', a2L)):
        if not ok and (key, name) not in examples:
            examples[(key, name)] = sorted(W)
    if key == 'ff':
        check(a1 and a2R, ('factor-free W fails', W))
print('R7 (a.1)/(a.2) over all W of 1-3 binary words of length 1..3, truncated to length', L)
print('   factor-free: n, (a.1) holds, (a.2) reading R holds, (a.2) literal X holds =', stats['ff'])
print('   not factor-free:', stats['nff'])
print('   first failing W per (class, identity):', examples)

# (b)-(d): commutative image; solve the linear system for lambda(z)
z = sp.symbols('z')
def gf(W):
    W = sorted(W)
    Pz = sp.symbols('Pz')
    Xs = sp.symbols('X0:%d' % len(W))
    eqs = [sp.Eq(1 + Pz * 2 * z, Pz + sum(Xs))]
    for i, u in enumerate(W):
        rhs = Xs[i]
        for j, v in enumerate(W):
            Rvu = [t for t in words_upto('ab', len(u), 1) if not t.endswith(u) and (v + t).endswith(u)]
            rhs += Xs[j] * sum(z ** len(t) for t in Rvu)
        eqs.append(sp.Eq(Pz * z ** len(u), rhs))
    sol = sp.solve(eqs, [Pz, *Xs], dict=True)[0]
    return sp.simplify(sol[Pz])
samples = [{'aba'}, {'aa'}, {'ab'}, {'aaa', 'bb'}, {'aba', 'bab'}, {'abb', 'baa'}, {'aab', 'bba', 'abab'}, {'abaab'}]
for W in samples:
    if not factor_free(W):
        continue
    G = gf(W)
    ser = sp.series(G, z, 0, 21).removeO()
    coeffs = [ser.coeff(z, n) for n in range(21)]
    direct = [sum(1 for w in words('ab', n) if not has_factor(w, W)) for n in range(21)]
    check(coeffs == direct, ('gf', W))
    print('R7 W =', sorted(W), 'lambda(z) =', sp.factor(G), '; coefficients = direct counts n <= 20:', coeffs == direct)
# (d)
lam = [sum(1 for w in words('ab', n) if 'aba' not in w) for n in range(25)]
print('R7 W = {aba}: lambda_0..24 =', lam)
holds = [n for n in range(3, 25) if lam[n] == 2 * lam[n - 1] - lam[n - 2] + lam[n - 3]]
print('R7 recurrence lambda_n = 2 lambda_{n-1} - lambda_{n-2} + lambda_{n-3} holds for n in', holds[:3], '...', holds[-1], '; fails at', [n for n in range(3, 25) if n not in holds])
check(holds == list(range(3, 25)), 'aba recurrence')
print('TOTAL FAILS', fails)
