# Index operations and forbidden-word automata (appcw ch. 2, sections 2.6-2.7)

Investigation `transformations-and-realisations--appcw2-index-operations`, mechanism `appcw2-position-transducer-and-avoidance-automaton`. Draws on `research/transformations-and-realisations/appcw-index-structures/` at 9eff962 (its "Not done" list names section 2.6 and Exercise 2.7.3 as unclaimed next steps).

Source: appcw, representation `appcw-ms` (gzip sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34, both matching sources/representations.tsv; re-downloaded 2026-12-07T23:10Z), chapter 2, PostScript pages 113-168 converted with Ghostscript `pdfwrite` and `pdftotext -layout`. Manuscript pages only; printed locators unknown. Nothing is transcribed beyond identifiers and formula shapes.

## Question, hypotheses, budget (frozen 2026-12-07T23:15Z, before any computation)

Question: which index operations of section 2.6 (membership, first and last position, number of occurrences, number of factors, list of positions, the transducer of positions T(y)) and which regularity constructions of section 2.7 (longest repeated factor, marker, the trie of minimal forbidden words built by ForbiddenWords, Exercises 2.7.3 and 2.7.4) can be recorded with located hypotheses and independently checked executable witnesses?

Hypotheses to test (all source-stated unless marked):
- H1 (p. 138-139). pos_y(x) = |y| - lc_y(x) - |x| and last-pos_y(x) = |y| - sc_y(x) - |x|, with lc, sc the max and min right-context lengths.
- H2 (Prop. 2.6.2, pp. 139-140). The recurrences for LC, SC, NB (and CS, p. 140) on A(y) and on A_C(y) compute lc, sc, the number of occurrences and the number of factors beginning with the state's words.
- H3 (Prop. 2.6.3, pp. 140-141). Listing the occurrences of x by traversing A_C(y) (or S(y)) from end(x) costs O(k) edges, k = number of occurrences; on A(y) without shortcuts it does not (remark p. 141). Tested as: explored-edge count / k bounded on A_C, unbounded on A.
- H4 (Prop. 2.6.4, pp. 141-143, Figure 2.21). With edge outputs LC[p] - LC[q] - 1 and terminal outputs LC[p], the output of the path read by u is pos_y(u); at a terminal state, pos + output = |y| - |u|.
- H5 (pp. 143-144, Props. 2.7.1-2.7.2). A deepest fork of A(y) gives a longest factor occurring at least twice; a state closest to the initial state with fewer than k accepting paths gives a shortest marker.
- H6 (Prop. 2.7.3, pp. 144-146, Figure 2.22). ForbiddenWords, run on A(y) with its suffix link, produces a trie accepting exactly I(y).
- H7 (Problem 2.7.3, p. 153; solution ours). The words avoiding a finite set I form a regular language, accepted by the trie of I completed with failure transitions (an Aho-Corasick style construction) with the terminal-of-I states removed.
- H8 (Problem 2.7.4, p. 153; solution ours). Applying the H7 construction to the trie of I(y) yields an automaton accepting Fact(y); conjectured here, before computing, that after trimming it is the minimal automaton F(y).

Budget: about two hours wall clock in this session, single-core Python.

Frozen rules:
- R1 (located statements). Every library assertion names manuscript page and numbered item, or is marked as our own with standing; anything not located is `unknown`. Arguments are restated independently.
- R2 (brute-force oracle). Every operation is checked against a brute-force oracle computed from the explicit list of occurrences of every factor (and, for H7, from enumeration of all words up to a length bound), never from an automaton. One disagreement refutes the implementation or the statement; nothing is reported from an unresolved disagreement.
- R3 (ranges). All words up to renaming of letters, alphabet sizes 1-3 and lengths stated in each run file (at least 10 for binary). For H7, all sets I of up to 3 words of length at most 4 over {a, b}, compared on all words of length at most 9. A finite range is computational evidence, not proof.
- R4 (figures). Figures 2.21 and 2.22 are reproduced as stated in their captions; any mismatch is recorded as such.
- R5 (cost). For H3, the explored-edge count is measured exactly; "bounded" means max ratio over the range does not grow with n; we report the max per n.

## Reading (2026-12-07, 23:10-23:20Z)

Read in full: pp. 135-147 (sections 2.6 and 2.7, with Figures 2.21 and 2.22 and algorithm ForbiddenWords), problems pp. 152-153, notes p. 151. Pages identified by the running heads of the conversion. The structures and their sizes were taken from the drawn-on investigation's records, not re-derived.

## Results (2026-12-07, 23:20-23:45Z)

Implementation `ops.py` is written from the restated definitions; the oracle is the explicit occurrence list of every factor (`occurrences`) and the definition of I(y) (`minimal_forbidden`). Mutation test (before the large runs): changing the edge output to LC[p] - LC[q], dropping the terminal clause of the fork test, and dropping the suffix-link test of ForbiddenWords each made `check.py 2 6` fail (tags H4, H4-terminal, H5-repeat-fork, H6), so the checks are not vacuous.

- H1, H2: no disagreement anywhere (`runs/check_k1_N30.txt`, `check_k2_N16.txt` (65 519 words, all factors), `check_k3_N10.txt` (13 744 words, 570 053 factor queries), `check_k4_N8.txt`).
- H3: confirmed and sharpened. Explored edges on A_C(y) never exceed 2k - 2 (proof in the operator record; attained at every length 3-12 in the binary range, `check_listcost.py`). On A(y) the ratio grows: y = ab^{n-1}, x = a costs n - 1 edges for one occurrence.
- H4: confirmed, Figure 2.21 reproduced (`runs/check_figures.txt`).
- H5: confirmed for k = 2, 3, 4, for both the fork rule and the NB rule. Reading finding: the source's definition of a marker literally admits non-factors; the automaton method answers the factor reading; the readings differ on 15 975 (word, k) pairs in the binary range to 16 (summary lines of the run files).
- H6: confirmed, Figure 2.22 reproduced, including the removable states 3 and 4.
- H7: confirmed on 4525 sets (`runs/check_avoid.txt`); proof in the construction record.
- H8: the language part is proved (any factorial language equals the avoiders of its minimal forbidden words) and checked; the frozen conjecture that the trimmed automaton is F(y) held on every word of every run (state counts equal, Moore refinement merges nothing). It remains computational evidence: the general proof is open in the case of two trie prefixes that are not suffix-related.

No disagreement with any numbered statement of sections 2.6-2.7 was found.

## Not done (next steps, unclaimed)

- A proof (or located literature) for the minimality in H8.
- Problem 2.7.2 (longest factor with two non-overlapping occurrences) and Problem 2.7.1 (all factors with at least k occurrences): straightforward from NB plus first and last positions, not attempted.
- Section 2.8.2 (searching for conjugates, Prop. 2.8.3) has no executable check.
- The ch. 2 census row (appcw-2) would rise once the census heuristic is rerun; surface.tsv was not touched (not a declared path).
