# Construction algorithms of Lothaire III ch. 2, line by line, with their exact costs

Investigation `transformations-and-realisations--appcw2-construction-algorithms`, mechanism `appcw2-online-construction-code-and-amortised-cost` (claimed 2026-12-08T01:49Z, session 5af495a19e11). Append-only: the frozen section is not edited after measurement; deviations and results are appended.

Draws on (provenance only): `research/transformations-and-realisations/appcw-index-structures/` and `research/transformations-and-realisations/appcw2-index-operations/` at 9cc450d. The first records the structures and their size laws and says that "the algorithm code on pp. 126-131 and 139-143 was not checked line by line"; the second checked pp. 139-143. This investigation takes the remaining construction code of the chapter.

## Source pins

- `appcw-ms` (sources/representations.tsv): `mainappcow.ps.gz` re-fetched 2026-12-08T01:45Z over plain HTTP, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825; decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34. Both match the registry.
- Chapter 2 = manuscript pp. 101-154 = PostScript pages 113-167 (sources/navigation.tsv). Converted with Ghostscript 10.02.1 `pdfwrite` and `pdftotext -layout`; working copy only, not committed. Page attribution from the running heads.
- Manuscript page numbers only; printed (2005) locators unknown. No source text is transcribed beyond algorithm names, line numbers, identifiers and formula shapes; the pseudo-code is re-expressed in Python, not copied.

## Reading (before freezing)

Read in full: pp. 103-116 (sec. 2.1 with SuffixTrie, SlowFind, Prop. 2.1.1, SlowFind-bis, SuffixTrie-bis, Prop. 2.1.2, the position-tree remark; sec. 2.2 with Prop. 2.2.3, Lemma 2.2.4, SuffixTree, SlowFindC, FastFind, Lemma 2.2.5, Cor. 2.2.6, Thm. 2.2.7, Figures 2.2, 2.3, 2.6-2.9) and pp. 121-132 (sec. 2.4 with SuffixAutomaton, Extension, Clone, Figures 2.13-2.17, Thms. 2.4.7-2.4.9 and the Boolean-solidity variant on pp. 130-131).

## Bounded question

Implemented literally, line by line, do the six procedures of sec. 2.1-2.2 and the three of sec. 2.4 build T(y), S(y) and A(y)? Do they reproduce the construction snapshots of Figures 2.2, 2.3, 2.8, 2.9, 2.14-2.17, including the state numbers drawn there? What exactly do the amortisation arguments of Props. 2.1.1, 2.1.2, Thm. 2.2.7 and Thm. 2.4.8 count, and what are the exact worst cases of those counts for each length?

## Hypotheses and frozen decision rules (frozen 2026-12-08T01:55Z, before any computation)

