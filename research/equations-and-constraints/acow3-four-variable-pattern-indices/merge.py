"""Merge runs/r4.tsv (lengths 4-7) and runs/r8.tsv (length 8) into final.tsv with a standing and basis per row."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for fn in ('r4.tsv', 'r8.tsv'):
    for l in open(os.path.join(HERE, 'runs', fn)):
        f = l.rstrip('\n').split('\t')
        if f[0].startswith('#') or f[0] == 'pattern': continue
        rows.append(f)
# ternary formula trees (ftree.c; formula u.v of p = u c v) that terminated: every infinite ternary word meets the formula
term3 = {}
for fn in ('formula-ternary.txt', 'formula-ternary-long.txt'):
    pth = os.path.join(HERE, 'runs', fn)
    if os.path.exists(pth):
        for l in open(pth):
            t = l.split()
            if len(t) >= 6 and t[3] == 'terminated': term3[t[0]] = (t[1], t[5])
rows.sort(key=lambda f: (int(f[1]), f[0]))
assert len(rows) == 2127 and len({f[0] for f in rows}) == 2127
def iso(p): return [c for c in sorted(set(p)) if p.count(c) == 1]
out = ['pattern\tlen\tindex\tstanding\tbasis']
for p, n, red, div, dix, sq, ab, s2, ml2, s3, ml3, v in rows:
    if v == 'inf':
        r = ('inf', 'source-stated; computed', 'reducible (Theorem 3.2.1; Zimin reduction and divisibility into Z_4 agree)')
    elif ab != '-' and v in ('2', '3'):
        r = (v, 'independently-proved (absorption); inherits the standing of the absorbing row', f'absorption: isolated variable, index equals that of {ab}')
    elif v == '2':
        r = ('2', 'inherits the standing of the divisor row (source-dependent or literature-stated)', f'divisible by {div} of index 2')
    elif v == '3':
        up = 'contains a square, so 3-avoidable (Thue)' if sq == 'yes' else f'divisible by {div} of index 3'
        st = 'independently-proved' if sq == 'yes' else 'computed lower bound; upper bound inherits the divisor row'
        r = ('3', st, f'binary search terminates (max avoider {ml2}); {up}')
    else:
        i = iso(p)
        clark = (f'<= 4: isolated {i[0]}, so the index is that of a formula on three variables (general absorption), '
                 'and every avoidable formula on at most three variables has index <= 4 (Clark, via Gamard et al. 2016)') if i else 'no isolated variable; no upper bound recorded'
        div4 = ('<= 4: isolated ' + i[0] + ', so the index is that of the formula ' + p.replace(i[0], '.') +
                ' (general absorption), which is divisible by AB.AC.BA.CA.CB of index 4 (Baker, McNulty and Taylor, as stated by Gamard et al. 2016) and by no other formula of the 3-avoidance basis') if i else ''
        if v.startswith('>=3') and p in term3:
            r = ('4', 'computed lower bound; literature-stated upper bound', f'binary search terminates (max avoider {ml2}); the ternary tree of the formula {term3[p][0]} is finite (max avoider {term3[p][1]}, ftree.c and formula_tree.py), so index >= 4; {div4}')
        elif v.startswith('>=3'):
            r = ('3 or 4', 'computed lower bound; literature-stated upper bound', f'binary search terminates (max avoider {ml2}); square-free and no decided divisor of index <= 3; ternary formula search did not finish; {div4}')
        elif False:
            r = ('3 or 4', 'computed lower bound; literature-stated upper bound', f'binary search terminates (max avoider {ml2}); square-free and no decided divisor of index <= 3; {clark}')
        elif '<=3' in v:
            r = ('2 or 3', 'independently-proved upper bound', 'binary search hit its 300 s wall limit (unknown); contains a square, so 3-avoidable')
        else:
            if not i and sq == 'no':
                r = ('2', 'literature-stated', 'doubled (no isolated variable) and square-free on four variables: 2-avoidable by Domenech and Ochem (2023), EJC 30(1) P1.50; binary search hit its 300 s wall limit, consistent')
                out.append('\t'.join([p, n, *r])); continue
            r = ('2, 3 or 4' if i else 'avoidable, index unknown', 'literature-stated upper bound' if i else 'unknown', f'binary search hit its 300 s wall limit (unknown); square-free, no decided divisor; {clark}')
    out.append('\t'.join([p, n, *r]))
open(os.path.join(HERE, 'final.tsv'), 'w').write('\n'.join(out) + '\n')
from collections import Counter
c = Counter((l.split('\t')[1], l.split('\t')[2]) for l in out[1:])
for k in sorted(c): print(k, c[k])
print(Counter(l.split('\t')[2] for l in out[1:]))
