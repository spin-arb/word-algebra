+++
id = "construction.appcw2-suffix-structure-construction-algorithms"
kind = "construction"
notation = "y a word of length n over A, positions 0-based; T(y) the suffix trie, S(y) the compact suffix tree, A(y) the suffix automaton (minimal automaton of Suff(y)); a fork is a state of out-degree >= 2, or of out-degree 1 and terminal; s_y the suffix link on T(y) and S(y) (s_y(au) = u), f_y the suffix link on A(y), lg_y(p) the length of the longest word of state p; an edge (p, a, q) of A(y) is solid iff lg(q) = lg(p) + 1; sl, L, f the tables realising s_y, lg_y, f_y"
standing = "source-stated (appcw ch. 2, secs. 2.1, 2.2, 2.4, appcw-ms pp. 103-116, 124-132); computational-evidence (each procedure implemented literally and compared with oracles computed from the factor set on all words up to renaming over at most 1-4 letters to lengths 40, 15, 10, 8; costs counted exactly to lengths 18, 12, 10); one printed proof step refuted with an exact witness and repaired (Thm. 2.4.8, p. 131); exact cost maxima are computational evidence, not proved; no second reader"
statement = "Nine procedures of appcw ch. 2 build the three index structures on-line or suffix by suffix: SuffixTrie with SlowFind builds T(y) in n(n+1)/2 steps; SuffixTrie-bis with SlowFind-bis adds suffix links to resume each head search from the link of the previous fork and runs in Theta(Card T(y)); SuffixTree with SlowFindC and FastFind builds the compact tree S(y) by the same suffix insertion, computing a missing link by re-scanning the parent edge label from the parent's link (Lemma 2.2.4), and runs in O(n log Card A); SuffixAutomaton with Extension and Clone builds A(y) letter by letter, adding one state per letter and splitting (cloning) a state when the edge reached on the suffix path is not solid, in O(n log Card A) time and O(n) space, or O(n) time with an uninitialised sparse transition matrix."
hypotheses = [
  "SuffixTrie-bis defines its suffix-link table exactly on the initial state, the forks and their nonempty ancestors; the text says links are computed only there (p. 106), and every word checked shows equality",
  "the clone-loop potential in the proof of Thm. 2.4.8 (p. 131) increases strictly inside each call of Clone but only weakly across calls: abbbb repeats position 3, and aabababbababbabb has 17 defined tests at n = 16, more than the n - 1 a strict potential would allow; the bound becomes (n - 1) + (number of clones) <= 2n - 3",
  "figure numbering: suffix tries and compact trees (Figures 2.1-2.3, 2.6, 2.8-2.9) are numbered in creation order; suffix automata (Figures 2.10-2.17) are numbered by prefix length along the spine, with clones primed",
]
sources = [
  "appcw; appcw-ms; manuscript pp. 103-107; ch. 2, sec. 2.1; T(y), head, tail, fork, SuffixTrie, SlowFind, Prop. 2.1.1, s_y, SlowFind-bis, SuffixTrie-bis, Prop. 2.1.2, the position-tree remark on a^k b^k a^k b^k, Figures 2.1-2.4",
  "appcw; appcw-ms; manuscript pp. 109-116; ch. 2, secs. 2.2-2.2.2; label pairs (Prop. 2.2.2, Figure 2.6), Prop. 2.2.3, Lemma 2.2.4, SuffixTree, SlowFindC, FastFind, Lemma 2.2.5, Cor. 2.2.6, Thm. 2.2.7, Figures 2.7-2.9",
  "appcw; appcw-ms; manuscript pp. 124-132; ch. 2, secs. 2.4.2-2.4.4; f_y, lg_y, solid edges, Prop. 2.4.5, Cor. 2.4.6, SuffixAutomaton, Extension, Clone, Thm. 2.4.7 and its three cases, the Boolean-solidity variant, Thms. 2.4.8-2.4.9, Figures 2.13-2.17",
  "Printed (2005) locators unknown; manuscript page numbers only",
]
dependencies = ["library/structures/suffix-index-structures.md", "library/laws/suffix-automaton-size-bounds.md", "library/operators/suffix-index-operations.md"]
evidence = ["research/transformations-and-realisations/appcw2-construction-algorithms/LOG.md", "research/transformations-and-realisations/appcw2-construction-algorithms/findings.tsv", "research/transformations-and-realisations/appcw2-construction-algorithms/algos.py", "research/transformations-and-realisations/appcw2-construction-algorithms/check.py", "research/transformations-and-realisations/appcw2-construction-algorithms/check_figures.py", "research/transformations-and-realisations/appcw2-construction-algorithms/costs.py", "research/transformations-and-realisations/appcw2-construction-algorithms/runs/"]
+++

# Construction algorithms for suffix tries, suffix trees and suffix automata (Lothaire III, ch. 2)