Conventions: positions 0-based as in the source; states numbered in creation order from 0 (the source's figures appear to number states in creation order; this is a hypothesis, H-fig).

- H1 (SuffixTrie, SlowFind, Prop. 2.1.1, pp. 104-105). The literal code builds T(y) (states = factors, terminal outputs = positions, initial output n). The operation count (SlowFind steps + grafted states) is exactly n + (n-1) + ... + 1 = n(n+1)/2 for every word, as the proof says.
- H2 (SlowFind-bis, SuffixTrie-bis, Prop. 2.1.2, pp. 106-107). The literal code builds T(y) with sℓ correct on every state where it is defined, and sℓ is defined at least on every fork and every ancestor of a fork except the initial state (the text: "computed only for the forks and their ancestors"). The number of executions of the inner loop body (lines 5-6) is at most Card Q, and the total operation count is Theta(Card Q). Rule: we report the exact maximum over each length of (inner iterations + outer SlowFind iterations + grafted states) / Card Q.
- H3 (SuffixTree, SlowFindC, FastFind, Lemma 2.2.4, Thm. 2.2.7, pp. 110-116). The literal code builds S(y) (compact; output on every terminal node; label pairs (i, ℓ) naming an occurrence). On every call of line 11, sℓ[t] is defined (the code assumes it). Lemma 2.2.4 holds on every edge with a fork target. The numbers of FastFind stages and of SlowFindC stages (calls of Target that succeed) are each at most n plus the number of calls, as in the proof of Thm. 2.2.7; we report exact worst cases.
- H4 (SuffixAutomaton, Extension, Clone, Thm. 2.4.7, pp. 126-130). The literal code builds A(y) (isomorphic, with terminal states, to the minimal automaton of Suff(y) computed independently by Moore minimisation of the suffix trie), with L = lg and f = f_y.
- H5 (Boolean solidity, pp. 130-131). Marking the first edge created by each of the two loops solid and every other created edge non-solid gives the same automaton and an edge mark equal to [L[p] + 1 = L[q]] at every step. Rule: compare marks after every Extension; any disagreement is reported with the first witness.
- H6 (Thm. 2.4.8 proof, p. 131). The potential k = |w| - |u| strictly increases at each test of the first loop of Extension and never decreases between calls; the analogous position for the Clone loop also. Total first-loop and clone-loop iterations are each at most n. We report the exact worst case of each and of their sum, per length, and the attaining words.
- H-fig (figures). Figures 2.2, 2.3 (trie of ababbb during and after construction, suffix links on forks and ancestors), 2.8-2.9 (S(abababbb) after the stated suffixes, forks 3, 5, 6), 2.13 (suffix links of A(aabbabb)), 2.14-2.17 (A(ccccbbccc) and its three extensions by d, c, b: suffix path ⟨9, 3, 2, 1, 0⟩, f[10] = 4, the clone of 5) reproduce from the literal code with creation-order numbering. Rule: any mismatch is recorded after one re-read of the figure; a primed label in a figure is matched by structure (it names a state that is not on the spine), not by number.
- H7 (position-tree remark, p. 107). For y = a^k b^k a^k b^k the pruned trie has more than k^2 nodes, under the position-tree reading of the drawn-on record (eps plus every factor whose longest proper prefix occurs at least twice).
- H8 (Thm. 2.4.9 realisation, pp. 131-132). A transition matrix managed as a sparse table without initialisation (the two-array certificate technique) gives the same automaton and O(1) per edge operation; checked by equality with the list implementation and by counting array reads and writes.

R1. Oracles are independent of the code under test: T(y) from the factor set, S(y) from the drawn-on `idx.py` compaction or a fresh compaction of T(y), A(y) by Moore minimisation of T(y) (not by the drawn-on online construction). One disagreement refutes the implementation or the statement; it is reported, never silently patched. If the literal code needs a change to run, the change is stated with the line it alters.
R2. Ranges: all words up to renaming of letters over 1-4 letters, binary to length at least 14, ternary at least 9, quaternary at least 7, extended as budget allows. A finite range is computational evidence, not proof.
R3. Costs are counted exactly by instrumenting the loops named in the proofs; no timing is used as evidence.
R4. Budget: about three hours wall clock in this session, single-core Python 3 standard library.

## Run notes (appended after measurement; the frozen section above is unchanged)

1. Files: `algos.py` (the nine procedures, line-numbered against the manuscript; counters only), `oracles.py` (factor set, forks, compact nodes, Moore minimisation of T(y); no on-line construction), `check.py` (H1-H6, H8 and per-length maxima), `check_figures.py` (H-fig), `costs.py` (exact maxima of the counted loops and the potentials of Thm. 2.2.7), `clone_tests.py` (H6 follow-up), `position_tree.py` (H7), `mutate.sh` (mutation test). Python 3 standard library only. Total CPU under ten minutes.
2. No line of the printed code had to be changed for it to run. Two implementation choices are not fixed by the text and are stated here: `Target(p, a)` in the compact tree scans the labels of adj[p] for one beginning with a (p. 112); "parent of fork" (SuffixTree line 7) is kept as a parent array updated on every edge insertion. The Boolean-solidity variant (pp. 130-131) is run alongside L in the same pass, with the edges copied by Clone lines 3-4 counted among "the other created edges" (non-solid).
3. Figure 2.3's suffix links are dashed arrows that the text extraction drops; they were read from a 110-dpi render of PostScript page 118 (manuscript p. 106): 1 → 0, 2 → 7, 7 → 0, 14 → 7.
4. Figure 2.15 test bug (ours): the first run compared the cumulative case-1 count of the whole construction (3) with 1; corrected to the count of the last extension. Recorded because the first output said FAIL.
5. Mutation test (`runs/mutation.txt`): making every edge solid in Extension line 10, dropping SuffixTree line 10 (ℓ ← ℓ − 1), dropping SlowFind-bis line 8, marking every redirected edge solid in Clone, and shifting the lower label of a FastFind split each make `check.py 2 7` fail (tags H4, H3, H2-undefined/H2-coverage, H5, and a label assertion). The checks are not vacuous.

## Results

Ranges (R2): all words up to renaming over at most 1, 2, 3, 4 letters to lengths 40, 15, 10, 8 for the full oracle checks (`runs/check_k*.txt`, 51 349 words); counters only to lengths 18, 12, 10 (`runs/costs_k*.txt`). Computational evidence, not proof.

| H | verdict |
|---|---|
| H1 | SuffixTrie builds T(y) everywhere; SlowFind steps + grafted states = n(n+1)/2 for every word, exactly as the proof of Prop. 2.1.1 counts. |
| H2 | SuffixTrie-bis builds T(y) everywhere; every defined sℓ is the suffix link; sℓ is defined **exactly** on the initial state, the forks and their nonempty ancestors (never more, never less), sharpening the text's "computed only for". Inner-loop executions ≤ Card Q everywhere. Total operations / Card Q is maximal on aⁿ, (4n − 3)/(n + 1) < 4. |
| H3 | SuffixTree builds S(y) everywhere, with correct outputs and label pairs naming occurrences; sℓ[t] is always defined at line 11; at the end at most one nonempty fork lacks a link. Prop. 2.2.3 holds. The potentials of the proof of Thm. 2.2.7 hold on every run: FastFind stage positions never decrease and strictly increase inside a call; SlowFindC positions strictly increase. Exact maxima (binary to 18, ternary to 12, quaternary to 10, identical where they overlap): SlowFindC letter comparisons n − 1 (aⁿ only); SlowFindC edge steps n − 2 (n ≥ 4, many attainers); FastFind calls n − 2 (n ≥ 3); FastFind stages n − 2 for 3 ≤ n ≤ 7 and **2n − 9 for 8 ≤ n ≤ 18**, attained only by a b a^{n−2}; FastFind + SlowFindC stages 2n − 6 for n ≥ 6. |
| H4 | SuffixAutomaton builds A(y) (isomorphic, with terminals, to the Moore quotient of T(y)), L = lg and f = f_y, everywhere. |
| H5 | The Boolean-solidity variant agrees with the L test on every edge after every Extension, everywhere. |
| H6 | First-loop potential: strictly increasing inside a call and non-decreasing across calls, as the proof says. **Clone-loop potential: strictly increasing inside each call but not across calls**: the first test of a call can repeat the last position of the previous call (first witness abbbb: positions 3 and 3; 83 882 equalities in the binary range to 15). The consequence the strict reading would give (at most n − 1 defined tests) fails from n = 16 (aabababbababbabb: 17 tests). Non-decreasing across calls holds on every word checked (computational evidence; an argument for consecutive extensions is in the record). Under it the O(\|y\|) conclusion stands with the repaired count: at most (n − 1) + (number of clones) ≤ 2n − 3 defined tests. Exact maxima: first-loop iterations 2n − 1 (aⁿ⁻¹b); clones (= case-3 extensions) n − 2 for n ≥ 3 (ab^{n−1} only); both loops together 3n − 8 for binary n ≥ 5 (ab^{n−2}a only) and 3n − 4 over three or more letters for n ≥ 4 (ab^{n−2}c only), the same as the edge maximum of Prop. 2.4.3; clone-loop iterations alone have no simple form (binary n = 3..18: 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 14, 16, 17, 19, 20, 22). |
| H7 | For a^k b^k a^k b^k the position tree has exactly k² + 4k + 1 nodes for k = 1..12, more than k² as stated. |
| H8 | The uninitialised sparse-table transition matrix agrees with the successor lists on every word; every operation does at most five array accesses (by construction). |
| H-fig | All 29 figure checks pass (`runs/check_figures.txt`): Figures 2.1-2.3, 2.6 (all seven label pairs), 2.8(a)-(b), 2.9(c)-(d), 2.13 (all ten suffix links and the terminal path), 2.14-2.17. Tries and trees are numbered in creation order, as hypothesised. **The automaton figures are not**: they number the spine by prefix length and prime the clones (5′ in Fig. 2.14 is the seventh state created, 5′′ in Fig. 2.17 the twelfth), so the primed-label clause of the rule applied. |

Printed defect: the clone-loop sentence of the proof of Thm. 2.4.8 (p. 131), read as a strict increase across calls; repaired as above. No defect was found in any printed algorithm or in Props. 2.1.1-2.1.2, 2.2.3, Lemma 2.2.4, Thms. 2.2.7, 2.4.7-2.4.9, or the figures.

## Not done (next steps, unclaimed)

- A proof of the exact maxima (2n − 9 FastFind stages, 3n − 4 and 3n − 8 Extension iterations, n − 2 clones); only n − 2 clones follows directly from Prop. 2.4.1.
- The compact suffix automaton construction is described on pp. 132-134 without code; no executable check of an on-line A_C(y) construction.
- Section 2.8.2 (pp. 149-150, Props. 2.8.2-2.8.3, conjugate search) remains uncited by any record; with p. 154 it is all that separates the appcw-2 surface row (updated here to 51 of 54 pages) from complete.
