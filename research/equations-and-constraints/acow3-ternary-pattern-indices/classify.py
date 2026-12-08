"""R3: avoidability index of every 3-variable pattern of length 3..7 (frozen rules in LOG.md).
usage: python3 classify.py PATH_TO_AVOID_BINARY > runs/r3.tsv"""
import itertools, subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'zimin-avoidability'))
import zimin  # read-only use of the earlier investigation's reduction

AVOID = sys.argv[1]
UNAVOIDABLE_BIN = {'', 'a', 'b', 'ab', 'ba', 'aba', 'bab'}            # Theorem 3.3.3, p. 110
INDEX3_BIN = set('aa bb aab abb baa bba aaba aabb abaa abab abba baab baba babb '
                 'bbaa bbab aabaa aabab ababb babaa bbaba bbabb'.split())  # Theorem 3.3.3, pp. 110-111
assert len(INDEX3_BIN) == 22
B2 = [''.join(t) for n in range(1, 7) for t in itertools.product('ab', repeat=n)
      if ''.join(t) not in UNAVOIDABLE_BIN | INDEX3_BIN]

def match(p, s, i=0, j=0, h=None):
    """does s == h(p) for a non-erasing h (h extends the partial binding)"""
    h = {} if h is None else h
    if i == len(p):
        return j == len(s)
    v = p[i]
    if v in h:
        x = h[v]
        return s.startswith(x, j) and match(p, s, i + 1, j + len(x), h)
    rest = len(p) - i - 1
    for L in range(1, len(s) - j - rest + 1):
        h[v] = s[j:j + L]
        if match(p, s, i + 1, j + L, h):
            del h[v]; return True
        del h[v]
    return False

def divides(p, q):
    return any(match(p, q[a:b]) for a in range(len(q)) for b in range(a + len(p), len(q) + 1))

def has_square(q):
    return any(q[a:a + L] == q[a + L:a + 2 * L] for L in range(1, len(q) // 2 + 1) for a in range(len(q) - 2 * L + 1))

def normal_forms(n):
    out = []
    def rec(w, k):
        if len(w) == n:
            if k == 3: out.append(w)
            return
        for c in 'abc'[:min(k + 1, 3)]:
            rec(w + c, max(k, 'abc'.index(c) + 1))
    rec('', 0)
    return out

def search(p, k=2, cap=2_000_000, depth=400):
    # wall limit (deviation 3): 20 s when a mu = 2 binary divisor already decides the index, else 300 s
    limit = 20 if any(divides(r, p) for r in B2) else 300
    try:
        r = subprocess.run([AVOID, p, str(k), str(cap), str(depth)], capture_output=True, text=True,
                           timeout=limit).stdout.split()
    except subprocess.TimeoutExpired:
        return 'timeout', -1, -1, ''
    return r[1], int(r[2]), int(r[3]), (r[4] if len(r) > 4 else '')

Z3 = ''.join('abc'[i] for i in zimin.zimin(3))
assert Z3 == 'abacaba'
print('pattern\tlen\treducible\tdivides_Z3\tsearch2\tnodes2\tmaxlen2\tsquare\tB2_divisor\tverdict')
from concurrent.futures import ThreadPoolExecutor
counts = {}
for n in range(3, 8):
    fam = normal_forms(n)
    irr = [p for p in fam if not zimin.reducible(tuple('abc'.index(c) for c in p))]
    with ThreadPoolExecutor(4) as ex:
        res = dict(zip(irr, ex.map(search, irr)))
    for p in fam:
        red = zimin.reducible(tuple('abc'.index(c) for c in p))
        dz = divides(p, Z3)
        if red != dz:
            print(f'# STOP: reduction and Z3-divisibility disagree on {p}'); sys.exit(1)
        if red:
            row = (p, n, 'yes', 'yes', '-', '-', '-', '-', '-', 'inf')
        else:
            stt, nodes, ml, _ = res[p]
            sq = has_square(p)
            b2 = next((r for r in B2 if divides(r, p)), '')
            if b2 and stt == 'terminated':
                print(f'# STOP: {p} divisible by mu=2 pattern {b2} but 2-unavoidable'); sys.exit(1)
            if b2: v = '2'
            elif stt == 'terminated' and sq: v = '3'
            elif stt == 'terminated': v = '>=3 residual'
            else: v = 'residual'
            row = (p, n, 'no', 'no', stt, nodes, ml, 'yes' if sq else 'no', b2 or '-', v)
        counts[(n, row[-1])] = counts.get((n, row[-1]), 0) + 1
        print('\t'.join(map(str, row)), flush=True)
    print(f'# length {n}: {len(fam)} normal forms', flush=True)
for k in sorted(counts): print(f'# count length={k[0]} verdict={k[1]}: {counts[k]}')
