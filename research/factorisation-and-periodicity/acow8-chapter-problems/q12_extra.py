"""Q12 follow-up (not a changed rule): (a) for c = 4, k <= 4, the eventual periods that occur (lengths of the
simple-cycle components) with one primitive root each, up to letter renaming; (b) for c = 5, k = 2, the
non-cycle components: sizes and, at the witness vertex, whether every sequence over the two cycles is a path
(both cycles start and end at the same vertex, so the accepted tails contain the full shift on {X, Y})."""
import sys
sys.path.insert(0, '.')
from infinite import q12_graph, tarjan, decode
def canon(w):
    # least rotation under letter renaming by first occurrence
    best = None
    for r in range(len(w)):
        x = w[r:] + w[:r]
        m, out = {}, []
        for ch in x:
            m.setdefault(ch, 'abcd'[len(m)])
            out.append(m[ch])
        s = ''.join(out)
        best = s if best is None or s < best else best
    return best
roots = {}
for k in range(1, 5):
    succ = q12_graph(4, k)
    for comp in tarjan(succ):
        cs = set(comp)
        inner = {v: [e for e in succ[v] if e[0] in cs] for v in comp}
        if len(comp) == 1 and not inner[comp[0]]:
            continue
        v = comp[0]
        lab = []
        x = v
        for _ in range(len(comp)):
            (y, a), = inner[x]
            lab.append('abcd'[a])
            x = y
        roots.setdefault(len(comp), set()).add(canon(''.join(lab)))
print('c=4: eventual periods (cycle length) -> primitive roots up to rotation and renaming')
for L in sorted(roots):
    print(' ', L, sorted(roots[L]))
succ = q12_graph(5, 2)
for comp in tarjan(succ):
    cs = set(comp)
    inner = {v: [e for e in succ[v] if e[0] in cs] for v in comp}
    branch = [decode(v, 2, 9) for v in comp if len(inner[v]) > 1]
    if branch:
        print(f'c=5 k=2 non-cycle component: {len(comp)} vertices, branching vertices {branch}')
