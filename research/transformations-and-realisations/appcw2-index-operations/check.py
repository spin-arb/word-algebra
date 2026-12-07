"""Exhaustive checks of H1-H6 and H8 (LOG.md) against the brute-force oracle.

usage: python3 check.py K N   (all words over exactly K letters, up to renaming,
of every length 1..N; the query alphabet adds one letter absent from y)
"""
import sys
from collections import defaultdict
from ops import (SA, Compact, tables, sa_out, list_positions, position_transducer,
                 transduce, longest_repeat_by_fork, longest_k_repeat_by_nb,
                 marker_by_automaton, forbidden_words_trie, trie_words, useless_nodes,
                 avoidance_automaton, accepts, trim, minimal_states_fact, minimise_count,
                 occurrences, minimal_forbidden, normal_forms, words)

K, N = int(sys.argv[1]), int(sys.argv[2])
letters = "abcd"[:K]
alphabet = "abcd"[:K + 1]  # one letter absent from y

fails = defaultdict(list)
stats = defaultdict(int)
ratio_A = defaultdict(float)   # n -> max explored edges / k on A(y)
ratio_C = defaultdict(float)   # n -> max explored edges / k on A_C(y)
marker_gap = 0                 # words where a non-factor is a strictly shorter marker
h8_size = defaultdict(int)


def bad(tag, y, msg):
    if len(fails[tag]) < 5:
        fails[tag].append((y, msg))
    stats["fail:" + tag] += 1


for n in range(1, N + 1):
    for y in normal_forms(K, n):
        stats["words"] += 1
        occ = occurrences(y)
        sa = SA(y)
        C = Compact(sa)
        outA = sa_out(sa)
        LC, SC, NB, CS = tables(outA, sa.terminal)
        cLC, cSC, cNB, cCS = tables(C.out, C.terminal)
        # H2 number of factors (p. 140)
        if CS[0] != len(occ) or cCS[0] != len(occ):
            bad("CS", y, (CS[0], cCS[0], len(occ)))
        edge_out, term_out, _ = position_transducer(sa)
        for x, L in occ.items():
            stats["queries"] += 1
            first, last, k = L[0], L[-1], len(L)
            # H1 via the definitions of lc and sc
            rc = [n - i - len(x) for i in L]
            if first != n - max(rc) - len(x) or last != n - min(rc) - len(x):
                bad("H1", y, x)
            # H2 on A(y)
            p = sa.run(x)
            if (n - LC[p] - len(x), n - SC[p] - len(x), NB[p]) != (first, last, k):
                bad("H2-A", y, x)
            if CS[p] != sum(1 for w in occ if w.startswith(x)):
                bad("CS-A", y, x)
            # H2 on A_C(y), with overshoot w
            q, w = C.end(x)
            if (n - cLC[q] - len(x) - len(w), n - cSC[q] - len(x) - len(w), cNB[q]) != (first, last, k):
                bad("H2-C", y, x)
            # H3 list of positions
            posC, costC = list_positions(C.out, C.terminal, q, n, len(x) + len(w))
            posA, costA = list_positions(outA, sa.terminal, p, n, len(x))
            if posC != L or posA != L:
                bad("H3-list", y, x)
            ratio_C[n] = max(ratio_C[n], costC / k)
            ratio_A[n] = max(ratio_A[n], costA / k)
            if costC > 2 * k - 1:
                bad("H3-bound", y, (x, costC, k))
            # H4 transducer of positions
            s_end, s = transduce(sa, edge_out, x)
            if s != first:
                bad("H4", y, x)
            if s_end in sa.terminal:
                if n - len(x) not in L or s + term_out[s_end] != n - len(x):
                    bad("H4-terminal", y, x)
            elif L[-1] == n - len(x):
                bad("H4-terminal-missed", y, x)
        # H2 membership (Prop. 2.6.1) on random-free exhaustive queries
        for x in words(alphabet, min(n + 1, 5)):
            u = C.longest_prefix_factor(x)
            j = max(i for i in range(len(x) + 1) if x[:i] in occ)
            if len(u) != j:
                bad("membership", y, x)
        # H5 longest repeat (k = 2 by forks; general k by NB) and markers
        for k in range(2, 5):
            brute = max(len(x) for x, L in occ.items() if len(L) >= k) if any(len(L) >= k for L in occ.values()) else None
            if longest_k_repeat_by_nb(sa, NB, k) != brute:
                bad("H5-repeat-NB", y, k)
            if k == 2 and longest_repeat_by_fork(sa) != brute:
                bad("H5-repeat-fork", y, (longest_repeat_by_fork(sa), brute))
            rare = [len(x) for x, L in occ.items() if len(L) < k]
            bm = min(rare) if rare else None
            if marker_by_automaton(sa, NB, k) != bm:
                bad("H5-marker", y, k)
            # literal reading: a non-factor has 0 < k occurrences
            mf = min(len(u) for u in minimal_forbidden(y, letters))  if minimal_forbidden(y, letters) else None
            if mf is not None and bm is not None and mf < bm:
                marker_gap += 1
        # H6 ForbiddenWords
        ch, term, node_state = forbidden_words_trie(sa, alphabet)
        got = sorted(trie_words(ch, term))
        I = minimal_forbidden(y, alphabet)
        if got != sorted(I) or len(got) != len(set(got)):
            bad("H6", y, (got, sorted(I)))
        # H8 avoidance automaton of I(y) accepts Fact(y); size vs F(y)
        d, states = avoidance_automaton(I, alphabet)
        d = trim(d)
        lang, st = set(), [(0, "")]
        while st:  # the language of d, enumerated up to length n + 1
            p, w = st.pop()
            lang.add(w)
            if len(w) <= n:
                st.extend((q, w + a) for a, q in d[p].items())
        if lang != set(occ):  # equality also excludes every word of length n + 1
            bad("H8-language", y, sorted(lang ^ set(occ))[:3])
        mF = minimal_states_fact(y)
        if minimise_count(d) != mF:
            bad("H8-minimise-sanity", y, (minimise_count(d), mF))
        h8_size[("equal" if len(d) == mF else "larger")] += 1
        if len(d) != mF:
            bad("H8-minimal", y, (len(d), mF))

print(f"K={K} N={N} alphabet={alphabet}")
for key in sorted(stats):
    print(f"{key}\t{stats[key]}")
print("H3 max explored-edges/k on A_C(y) by n:", {n: round(r, 3) for n, r in sorted(ratio_C.items())})
print("H3 max explored-edges/k on A(y)  by n:", {n: round(r, 3) for n, r in sorted(ratio_A.items())})
print("H5 words*k where a non-factor is a strictly shorter 'marker' (literal reading):", marker_gap)
print("H8 trimmed avoidance automaton of I(y) vs F(y):", dict(h8_size))
for tag, ex in sorted(fails.items()):
    print("FAIL", tag, ex)
print("RESULT", "no failures" if not fails else "failures: " + ", ".join(sorted(fails)))
