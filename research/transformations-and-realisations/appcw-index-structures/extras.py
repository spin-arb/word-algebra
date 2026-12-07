"""Finite computations for Problem 2.2.2 (Fibonacci words), the position-tree
remark of p. 107, and maxima of the factor automaton F(y) (Problem 2.3.2)."""
from itertools import product
from idx import *

print("# Position tree of a^k b^k a^k b^k (p. 107 remark: more than k^2 nodes)")
for kk in range(1, 16):
    y = "a"*kk + "b"*kk + "a"*kk + "b"*kk
    s = position_tree_size(y)
    print(f"k={kk} nodes={s} k^2={kk*kk} more={s > kk*kk}")

print("# Problem 2.2.2: Fibonacci words f_1=b? convention: f_0=a, f_1=ab, f_{i+1}=f_i f_{i-1}")
f = ["a", "ab"]
while len(f[-1]) < 400: f.append(f[-1] + f[-2])
for w in f[1:10]:
    A = sa_online(w); t = stree_by_compaction(w); c = compact_sa(A)
    print(f"|f|={len(w)} S nodes={t['nodes']} A states={A['states']} A edges={len(A['edges'])} AC states={c['states']} AC edges={c['edges']}")

print("# Problem 2.2.2: binary de Bruijn words (lexicographically least, linear, length 2^m+m-1)")
def debruijn(kk, m):
    a = [0]*kk*m; seq = []
    def db(t, p):
        if t > m:
            if m % p == 0: seq.extend(a[1:p+1])
        else:
            a[t] = a[t-p]; db(t+1, p)
            for j in range(a[t-p]+1, kk):
                a[t] = j; db(t+1, t)
    db(1, 1)
    return "".join("ab"[x] for x in seq + seq[:m-1])
for m in range(1, 9):
    w = debruijn(2, m)
    A = sa_online(w); t = stree_by_compaction(w); c = compact_sa(A)
    print(f"m={m} |w|={len(w)} S nodes={t['nodes']} A states={A['states']} A edges={len(A['edges'])} AC states={c['states']} AC edges={c['edges']}")

print("# Problem 2.3.2: max states/edges of the factor automaton F(y), all binary/ternary words")
for kk, N in ((2, 12), (3, 8)):
    for n in range(1, N+1):
        ms = me = 0
        for y in product("abc"[:kk], repeat=n):
            y = "".join(y)
            if y[0] != "a": continue
            F = factor_automaton_size(y)
            ms = max(ms, F["states"]); me = max(me, len(F["edges"]))
        print(f"k={kk} n={n} max F states={ms} max F edges={me}")
