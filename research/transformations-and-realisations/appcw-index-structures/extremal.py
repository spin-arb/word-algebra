"""Follow-up extremal computations (observations, exhaustive over the stated range):
max compact-suffix-tree nodes, max suffix-automaton edges per alphabet size,
words attaining the lower bound st(y) = n+1, and AC(a^n) edge count."""
from collections import defaultdict
from idx import *
def normal_words(n, k):
    L = "abcd"[:k]
    def rec(w, m):
        if len(w) == n: yield w; return
        for i in range(min(m + 1, k)): yield from rec(w + L[i], max(m, i + 1))
    yield from rec("", 0)
for k, N in ((2, 13), (3, 9), (4, 8)):
    for n in range(1, N + 1):
        ms = 0; msw = []; me = 0; mew = []; low = []
        for y in normal_words(n, k):
            s = stree_by_compaction(y)["nodes"]
            if s > ms: ms, msw = s, [y]
            elif s == ms: msw.append(y)
            A = sa_online(y); e = len(A["edges"])
            if e > me: me, mew = e, [y]
            elif e == me: mew.append(y)
            if A["states"] == n + 1 and len(set(y)) == k: low.append(y)
        f = lambda ws: " ".join(ws[:6]) + (" ..." if len(ws) > 6 else "")
        print(f"k={k} n={n} maxS={ms} (2n-1={2*n-1}) attainers {len(msw)}: {f(msw)} | maxEd={me} attainers {len(mew)}: {f(mew)} | st=n+1 using all {k} letters: {len(low)}: {f(low)}")
print("AC(a^n): " + " ".join(f"n={n}:{compact_sa(sa_online('a'*n))}" for n in range(1, 7)))
f = ["a", "ab"]
while len(f[-1]) < 3000: f.append(f[-1] + f[-2])
print("Fibonacci st-|f|:", [sa_online(w)["states"] - len(w) for w in f])
fw = f[-1]
print("Fibonacci prefixes 1..2000 with st != n+1:", [n for n in range(1, 2001) if sa_online(fw[:n])["states"] != n + 1][:20])
