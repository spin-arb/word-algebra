"""C1: the exact finite-n Cov(N(u), N(v)) of p. 296; C2: invertibility of L_n (p. 296). See LOG.md."""
import sys
from fractions import Fraction as F
from chains import CHAINS
from pat import P, occ, families, det

def EN(ch, w, n):
    return max(0, n - len(w) + 1) * ch.prob(w)

def cov_printed(ch, u, v, n):
    lu, lv = len(u), len(v)
    s = sum(EN(ch, u[:p] + v, n) for p in P(u, v)) + sum(EN(ch, v[:p] + u, n) for p in P(v, u))
    s -= EN(ch, u, n) * EN(ch, v, n)
    t = F(0)
    for d in range(1, n - lu - lv + 2):
        t += (n - lu - lv + 2 - d) * (ch.step(u[-1], v[0], d) / ch.mu1[v[0]] + ch.step(v[-1], u[0], d) / ch.mu1[u[0]])
    return s + ch.prob(u) * ch.prob(v) * t

_T = {}
def table(ch, n):
    """Texts of length n with exact probabilities, cached per (chain, n)."""
    k = (ch.name, n)
    if k not in _T:
        _T[k] = (list(ch.texts(n)), {})
    return _T[k]

def counts(ch, n, w):
    T, C = table(ch, n)
    if w not in C:
        C[w] = [len(occ(s, w)) for s, _ in T]
    return C[w]

def moments(ch, fam, n):
    q = len(fam)
    T, _ = table(ch, n)
    pr = [p for _, p in T]
    c = [counts(ch, n, w) for w in fam]
    E = [sum(p * x for p, x in zip(pr, c[i])) for i in range(q)]
    L = [[sum(p * x * y for p, x, y in zip(pr, c[i], c[j])) - E[i] * E[j] for j in range(q)] for i in range(q)]
    return E, L

def main():
    cases = fails = 0
    singular = []
    for ch in CHAINS:
        lmax, nmax = (4, 10) if len(ch.alpha) == 2 else (3, 7)
        for q in (2, 3):
            for fam in families(ch.alpha, 2, lmax, q):
                if q == 3 and len(ch.alpha) == 2 and max(map(len, fam)) > 3:
                    continue  # q = 3 binary capped at length 3 (budget; stated in runs/c1c2.txt)
                lo = len(fam[0]) + len(fam[1]) - 1
                for n in range(max(2, min(map(len, fam))), nmax + 1):
                    _, L = moments(ch, fam, n)
                    if q == 2 and n >= lo:
                        cases += 1
                        pr = cov_printed(ch, fam[0], fam[1], n)
                        if pr != L[0][1]:
                            fails += 1
                            if fails <= 10:
                                print('C1 MISMATCH', ch.name, fam, n, pr, L[0][1])
                    if det(L) == 0:
                        singular.append((ch.name, fam, n))
    print(f'C1: {cases} cases (n >= l_u + l_v - 1), {fails} mismatches')
    print(f'C2: {len(singular)} singular L_n')
    by = {}
    for c, fam, n in singular:
        by.setdefault((c, fam), []).append(n)
    for (c, fam), ns in list(by.items())[:40]:
        print('  singular', c, fam, 'n =', ns)
    print('  (chain, family) pairs with some singular L_n:', len(by))
    short = [(c, fam, n) for c, fam, n in singular if n < max(map(len, fam))]
    print(f'  singular with n < max word length (a word cannot occur, so its count is identically 0): {len(short)}')
    print(f'  singular with n >= max word length: {len(singular) - len(short)}', [x for x in singular if x not in short][:20])
    print('  ... of which singular at the largest n run:', sum(1 for (c, fam), ns in by.items() if ns[-1] == (10 if c.endswith('bin') else 7)))

if __name__ == '__main__':
    main()
