"""R2 check of the exact covariance of two word counts (appcw p. 296), and of the
claim 'In particular, L_n is invertible' (p. 296), against brute force.

Usage: python3 r1_cov.py  (writes nothing; prints a report)
"""
from itertools import product
from fractions import Fraction as F
import models as m


def brute(M, n, words):
    E = {w: F(0) for w in words}
    EE = {(u, v): F(0) for u in words for v in words}
    for x, p in M.words(n):
        c = {w: len(m.occ(x, w)) for w in words}
        for w in words:
            E[w] += p * c[w]
        for u in words:
            for v in words:
                EE[u, v] += p * c[u] * c[v]
    return E, {(u, v): EE[u, v] - E[u] * E[v] for u in words for v in words}


def formula(M, n, u, v):
    lu, lv = len(u), len(v)
    EN = lambda w: max(n - len(w) + 1, 0) * M.mu(w)
    s = sum(EN(u[:p] + v) for p in m.P(u, v)) + sum(EN(v[:p] + u) for p in m.P(v, u))
    s -= EN(u) * EN(v)
    t = F(0)
    for d in range(1, n - lu - lv + 2):
        Pd = M.pi_d(d)
        t += (n - lu - lv + 2 - d) * (Pd[u[-1], v[0]] / M.mu1[v[0]] + Pd[v[-1], u[0]] / M.mu1[u[0]])
    return s + M.mu(u) * M.mu(v) * t


def reduced(u, v):
    return u != v and u not in v and v not in u


if __name__ == '__main__':
    for name, mk in m.MODELS.items():
        M = mk()
        A = M.A
        pool = [''.join(t) for L in (2, 3) for t in product(A, repeat=L)]
        if len(A) == 3:
            pool = [''.join(t) for t in product(A, repeat=2)] + ['abc', 'cab', 'aba', 'bcb']
        pairs = [(u, v) for u in pool for v in pool if u < v and reduced(u, v)]
        nmax = 10 if len(A) == 2 else 7
        bad = checked = 0
        for n in range(2, nmax + 1):
            for u, v in pairs:
                if n < max(len(u), len(v)):
                    continue
                _, C = brute(M, n, [u, v])
                f = formula(M, n, u, v)
                checked += 1
                if f != C[u, v]:
                    bad += 1
                    if bad <= 5:
                        print(f'  MISMATCH {name} n={n} u={u} v={v}: formula {f} brute {C[u, v]}')
        print(f'{name}: covariance formula p.296 checked on {checked} (pair, n) cases, n <= {nmax}; mismatches {bad}')

    # invertibility of L_n for reduced families
    print('\nInvertibility of L_n (p. 296), reduced families of 2 and 3 binary words, M0 binary (1/3,2/3):')
    M = m.MODELS['M0 binary (1/3,2/3)']()
    pool = [''.join(t) for L in (1, 2, 3) for t in product('ab', repeat=L)]
    singular = []
    total = 0
    from itertools import combinations
    for q in (2, 3):
        for fam in combinations(pool, q):
            if not all(reduced(u, v) for u in fam for v in fam if u != v):
                continue
            for n in range(1, 9):
                if n < max(map(len, fam)):
                    continue
                _, C = brute(M, n, list(fam))
                total += 1
                if m.det([[C[u, v] for v in fam] for u in fam]) == 0:
                    singular.append((fam, n))
    print(f'  {total} (family, n) cases, n <= 8; singular: {len(singular)}')
    for fam, n in singular[:12]:
        print('   ', fam, 'n =', n)
