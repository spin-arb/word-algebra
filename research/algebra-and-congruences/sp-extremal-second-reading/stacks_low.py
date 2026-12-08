"""Part B': the stack check of stress.py for N = 1..6 (added after stress.py ran, to cover
the first reading's range N <= 9 in full). Reuses stress.py's builders without its random panel."""
ns = {}
from sp2 import sp, is_assoc, g_table
G = g_table(20)
body = open("stress.py").read()
exec(body[body.index("def stack(layers):"):body.index("stack_bad = 0")], ns)
total = 0; bad = 0
for N in range(1, 11):
    best = 0
    for c in ns["compositions"](N):
        layers = []
        for r, s in c:
            if r: layers.append(('C', r))
            layers.append(('G', s))
        t = ns["stack"](layers)
        assert len(t) == N and is_assoc(t)
        pred = 1
        for r, s in c: pred *= (r + 1) * s
        if sp(t) != pred: bad += 1
        best = max(best, pred)
        total += 1 if N <= 9 else 0
    print(f"N={N}: compositions {len(ns['compositions'](N))}, best {best}, g {G[N]}")
print("stacks of order <= 9:", total, "; sp != product (N <= 10):", bad)
