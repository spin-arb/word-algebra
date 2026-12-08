"""Independent check of avoid.c on the R2 rows: enumerate binary avoiders with a full
(not suffix-only) brute-force encounter test written separately from avoid.c."""
import itertools, sys

def instance(p, s):
    # all ways to cut s into len(p) nonempty blocks consistent with p
    n, k = len(s), len(p)
    for cuts in itertools.combinations(range(1, n), k - 1):
        b = [0, *cuts, n]
        h = {}
        ok = True
        for i, v in enumerate(p):
            x = s[b[i]:b[i + 1]]
            if h.setdefault(v, x) != x:
                ok = False; break
        if ok:
            return True
    return False

def encounters(w, p):
    return any(instance(p, w[a:b]) for a in range(len(w)) for b in range(a + len(p), len(w) + 1))

def enumerate_avoiders(p, limit=60):
    level, total, longest = [''], 1, ''
    while level:
        nxt = [w + c for w in level for c in 'ab' if not encounters(w + c, p)]
        total += len(nxt)
        if nxt: longest = nxt[0]
        level = nxt
        if level and len(level[0]) > limit:
            return 'cut', total, len(level[0]), ''
    return 'terminated', total, len(longest), longest

for p in sys.argv[1:]:
    st, total, ml, w = enumerate_avoiders(p)
    print(p, st, total, ml)
