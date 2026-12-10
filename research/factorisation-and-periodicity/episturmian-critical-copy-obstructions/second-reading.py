"""Independent finite oracles for PR 167. No top-level original checks imported."""
import ast
from collections import defaultdict
from itertools import product
from pathlib import Path

here = Path(__file__).parent
source = ast.parse((here / 'check.py').read_text())
ns = {'defaultdict': defaultdict}
exec(compile(ast.Module(body=[x for x in source.body if isinstance(x, ast.FunctionDef)], type_ignores=[]), '<definitions>', 'exec'), ns)
locate = ns['recover_copy_from_run_anchors']


def period(w):
    return next(p for p in range(1, len(w)+1) if all(w[i] == w[i-p] for i in range(p,len(w))))


def primitive(w):
    return all(w != w[:p] * (len(w)//p) for p in range(1,len(w)) if len(w)%p == 0)


def critical(w):
    n = len(w)
    return {i for i in range(n) if all(any(w[(i-p+j)%n] != w[(i+j)%n] for j in range(p)) for p in range(1,n))}


def runs(w):
    result = []
    for l in range(len(w)):
        for r in range(l+2,len(w)+1):
            p = period(w[l:r])
            if r-l < 2*p or (l and w[l-1] == w[l-1+p]) or (r<len(w) and w[r] == w[r-p]):
                continue
            result.append((l,r,p))
    return result


lifting = 0
for n in range(2,8):
    for letters in product('01',repeat=n):
        v = ''.join(letters)
        if not primitive(v):
            continue
        for x in '012':
            blocks = [a if a == x else x+a for a in v]
            w = ''.join(blocks)
            starts = [sum(map(len,blocks[:i])) for i in range(n)]
            expected = {starts[i] for i in critical(v) if v[i-1] != x} | {starts[i]+1 for i in critical(v) if v[i] != x}
            assert critical(w) == expected, (v,x,expected,critical(w))
            assert primitive(w)
            lifting += 1
print('Independent lifting oracle:', lifting, 'primitive-word/letter cases, 0 failures')

# The earlier run is shorter on its left. The old right-shift seed maps to -1.
w = 'aab#aaab'
found = locate(w,3)
assert any(item[:3] == (0,5,3) for item in found), found
print('Right-break regression: aab#aaab -> (0, 5, 3); old left seed 4 - 5 = -1 rejects the correct shift')

words = [''.join(t) for n in range(1,6) for t in product('ab',repeat=n)]
run_cache = {w:runs(w) for w in words}
obligations = 0
pairs = 0
for a in words:
    for b in words:
        w = a+'#'+b
        actual = {item[:3] for item in locate(w,len(a))}
        pairs += 1
        for i in range(len(a)):
            for j in range(len(b)):
                length = 0
                while i+length<len(a) and j+length<len(b) and a[i+length] == b[j+length]:
                    length += 1
                if length < 3:
                    continue
                u = a[i:i+length]
                # The shared factor has a right-broken run, with >= 2 least periods.
                eligible = any(r < length for l,r,p in run_cache[u])
                if not eligible:
                    continue
                left = 0
                while i-left>0 and j-left>0 and a[i-left-1] == b[j-left-1]:
                    left += 1
                expected = (i-left,len(a)+1+j-left,length+left)
                assert expected in actual, (a,b,i,j,u,expected,actual)
                obligations += 1
print('Independent copy oracle:', pairs, 'binary block pairs (lengths 1..5),', obligations, 'right-broken shared-factor obligations, 0 failures')
print('PASS: independent second-reading checks')
