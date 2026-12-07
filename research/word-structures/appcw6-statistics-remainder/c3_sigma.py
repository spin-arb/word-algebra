"""C3: Sigma_{l-2} of p. 295 against the independent exact delta-method limit (asym.py). See LOG.md."""
from itertools import product
from chains import CHAINS
from asym import Asym, sigma_l2_printed

def main():
    cases = fails = 0
    first = None
    selfcheck = 0
    for ch in CHAINS:
        A = Asym(ch.alpha, ch.P, ch.mu1)
        # self-check of gamma against the drawn-on record's (6.4.1) slope is not used; instead gamma(x, x) for single letters:
        for a in ch.alpha:
            assert A.gamma(a, a) == ch.mu1[a] * (1 - ch.mu1[a]) + 2 * ch.mu1[a] * A.Zt[a][a]
            selfcheck += 1
        for l in ([3, 4] if len(ch.alpha) == 2 else [3]):
            ws = [''.join(t) for t in product(ch.alpha, repeat=l)]
            for w in ws:
                for v in ws:
                    cases += 1
                    a, b = A.Sigma(w, v, l - 2), sigma_l2_printed(ch.prob, w, v)
                    if a != b:
                        fails += 1
                        first = first or (ch.name, w, v, a, b)
    print(f'C3: {cases} ordered pairs (l = 3, 4 binary; l = 3 ternary; m = l - 2), {fails} mismatches; first {first}; {selfcheck} single-letter self-checks')

if __name__ == '__main__':
    main()
