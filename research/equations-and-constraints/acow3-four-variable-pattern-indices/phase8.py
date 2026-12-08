"""Length-8 phase (deviation 2 in LOG.md): classify4.py's rules R1-R4 for length 8, with each binary
search recorded as it completes and a wall deadline; one search per reversal class.
usage: python3 phase8.py AVOID DEADLINE_EPOCH > runs/r8.tsv"""
import sys, os, time
from concurrent.futures import ThreadPoolExecutor, as_completed
AVOID, DEADLINE = sys.argv[1], float(sys.argv[2])
sys.argv = [sys.argv[0], AVOID]
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'classify4.py')).read().split("Z4 = ")[0])  # same definitions, no rerun
Z4 = 'abacabadabacaba'
def nf(p):  # classify4.nf evaluates V[len(m)] eagerly, so it fails on four-variable words; never called on them there
    m = {}
    for c in p:
        if c not in m: m[c] = V[len(m)]
    return ''.join(m[c] for c in p)
for l in open(os.path.join(HERE, 'runs', 'r4.tsv')):
    f = l.rstrip('\n').split('\t')
    if f[0].startswith('#') or f[0] == 'pattern': continue
    if f[-1] in ('2', '3', 'inf'): D[f[0]] = (INF if f[-1] == 'inf' else int(f[-1]), 'this table')
print('pattern\tlen\treducible\tbest_divisor\tdivisor_index\tsquare\tabsorbed_into\tsearch2\tmaxlen2\tsearch3\tmaxlen3\tverdict', flush=True)
fam = normal_forms(8); pre = {}
for p in fam:
    red = zimin.reducible(tuple(V.index(c) for c in p))
    if red != divides(p, Z4):
        print(f'# STOP: reduction and Z4-divisibility disagree on {p}'); sys.exit(1)
    if red: pre[p] = None; continue
    best, bidx = '', INF
    for q, (qi, _) in D.items():
        if qi < bidx and len(q) < len(p) and divides(q, p):
            best, bidx = q, qi
            if qi == 2: break
    ab = absorption(p); abi = D.get(nf(ab), (INF,))[0] if ab is not None else INF
    pre[p] = (best, bidx, abi, ab)
def emit(p, st2):
    if pre[p] is None:
        print('\t'.join([p, '8', 'yes'] + ['-'] * 8 + ['inf']), flush=True); return
    best, bidx, abi, ab = pre[p]; sq = has_square(p)
    up = min(bidx, 3 if sq else INF)
    if abi < INF: v = str(abi)
    elif up == 2: v = '2'
    elif st2[0] == 'terminated' and up == 3: v = '3'
    elif st2[0] == 'terminated': v = '>=3 residual (no upper bound found)'
    elif st2[0] == 'not run': v = 'residual (<=3; search not run)' if up == 3 else 'residual (search not run)'
    else: v = 'residual (<=3)' if up == 3 else 'residual'
    if up == 2 and st2[0] == 'terminated':
        print(f'# STOP: {p} index-2 bound but binary search terminated'); sys.exit(1)
    print('\t'.join(map(str, [p, 8, 'no', best or '-', ('inf' if bidx == INF else bidx) if best else '-',
          'yes' if sq else 'no', ab or '-', st2[0], st2[2], '-', -1, v])), flush=True)
need = [p for p in fam if pre[p] and pre[p][1] != 2 and pre[p][2] == INF]
for p in fam:
    if p not in need: emit(p, ('-', -1, -1, ''))
rep = {}  # one search per reversal class (mu is reversal-invariant)
for p in need: rep.setdefault(min(p, nf(p[::-1])), []).append(p)
print(f'# length 8: {len(fam)} normal forms; {len(need)} need a binary search; {len(rep)} reversal classes', flush=True)
done = set()
with ThreadPoolExecutor(4) as ex:
    futs = {}
    for r in sorted(rep):
        futs[ex.submit(lambda r=r: search(r, 2, 2_000_000, 400, 300) if time.time() < DEADLINE else ('not run', -1, -1, ''))] = r
    for f in as_completed(futs):
        r = futs[f]; st = f.result()
        for p in rep[r]:
            emit(p, st)  # a reversal's tree is the mirror image: same status and maximal length
            done.add(p)
print('# done', len(done), 'of', len(need), flush=True)
