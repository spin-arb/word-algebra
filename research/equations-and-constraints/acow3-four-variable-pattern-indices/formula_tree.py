"""Exhaustive search of k-letter words avoiding a formula (fragments separated by '.').
A word w encounters f = f1.f2... if one non-erasing h makes every h(fi) a factor of w.
Termination (finite tree) shows every infinite k-letter word encounters f; with the general
absorption law (mu(u c v) = index of the formula u.v) this bounds a pattern's index below.
usage: python3 formula_tree.py FORMULA K [NODECAP [DEPTH]] -> FORMULA K status nodes maxlen witness"""
import sys, itertools
DEPTH = int(sys.argv[4]) if len(sys.argv) > 4 else 400
F = sys.argv[1].split('.'); K = int(sys.argv[2]); CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 10**7
VARS = sorted(set(''.join(F)))

def bindings_suffix(frag, w):
    """all h on vars(frag) with h(frag) a suffix of w"""
    vs = sorted(set(frag)); n = len(w)
    for lens in itertools.product(range(1, n + 1), repeat=len(vs)):
        L = dict(zip(vs, lens)); tot = sum(L[c] for c in frag)
        if tot > n: continue
        h, pos, ok = {}, n - tot, True
        for c in frag:
            s = w[pos:pos + L[c]]
            if h.setdefault(c, s) != s: ok = False; break
            pos += L[c]
        if ok: yield h

def complete(h, w):
    """extend h to all variables so that every fragment is a factor of w"""
    free = [v for v in VARS if v not in h]
    if not free:
        return all(''.join(h[c] for c in f) in w for f in F)
    # only fragments fully bound can be tested early; enumerate factors of w for the next free variable
    v = free[0]
    facs = {w[i:j] for i in range(len(w)) for j in range(i + 1, len(w) + 1)}
    for s in facs:
        h[v] = s
        if all(''.join(h[c] for c in f) in w for f in F if all(c in h for c in f)) and complete(h, w):
            del h[v]; return True
        del h[v]
    return False

def encounters_new(w):
    return any(complete(dict(h), w) for f in F for h in bindings_suffix(f, w))

nodes = 0; maxw = ''; status = 'terminated'
stack = [[0]]  # first letter fixed by symmetry
while stack:
    w = stack.pop(); nodes += 1
    if nodes > CAP: status = 'nodecap'; break
    s = ''.join(map(str, w))
    if encounters_new(s): continue
    if len(s) > len(maxw): maxw = s
    if len(s) >= DEPTH: status = 'depthcap'; break
    stack.extend(w + [c] for c in range(K - 1, -1, -1))
print(sys.argv[1], K, status, nodes, len(maxw), maxw)
