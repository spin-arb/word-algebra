"""Final per-pattern table: R3 verdicts combined with R4 (literature) and the absorption law.
usage: python3 merge.py > final.tsv"""
from classify_lib import divides
r3 = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open('runs/r3.tsv') if not l.startswith(('#', 'pattern'))}
r4 = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open('runs/r4.tsv') if not l.startswith('pattern')}
fm = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open('runs/r4-formulas.tsv') if not l.startswith('pattern')}
deep = {l.split()[0]: l.split()[1] for l in open('runs/r5-deep.txt') if l.strip()}
morph = {}
for f in ('runs/morph200.txt', 'runs/morph1000.txt'):
    for l in open(f):
        t = l.split()
        if t[2] != 'none' and t[3] != 'none':
            morph[t[0]] = max(morph.get(t[0], 0), int(t[2][2:]))
print('pattern\tlen\tindex\tstanding\tbasis')
for p, r in r3.items():
    v = r[9]
    if v == 'inf':
        row = ('inf', 'source-stated; computed', 'reducible (Theorem 3.2.1; Zimin reduction and divisibility into abacaba agree)')
    elif v == '3':
        row = ('3', 'independently-proved', 'binary search terminates (max avoider %s); contains a square, so 3-avoidable (Thue, Lemma 3.3.1)' % r[6])
    elif v == '2':
        row = ('2', 'source-dependent', 'divisible by the binary pattern %s, index 2 by Theorem 3.3.3' % r[8])
    elif r4[p][2] != '-':
        row = ('2', 'literature-stated', 'divisible by Ochem (2006) Table 1 pattern %s' % r4[p][2])
    else:
        f = fm[p]
        if f[3].startswith('absorption'):
            extra = '; binary search to depth 4000 terminates' if deep.get(p) == 'terminated' else ''
            row = ('3', 'independently-proved', 'isolated %s absorbed: same index as %s (Lemma 3.3.1 / Theorem 3.3.3)%s' % (f[1], f[2], extra))
        elif f[3].startswith('ABA.BAB'):
            row = ('3', 'literature-stated upper bound; independently-proved lower bound', 'binary search terminates (max avoider %s); formula aba.bab has index 3 (Cassaigne 1994, as stated by Ochem-Rosenfeld 2017); ternary avoider of length 1000 found' % r[6])
        elif f[3].startswith('Ochem-Rosenfeld'):
            row = (f[4], 'literature-stated', 'binary formula %s placed by Ochem-Rosenfeld (2017) Theorem 1' % f[2])
        elif divides('abcabc', p):
            row = ('2', 'literature-stated', 'divisible by abcabc; every instance is a square of period >= 3, and Ochem (2006, sec. 4, after Fraenkel-Simpson) gives an infinite binary word whose only squares are 00, 11, 0101')
        elif p == 'abcbabc':
            row = ('2', 'literature-stated', 'Ilie, Ochem and Shallit (2005), as cited by Ochem (2006)')
        else:
            ev = '; binary morphic witness passes a %d-letter prefix' % morph[p] if p in morph else ''
            row = ('2 or 3', 'unknown', 'doubled pattern containing a square (index <= 3); settled in Cassaigne (1994), not freely available%s' % ev)
    print('\t'.join([p, r[1], *row]))
