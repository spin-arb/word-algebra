"""R4 continued (deviation 5): residual 3-variable patterns with an isolated variable, reduced to
binary formulas and placed by the classification of Ochem and Rosenfeld (EJC 24(4) P4.30, 2017,
as stated in Ochem's habilitation, Theorem 8). Only formula words are taken from the sources."""
import sys, itertools
from classify_lib import normal

def to_formula(p):
    iso = {v for v in set(p) if p.count(v) == 1}
    frags, cur = [], ''
    for c in p:
        if c in iso:
            if cur: frags.append(cur)
            cur = ''
        else:
            cur += c
    if cur: frags.append(cur)
    frags = sorted(set(frags))
    # drop fragments that are factors of another fragment (they add no constraint)
    frags = [f for f in frags if not any(f != g and f in g for g in frags)]
    return iso, frags

def formula_divides(F, G):
    """F divides G: a non-erasing h with every h(x), x in F, a factor of some fragment of G."""
    vars_ = sorted(set(''.join(F)))
    facs = sorted({g[i:j] for g in G for i in range(len(g)) for j in range(i + 1, len(g) + 1)})
    def ok(h):
        return all(any(''.join(h[c] for c in x) in g for g in G) for x in F)
    for imgs in itertools.product(facs, repeat=len(vars_)):
        if ok(dict(zip(vars_, imgs))):
            return True
    return False

def has_square(s):
    return any(s[a:a + L] == s[a + L:a + 2 * L] for L in range(1, len(s) // 2 + 1) for a in range(len(s) - 2 * L + 1))

THM8 = [f.lower().split('.') for f in
        'AAB.ABA.ABB.BBA.BAB.BAA AAB.ABBA AAB.BBAB AAB.BBAA AAB.BABB AAB.BABAA ABA.ABBA AABA.BAAB'.split()]
INDEX3_BIN = set('aa bb aab abb baa bba aaba aabb abaa abab abba baab baba babb '
                 'bbaa bbab aabaa aabab ababb babaa bbaba bbabb'.split())

def rename(F):
    m = {}
    for c in ''.join(F):
        if c not in m:
            m[c] = 'ab'[len(m)]
    return [''.join(m[c] for c in f) for f in F]

print('pattern\tisolated\tformula\tsource_of_index\tindex')
for line in open(sys.argv[1]):
    q = line.split('\t')[0]
    if line.startswith('pattern') or line.split('\t')[2] != '-':
        continue
    iso, F = to_formula(q)
    if not iso:
        print(f'{q}\t-\t-\tdoubled pattern, not settled here\t?'); continue
    form = '.'.join(F)
    if len(F) == 1 and len(set(F[0])) <= 2:
        b = F[0]; nb = normal(b).replace('c', '')  # binary core
        idx = '3' if normal(b) in {normal(x) for x in INDEX3_BIN} else '2'
        print(f'{q}\t{"".join(sorted(iso))}\t{form}\tabsorption law + Theorem 3.3.3 (acow-ms pp. 110-111)\t{idx}'); continue
    if len(set(''.join(F))) > 2:
        print(f'{q}\t{"".join(sorted(iso))}\t{form}\tternary formula, not settled here\t?'); continue
    if sorted(rename(F)) in (['aba', 'bab'],):
        print(f'{q}\t{"".join(sorted(iso))}\t{form}\tABA.BAB (Cassaigne 1994 via Ochem-Rosenfeld)\t3'); continue
    R = [f[::-1] for f in F]
    three = any(formula_divides(X, G) for G in THM8 for X in (F, R))
    print(f'{q}\t{"".join(sorted(iso))}\t{form}\tOchem-Rosenfeld 2017 Theorem (habilitation Thm 8)\t{"3" if three else "2"}')