The structures themselves, their states and their size laws are in [suffix-index-structures](../structures/suffix-index-structures.md) and [suffix-automaton-size-bounds](../laws/suffix-automaton-size-bounds.md); the queries run on them are in [suffix-index-operations](../operators/suffix-index-operations.md). This record is about how the chapter *builds* them and what each build costs. Pages are `appcw-ms` manuscript pages; printed locators are unknown. The pseudo-code is not reproduced; each procedure is described by what its lines do, and the Python realisation in the evidence carries the source line numbers as comments.

## 1. Suffix trie, suffix by suffix (pp. 103-107)

**Construction (SuffixTrie, SlowFind, p. 105).** Insert the suffixes y[i..n−1] for i = 0, 1, …, n−1. For each, walk from the initial state letter by letter as long as a transition exists (SlowFind). The walk reads the *head*, the longest prefix of the suffix already present, and stops at the *fork*. Then graft a fresh path for the *tail* and put output i on its end. Finally give the initial state output n.

*Cost (Prop. 2.1.1).* Suffix i costs exactly (head length) + (tail length) = n − i steps, so n(n+1)/2 in all, for every word. Checked as an equality on every word in range.

**Construction (SuffixTrie-bis, SlowFind-bis, pp. 106-107).** If the suffix at i has head az, then z is a prefix of the head of the suffix at i+1. So the next head search can start from the state z = s_y(az) instead of the initial state. SlowFind-bis maintains the link table sℓ while it walks. Each time it crosses an edge (p, q) whose target has no link yet, it follows links from p downwards, defining sℓ of each newly reached state, until it meets a defined link or reaches the initial state. A child of the initial state gets the initial state as its link.

*Where links exist.* The text says links are computed "only for the forks and their ancestors" (p. 106). The check shows this is exact. At the end, sℓ is defined on the initial state, every fork and every nonempty ancestor of a fork, and nowhere else. Figure 2.3 (four dashed links, read from a render of p. 106) is reproduced.

*Cost (Prop. 2.1.2).* Each inner step defines a new link, so there are at most Card Q of them, where Q is the state set of T(y). Counting outer steps, inner steps, grafted states and one unit per suffix, the total per state is largest on aⁿ, where it is (4n − 3)/(n + 1) < 4. So Θ(Card Q) holds with a constant below 4 for this count. Since Card Q can be quadratic (n distinct letters), the speed-up is real only when T(y) is small.

*Position tree (p. 107).* Pruning hanging branches below the forks gives the position tree. The text says that a^k b^k a^k b^k keeps more than k² nodes. Under the position-tree reading of the drawn-on record, the count is exactly k² + 4k + 1 for k = 1..12.

## 2. Compact suffix tree (pp. 110-116)

**Construction (SuffixTree, SlowFindC, FastFind, pp. 112-113).** This uses the same suffix-by-suffix strategy on the compact tree. Edges carry label pairs (i, ℓ) that name an occurrence y[i..i+ℓ−1] (Prop. 2.2.2, Figure 2.6). The loop for suffix i does three things:

1. *Link repair.* If the current fork has no link, take its parent t and the label (j, ℓ) of the edge (t, fork). If t is the initial state, drop the first letter (ℓ ← ℓ − 1). Then compute the link as δ(sℓ[t], y[k−ℓ..k−1]) with **FastFind**. This is Lemma 2.2.4: for an edge (p, q) to a fork q, s_y(q) = δ(s_y(p), label), or δ(p, label minus its first letter) when p is the initial state.
2. *Head search.* Search the head from the link with **SlowFindC**. It is SlowFind on word labels, and it splits an edge where the comparison stops inside the edge.
3. *Graft.* Add a leaf edge (k, n − k) for the tail. If the tail is empty, the fork itself takes the output.

FastFind exists because the word y[k−ℓ..k−1] is known to label a path. It therefore compares only the first letter of each edge and jumps over the rest (Lemma 2.2.5, Cor. 2.2.6). If the path ends inside an edge, it splits that edge and returns the new node.

*Correctness.* The literal code builds S(y), with correct outputs and labels, on every word checked. The table sℓ[t] that line 11 assumes is always defined there. When the construction ends, at most one nonempty fork is left without a link. Prop. 2.2.3 (the link of a nonempty fork is a fork) holds everywhere. Figures 2.6, 2.8(a)-(b) and 2.9(c)-(d) reproduce, including the state numbers 3, 4, 5, 6 and the fast-find split that creates the link 3 → 5.

*Cost (Thm. 2.2.7).* The proof uses two potentials. Every FastFind stage except a call's last strictly advances the start position j, and j never decreases. Every SlowFindC step strictly advances k. Both hold on every run. The exact worst cases found are:

| counted quantity | maximum | attained by |
|---|---|---|
| SlowFindC letter comparisons | n − 1 | aⁿ only |
| SlowFindC edge steps | n − 2 (n ≥ 4) | many words |
| FastFind calls | n − 2 (n ≥ 3) | aⁿ and one other |
| FastFind stages | n − 2 for 3 ≤ n ≤ 7; 2n − 9 for 8 ≤ n ≤ 18 | a b a^{n−2} only (n ≥ 8) |
| FastFind + SlowFindC stages | 2n − 6 (n ≥ 6) | three words, e.g. aab a^{n−4} b |

