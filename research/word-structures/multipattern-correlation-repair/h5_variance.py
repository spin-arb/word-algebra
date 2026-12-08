"""H5 (LOG.md): Thm 7.5.1(ii) with d(B,C)P(B)P(C) = sum K(b,c) (code here), against the exact
moments of research/word-structures/appcw7-operators-suffix-depth/gsub.py; and the strata
decomposition of that investigation's readings (R2 'ordered' = D+F+B)."""
import sys, os, random
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'appcw7-operators-suffix-depth'))
sys.path.insert(0, HERE)
from gsub import moments, printed_mean_terms, c_coef, gap_sum_matrix, d_coef, poly_fit, word_prob, lang_prob
from check_gsub import memoryless, MARKOV
from placement import K

def sigma2_K(W, src, strata='DFBIO'):
    d = len(W)
    prob = lambda w: word_prob(w, src)
    PW, T, _ = printed_mean_terms(W, src)
    Kg = gap_sum_matrix(src)
    mW = F(0)
    for i in range(1, d + 1):
        for j in range(1, d + 1):
            B, C = W[i - 1], W[j - 1]
            dd = sum((K(b, c, prob, strata) for b in B for c in C), F(0)) / (lang_prob(B, src) * lang_prob(C, src))
            mW += comb(i + j - 2, i - 1) * comb(2 * d - i - j, d - i) * (c_coef(B, C, src, Kg) + c_coef(C, B, src, Kg) + dd)
    return PW * PW * (F(d) - 2 * T) / (factorial(d) * factorial(d - 1)) + PW * PW * mW / factorial(2 * d - 1)

def lead_var(W, src, markov):
    d = len(W)
    Lmax = sum(max(len(w) for w in B) for B in W)
    nmax = 100 if markov else Lmax + 4 * d + 8
    E, E2 = moments(nmax, W, src)
    V = [E2[n] - E[n] ** 2 for n in range(nmax + 1)]
    n0 = nmax - 2 * d - 1 if markov else nmax - 2 * d - 3
    return poly_fit([F(x) for x in range(n0, n0 + 2 * d)], [V[x] for x in range(n0, n0 + 2 * d)])[2 * d - 1]

def close(a, b, markov):
    return a == b if not markov else abs(float(a - b)) <= 1e-9 * max(1e-30, abs(float(b))) + 1e-15

rng = random.Random(20261208065051)
words = [''.join(t) for L in (1, 2, 3, 4) for t in product('ab', repeat=L)]
panel = []
for _ in range(80):
    d = rng.choice([1, 2, 2, 3])
    panel.append([set(rng.sample(words, rng.choice([1, 2, 3]))) for _ in range(d)])
short = [''.join(t) for L in (1, 2, 3) for t in product('ab', repeat=L)]
pairs = [[{x}, {y}] for x in short for y in short] + [[{x, y}] for i, x in enumerate(short) for y in short[i + 1:]]

src0 = memoryless(F(1, 3))
res = {}
for label, pats, srcs in (('random panel', panel, (('iid1/3', src0, False), ('markov', MARKOV, True))),
                          ('pair panel', pairs, (('iid1/3', src0, False),))):
    for sname, src, mk in srcs:
        tot = okK = okR2 = contain = 0
        firstK = None
        strata_ok = 0
        for W in pats:
            lv = lead_var(W, src, mk)
            sK = sigma2_K(W, src)
            tot += 1
            good = close(sK, lv, mk)
            okK += good
            if not good and firstK is None:
                firstK = ([sorted(B) for B in W], str(sK), str(lv))
            okR2 += close(sigma2_K(W, src, 'DFB'), lv, mk)
            has_c = any(st in 'IO' for B in W for C in W for b in B for c in C for _, st, _ in __import__('placement').placements(b, c))
            contain += has_c
            prob = lambda w: word_prob(w, src)
            strata_ok += all(d_coef(B, C, src, 'ordered') * lang_prob(B, src) * lang_prob(C, src) == sum((K(b, c, prob, 'DFB') for b in B for c in C), F(0))
                             for B in W for C in W)
        print(f'{label}, {sname}: {tot} patterns ({contain} with an I/O placement); K (all strata) = leading Var coefficient: {okK}/{tot}; '
              f'D+F+B only: {okR2}/{tot}; gsub R2 "ordered" == D+F+B for every block pair: {strata_ok}/{tot}'
              + ('' if firstK is None else f'; first K failure {firstK}'))
