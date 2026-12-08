"""Which formulas of Clark's 3-avoidance basis (as listed by Gamard et al. 2016, sec. 1) divide the formula u.v
of each '3 or 4' row (p = u c v, c isolated)? f | g: one non-erasing h maps every fragment of f to a factor of a fragment of g."""
import itertools, sys
def frag_div(f, g):
    facs = sorted({x[i:j] for x in g for i in range(len(x)) for j in range(i+1, len(x)+1)})
    vs = sorted(set(''.join(f)))
    for imgs in itertools.product(facs, repeat=len(vs)):
        h = dict(zip(vs, imgs))
        if all(any(''.join(h[c] for c in fi) in x for x in g) for fi in f): return h
    return None
basis = ['AA','ABA.BAB','ABCA.BCAB.CABC','ABCBA.CBABC','ABCA.CABC.BCB','ABCA.BCAB.CBC','AB.AC.BA.CA.CB']
for line in open(sys.argv[1]):
    p, g = line.split()
    divs = [b for b in basis if frag_div([x.lower() for x in b.split('.')], g.split('.'))]
    print(p, g, ','.join(divs) or '-')