The ranges are all words up to renaming: binary to 18, ternary to 12, quaternary to 10. The maxima agree wherever the ranges overlap. They are computational evidence, not proved. The FastFind count is the only one that exceeds n. It does so for the reason the proof allows: one non-advancing stage per call.

## 3. Suffix automaton, letter by letter (pp. 126-132)

**Construction (SuffixAutomaton, Extension, Clone, pp. 126-127).** Keep A(w), the tables L = lg_w and f = f_w, and the state last = δ(q₀, w). To read the next letter a:

1. Create new with L[new] = L[last] + 1.
2. Walk the suffix path of last, adding an a-edge to new from each state that has none (first loop).
3. Then, where the walk stopped:
   - (case 1) If it ran off the initial state, a is a new letter and f[new] = q₀.
   - (case 2) If it stopped at p with a solid edge (p, a, q), set f[new] = q.
   - (case 3) If the edge is not solid, **clone** q. The clone gets length L[p] + 1, a copy of q's out-edges and q's old link. Then q and new both link to the clone, and every a-edge into q from p and its successors on the suffix path is redirected to the clone (second loop).
4. After the last letter, mark the suffix path of last terminal (Cor. 2.4.6).

The three cases are Cor. 2.3.12, Cor. 2.3.11 and Thm. 2.3.10. The literal code builds A(y), with L = lg_y and f = f_y, on every word checked. The oracle is the Moore quotient of T(y), never an on-line construction. Figures 2.13-2.17 reproduce: the ten suffix links of A(aabbabb), the suffix path ⟨9, 3, 2, 1, 0⟩ and the three extensions of A(ccccbbccc) by d, c and b. In the extension by b, the clone 5′′ has class {cccb, ccb, cb}, the edges from 1, 2, 3 are redirected, and 5 keeps only ccccb.

**Variant (pp. 130-131).** Mark the first edge created by each loop solid and every other created edge non-solid, including the edges Clone copies. This replaces the length test, and table L can then be dropped. After every Extension on every word checked, the marks equal [L[p] + 1 = L[q]].

**Cost (Thm. 2.4.8, p. 131).** The proof bounds each loop by a potential.

- *First loop.* Take k = |w| − |u|, where u is the longest word of the state tested. As printed, it increases strictly within a call and does not decrease between calls. Confirmed everywhere.
- *Second loop: a printed step fails.* The text says the position of v as a suffix of w "increases strictly at each test during successive calls", where v is the longest word of the state tested. That holds within a call but **not across calls**. For y = abbbb, the clone loops of the 4th and 5th letters each make one test, both at position 3. A strict potential with values in 1..n−1 would allow at most n − 1 such tests. y = aabababbababbabb (n = 16) has 17.
- *Repair.* The position is strict within a call and non-decreasing across calls. Non-decreasing is checked on every word in range. For consecutive extensions it follows from the text's own observation that the loop ends at s²_{wa}(wa), and that the next call's first test is at some s^j with j ≥ 2. So there are at most (n − 1) + (number of clones) ≤ 2n − 3 tests. The theorem's O(n log Card A) time and O(n) space are unaffected.

Exact worst cases (same ranges as section 2):

| counted quantity | maximum | attained by |
|---|---|---|
| first-loop iterations (edges to new) | 2n − 1 | a^{n−1}b (among others over ≥ 3 letters) |
| clones = case-3 extensions | n − 2 (n ≥ 3) | ab^{n−1} only |
| both loops, binary | 3n − 8 (n ≥ 5) | ab^{n−2}a only |
| both loops, ≥ 3 letters | 3n − 4 (n ≥ 4) | ab^{n−2}c only |
| second-loop iterations, binary n = 3..18 | 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 14, 16, 17, 19, 20, 22 | no simple form found |

The clone maximum n − 2 also follows from Prop. 2.4.1: the automaton has at most 2n − 1 states, n + 1 of them on the spine. Over three or more letters, the both-loop maximum 3n − 4 equals the edge maximum of Prop. 2.4.3 and is attained by the same word. The other maxima are computational evidence only.

**Fixed alphabet (Thm. 2.4.9).** The proof names a sparse table used without initialisation. Here it is realised with the standard certificate pair: an entry is valid iff its slot index lies below the fill counter and points back to it. The arrays are filled with random garbage before use. The resulting transitions agree with the successor lists on every word checked, and each operation uses at most five array accesses.

## Transport and boundaries

- Tries and trees in the figures are numbered in creation order, and the literal code reproduces those numbers. Automaton figures name states by prefix length and prime the clones. In creation order, 5′ in Figure 2.14 is the 7th state and 5′′ in Figure 2.17 is the 12th. A reader matching the code to a figure must translate.
- For n = 0, all three constructions return the single initial state, with output 0 (trie, tree) or terminal (automaton).
- Nothing here is a second reading. The general maxima are open.
