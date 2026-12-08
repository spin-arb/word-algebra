"""R5: independent re-check by backreference regular expressions (no code shared with classify4.py).
usage: python3 crosscheck.py runs/r4.tsv > runs/crosscheck.txt"""
import re, sys, random

def rx(p, anchor_end=False):
    seen, out = {}, []
    for c in p:
        if c in seen: out.append('\\%d' % seen[c])
        else:
            seen[c] = len(seen) + 1; out.append('(.+?)')
    return re.compile(''.join(out) + ('$' if anchor_end else ''))

def tree(p, k, cap=3_000_000):
    """exhaustive DFS over k-letter words avoiding p; returns (terminated, maxlen, count)"""
    r = rx(p, True); stack = ['0']; maxlen, count = 0, 1  # first letter fixed by symmetry
    nodes = 0
    while stack:
        w = stack.pop(); nodes += 1
        if nodes > cap: return False, maxlen, count
        if r.search(w): continue
        count += 1; maxlen = max(maxlen, len(w))
        if len(w) > 400: return False, maxlen, count
        stack.extend(w + str(c) for c in range(k))
    return True, maxlen, count

rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if not l.startswith(('#', 'pattern'))]
random.seed(882)
term = [r for r in rows if r[7] == 'terminated']
resid = [r for r in rows if r[-1].startswith('>=')]  # finite-tree rows; wall-limited rows are not re-run (deviation 3)
sample = random.sample(term, min(60, len(term))) + resid
bad = 0
for r in sample:
    t, ml, _ = tree(r[0], 2)
    ok = t == (r[7] == 'terminated') and (not t or ml == int(r[8]))
    bad += not ok
    print(r[0], 'binary', 'terminated' if t else 'open', ml, 'agree' if ok else 'DISAGREE')
divs = [r for r in rows if r[3] != '-']
random.seed(883)
for r in random.sample(divs, min(200, len(divs))):
    ok = rx(r[3]).search(r[0]) is not None
    bad += not ok
    if not ok: print(r[0], 'divisor', r[3], 'DISAGREE')
print('# sample', len(sample), 'searches;', min(200, len(divs)), 'divisibilities; disagreements', bad)
