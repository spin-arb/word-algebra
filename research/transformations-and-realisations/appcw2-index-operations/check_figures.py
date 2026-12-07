"""R4: Figures 2.21 and 2.22 of appcw-ms ch. 2 (y = aabbabb)."""
from ops import (SA, position_transducer, transduce, shortest_word_depth,
                 forbidden_words_trie, trie_words, useless_nodes, minimal_forbidden)

y = "aabbabb"
sa = SA(y)
edge_out, term_out, LC = position_transducer(sa)
# name each state by its shortest word (BFS, letters in order)
name = {0: ""}
from collections import deque
dq = deque([0])
while dq:
    p = dq.popleft()
    for a in sorted(sa.nxt[p]):
        q = sa.nxt[p][a]
        if q not in name:
            name[q] = name[p] + a
            dq.append(q)
print("Figure 2.21: T(aabbabb)")
print(f"states {len(sa.nxt)}; terminal outputs (state named by shortest word):",
      {name[p] or 'eps': t for p, t in sorted(term_out.items(), key=lambda z: len(name[z[0]]))})
print("edges with nonzero output:",
      sorted((name[p] or 'eps', a, name[sa.nxt[p][a]], s) for (p, a), s in edge_out.items() if s))
end, s = transduce(sa, edge_out, "abb")
print(f"reading abb: output {s}; end state terminal {end in sa.terminal} with output {term_out.get(end)};"
      f" suffix position {s + term_out.get(end, 0)}")
assert s == 1 and term_out[end] == 3 and s + term_out[end] == 4  # caption of Figure 2.21

print()
print("Figure 2.22: trie of I(aabbabb) over {a, b, c}")
ch, term, node_state = forbidden_words_trie(sa, "abc")
I = sorted(trie_words(ch, term), key=lambda w: (len(w), w))
print("I(y) =", I, "| oracle agrees:", set(I) == minimal_forbidden(y, "abc"))
assert "babba" in I  # caption
assert set(I) == minimal_forbidden(y, "abc")
# trie nodes without a terminal descendant, by the A(y) state they copy (named
# by its shortest word) and by spine index when that word is a prefix of y
u = useless_nodes(ch, term)
names = sorted(name[node_state[p]] for p in u)
print("removable trie nodes (no terminal below):", names,
      "| spine indices:", [len(w) for w in names if y.startswith(w)])
