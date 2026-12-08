"""R1-R4 (frozen in LOG.md): avoidability index of every 4-variable pattern of length 4..8.
usage: python3 classify4.py PATH_TO_AVOID_BINARY > runs/r4.tsv
AVOID is avoid.c of ../acow3-ternary-pattern-indices, compiled unchanged."""
import itertools, subprocess, sys, os
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'zimin-avoidability'))
import zimin  # read-only

AVOID = sys.argv[1]
INF = 10**9
V = 'abcd'

def nf(p):
    m = {}
    return ''.join(m.setdefault(c, V[len(m)]) for c in p)

# binary patterns, Theorem 3.3.3 (pp. 110-111), as in the ternary classify.py
UNAV_BIN = {'', 'a', 'b', 'ab', 'ba', 'aba', 'bab'}
IDX3_BIN = set('aa bb aab abb baa bba aaba aabb abaa abab abba baab baba babb '
               'bbaa bbab aabaa aabab ababb babaa bbaba bbabb'.split())
assert len(IDX3_BIN) == 22
D = {}  # normal form -> (index, basis)
for n in range(1, 8):
    for t in itertools.product('ab', repeat=n):
        w = ''.join(t)
        D[nf(w)] = ((INF if w in UNAV_BIN else 3 if w in IDX3_BIN else 2), 'Theorem 3.3.3')
# ternary table, with the seven residual rows at index 2 (law.ternary-pattern-residual-indices)
for line in open(os.path.join(HERE, '..', 'acow3-ternary-pattern-indices', 'final.tsv')):
    f = line.rstrip('\n').split('\t')
    if f[0] == 'pattern': continue
    idx = {'inf': INF, '2': 2, '3': 3, '2 or 3': 2}[f[2]]
    D[f[0]] = (idx, 'ternary final.tsv' + (' + residual law' if f[2] == '2 or 3' else ''))

def match(p, s, i=0, j=0, h=None):
    h = {} if h is None else h
    if i == len(p): return j == len(s)
    v = p[i]
    if v in h:
        x = h[v]
        return s.startswith(x, j) and match(p, s, i + 1, j + len(x), h)
    for L in range(1, len(s) - j - (len(p) - i - 1) + 1):
        h[v] = s[j:j + L]
        if match(p, s, i + 1, j + L, h):
            del h[v]; return True
        del h[v]
    return False

@lru_cache(maxsize=None)
def divides(q, p):
    return any(match(q, p[a:b]) for a in range(len(p)) for b in range(a + len(q), len(p) + 1))

def has_square(q):
    return any(q[a:a+L] == q[a+L:a+2*L] for L in range(1, len(q)//2+1) for a in range(len(q)-2*L+1))

def absorption(p):
    """isolated variable c, p = u c v, v factor of u or u factor of v: return the absorbing word"""
    for c in set(p):
        if p.count(c) == 1:
            i = p.index(c); u, v = p[:i], p[i+1:]
            if v in u and u: return u
            if u in v and v: return v
    return None

def normal_forms(n, k=4):
    out = []
    def rec(w, m):
        if len(w) == n:
            if m == k: out.append(w)
            return
        for j in range(min(m + 1, k)):
            rec(w + V[j], max(m, j + 1))
    rec('', 0)
    return out

def search(p, k, cap, depth, limit):
    try:
        r = subprocess.run([AVOID, p, str(k), str(cap), str(depth)], capture_output=True, text=True,
                           timeout=limit).stdout.split()
    except subprocess.TimeoutExpired:
        return ('timeout', -1, -1, '')
    return (r[1], int(r[2]), int(r[3]), r[4] if len(r) > 4 else '')

Z4 = ''.join(V[i] for i in zimin.zimin(4))
assert Z4 == 'abacabadabacaba'
print('pattern\tlen\treducible\tbest_divisor\tdivisor_index\tsquare\tabsorbed_into\tsearch2\tmaxlen2\tsearch3\tmaxlen3\tverdict')
counts = {}
for n in range(4, 9):
    fam = normal_forms(n)
    pre = {}
    for p in fam:
        red = zimin.reducible(tuple(V.index(c) for c in p))
        if red != divides(p, Z4):
            print(f'# STOP: reduction and Z4-divisibility disagree on {p}'); sys.exit(1)
        if red:
            pre[p] = None; continue
        best, bidx = '', INF
        for q, (qi, _) in D.items():
            if qi < bidx and len(q) < len(p) and divides(q, p):
                best, bidx = q, qi
                if qi == 2: break
        ab = absorption(p)
        abi = D.get(nf(ab), (INF,))[0] if ab is not None else INF
        pre[p] = (best, bidx, abi)
    # R2: absorption is an equality, so an absorbed row needs no search (deviation 1 in LOG.md)
    need2 = [p for p in fam if pre[p] and pre[p][1] != 2 and pre[p][2] == INF]
    with ThreadPoolExecutor(4) as ex:
        s2 = dict(zip(need2, ex.map(lambda p: search(p, 2, 2_000_000, 400, 300), need2)))
    for p in fam:
        if pre[p] is None:
            row = (p, n, 'yes', '-', '-', '-', '-', '-', '-', '-', '-', 'inf'); verdict = 'inf'
        else:
            best, bidx, abi = pre[p]
            sq = has_square(p); ab = absorption(p)
            st2 = s2.get(p, ('-', -1, -1, ''))
            st3 = ('-', -1, -1, '')
            up = bidx
            if sq: up = min(up, 3)
            if ab is not None and D.get(nf(ab), (INF,))[0] < INF: up = min(up, D[nf(ab)][0])
            if up == 2 and st2[0] == 'terminated':
                print(f'# STOP: {p} has index-2 upper bound but binary search terminated'); sys.exit(1)
            if abi < INF: verdict = str(abi)
            elif up == 2: verdict = '2'
            elif st2[0] == 'terminated' and up == 3: verdict = '3'
            elif st2[0] == 'terminated':
                st3 = search(p, 3, 10_000_000, 400, 600)
                verdict = '>=4' if st3[0] == 'terminated' else '>=3 residual'
            else:
                verdict = 'residual (<=3)' if up == 3 else 'residual'
            row = (p, n, 'no', best or '-', ('inf' if bidx == INF else bidx) if best else '-',
                   'yes' if sq else 'no', ab or '-', st2[0], st2[2], st3[0], st3[2], verdict)
            if verdict == '2' or verdict == '3': pass
        counts[(n, verdict)] = counts.get((n, verdict), 0) + 1
        D[p] = (INF if verdict == 'inf' else int(verdict), 'this table') if verdict in ('inf', '2', '3') else D.get(p, (INF, ''))
        if verdict not in ('inf', '2', '3'): D.pop(p, None)
        print('\t'.join(map(str, row)), flush=True)
    print(f'# length {n}: {len(fam)} normal forms', flush=True)
for k in sorted(counts): print(f'# count length={k[0]} verdict={k[1]}: {counts[k]}')
