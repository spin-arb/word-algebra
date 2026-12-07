"""Exhaustive verification of the size laws of appcw-ms ch. 2 (rules R2-R4 of
LOG.md).  Words in first-occurrence normal form over <= k letters (every
quantity checked is invariant under renaming letters; Card A = k is the
ambient alphabet for forbidden words).  Usage: sweep.py k N"""
import sys
from collections import defaultdict
from idx import *

k, N = int(sys.argv[1]), int(sys.argv[2])
L = "abcdefgh"[:k]

def normal_words(n):
    def rec(w, m):
        if len(w) == n:
            yield w; return
        for i in range(min(m + 1, k)):
            yield from rec(w + L[i], max(m, i + 1))
    yield from rec("", 0)

fails = []
attain = defaultdict(list)   # (law, n) -> words attaining the stated extreme
maxima = defaultdict(int)
tot = 0
for n in range(1, N + 1):
    for y in normal_words(n):
        tot += 1
        A = sa_by_definition(y); B = sa_online(y)
        if canon(A) != canon(B):
            fails.append(("R2 iso", y))
        st, ed = A["states"], len(A["edges"])
        # Prop 2.4.1
        if n == 1 and st != 2: fails.append(("2.4.1 n=1", y))
        if n > 1 and not (n + 1 <= st <= 2 * n - 1): fails.append(("2.4.1", y))
        if n > 1 and st == 2 * n - 1: attain[("st=2n-1", n)].append(y)
        # Lemma 2.4.2
        if ed > st + n - 2: fails.append(("2.4.2", y))
        if ed == st + n - 2: maxima[("ed=st+n-2 count", n)] += 1
        # Prop 2.4.3
        if n == 1 and ed != 1: fails.append(("2.4.3 n=1", y))
        if n == 2 and ed not in (2, 3): fails.append(("2.4.3 n=2", y))
        if n > 2 and not (n <= ed <= 3 * n - 4): fails.append(("2.4.3", y))
        if n > 2 and ed == 3 * n - 4: attain[("ed=3n-4", n)].append(y)
        # Cor 2.4.6
        p = B["last"]; sp = set()
        while p != -1: sp.add(p); p = B["link"][p]
        if sp != B["terminal"]: fails.append(("2.4.6", y))
        # Theorem 2.3.10 consequence: each letter adds 1 or 2 states
        if n > 1:
            prev = sa_online(y[:-1])["states"]
            if st - prev not in (1, 2): fails.append(("2.3.10 increment", y))
        # Prop 2.2.1
        t = trie_stats(y); s2 = stree_by_compaction(y)
        if t["stree"] != s2["nodes"]: fails.append(("R2 stree", y))
        if not (n + 1 <= t["stree"] <= 2 * n): fails.append(("2.2.1 nodes", y))
        if not (1 <= t["forks"] <= n): fails.append(("2.2.1 forks", y))
        if t["stree"] == 2 * n: attain[("stree=2n", n)].append(y)
        if t["forks"] == n: attain[("forks=n", n)].append(y)
        if s2["edges"] != s2["nodes"] - 1: fails.append(("2.2.2 tree edges", y))
        # Props 2.5.2, 2.5.3
        c = compact_sa(B); c2 = compact_sa_by_minimising_stree(y)
        if (c["states"], c["edges"]) != (c2["states"], c2["edges"]): fails.append(("R2 AC", y))
        if not (2 <= c["states"] <= n + 1): fails.append(("2.5.2", y))
        if c["states"] == n + 1: attain[("ec=n+1", n)].append(y)
        if c["states"] == 2: attain[("ec=2", n)].append(y)
        if n == 1 and c["edges"] != 1: fails.append(("2.5.3 n=1", y))
        if n > 1 and c["edges"] > 2 * (n - 1): fails.append(("2.5.3", y))
        if n > 1 and c["edges"] == 2 * (n - 1): attain[("fc=2(n-1)", n)].append(y)
        # Prop 2.7.4 with Card A = k
        I = minimal_forbidden(y, L)
        alpha = len(set(y))
        bound = k if n < 2 else k + (2 * n - 3) * (alpha - 1)
        if n < 2 and len(I) != k: fails.append(("2.7.4 small", y))
        if n >= 2 and len(I) > bound: fails.append(("2.7.4", y))
        maxima[("maxI", n)] = max(maxima[("maxI", n)], len(I))
        if n >= 2 and len(I) == bound: attain[("I=bound", n)].append(y)
        # Problem 2.3.1: last letter unique => F(y) has the same states and edges as A(y)
        if y[-1] not in y[:-1]:
            Fa = factor_automaton_size(y)
            if Fa["states"] != st or len(Fa["edges"]) != ed:
                fails.append(("P2.3.1", y))

print(f"k={k} N={N} words(normal forms)={tot} failures={len(fails)}")
for f in fails[:30]: print("FAIL", f)
for key in sorted(attain, key=lambda x: (x[0], x[1])):
    ws = attain[key]
    print(f"attain {key[0]} n={key[1]}: {len(ws)} " + (" ".join(ws) if len(ws) <= 8 else " ".join(ws[:8]) + " ..."))
for key in sorted(maxima):
    print(f"max {key[0]} n={key[1]}: {maxima[key]}")
