"""s3: least total length of a 4-element binary code with two or more infinite words having
two factorisations that start differently (Prop 6.3.15 fails beyond Card 3), and the
growth of such prefixes for Example 6.3.17 (p. 194)."""
from itertools import product as iproduct
from codes import *
from codes import _eclose

def prefix_counts(X, N):
    S, nfa = ambiguous_infinite_nfa(X)
    layer = {_eclose(nfa, {S})}
    out = []
    # count distinct words: track (word-set) via subset per word; use dict word->subset
    cur = {"": _eclose(nfa, {S})}
    for n in range(1, N + 1):
        nxt = {}
        for w, sub in cur.items():
            succ = {}
            for v in sub:
                for a, m in nfa[v]:
                    if a:
                        succ.setdefault(a, set()).add(m)
            for a, ms in succ.items():
                nxt[w + a] = _eclose(nfa, ms)
        cur = nxt
        out.append(len(cur))
    return out

def sets_of_total(A, k, L):
    """k-sets of distinct words over A with total length exactly L."""
    def parts(k, L, lo):
        if k == 0:
            if L == 0:
                yield ()
            return
        for l in range(lo, L - (k - 1) * lo + 1):
            for rest in parts(k - 1, L - l, l):
                yield (l,) + rest
    seen = set()
    for ls in parts(k, L, 1):
        for ws in iproduct(*[words(A, l) for l in ls]):
            X = frozenset(ws)
            if len(X) == k and X not in seen:
                seen.add(X)
                yield tuple(sorted(X))

for L in range(4, 14):
    found = []
    for X in sets_of_total("ab", 4, L):
        if is_code(X) and not is_omega_code(X) and ambiguous_infinite_words(X)[0] == "many":
            found.append(X)
    if found:
        print("least total length", L, "count", len(found))
        for X in found[:12]:
            print("  ", X, "reversal omega:", is_omega_code(revset(X)), "prefix counts n=13..16:", prefix_counts(X, 16)[-4:])
        break
X = ("ba", "bab", "abaa", "aabaab")
print("Example 6.3.17", X, "prefix counts n=5,10,..,30 (every 5th):", prefix_counts(X, 30)[4::5])
