# Lothaire II ch. 1, sections 1.5-1.6: symbolic dynamics and unavoidable sets

Investigation `word-structures--acow1-finite-infinite-words` (session 608db8600172), entered 2026-12-07 under campaign lead 2 (docs/campaigns/2026-12-07.md: the thin chapters of Lothaire II; acow-1 stood at 5%). Source: acow, representation `acow-ms` (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, matching sources/representations.tsv; downloaded 2026-12-07 over plain HTTP; title page dated May 30, 2001). Manuscript page = PostScript ordinal - 10. Text via Ghostscript `pdfwrite` + `pdftotext -layout`; manuscript pp. 28, 29, 33, 34, 35 were read on 110 dpi renders because the text layer drops superscripts and stars. Neither conversion is committed. Manuscript page numbers only; printed locators unknown. No source text is transcribed beyond identifiers, set names and formula shapes.

## Range and question (frozen before any computation)

Range: manuscript pp. 23-39: sec. 1.5 (symbolic dynamical systems: 1.5.1 definitions, 1.5.2 recurrence and minimality, 1.5.3 entropy), sec. 1.6 (unavoidable sets: 1.6.1 definitions and elementary properties, 1.6.2 the structure theorem), the problems that belong to these sections, and the chapter Notes (pp. 38-39). Sections 1.1-1.4 (pp. 1-22) are outside this pass, apart from the two results 1.5/1.6 invoke (Prop. 1.4.4, 1.4.7), which are cited, not recorded.

Question: which constructions and results of this range are reusable beyond it, and are the finite or computable statements correct as printed?

Completeness rule: every numbered item in the range (Proposition, Theorem, Example, and the problems attached to the range) gets a row in `findings.tsv` with manuscript page, standing and evidence, or an explicit `not-recorded` with a reason. Accuracy rule: a statement is `verified (finite)` only for the exact finite instance(s) checked; general statements checked on a finite family are `computational-evidence` for that family, never proof. A disagreement with the printed text is recorded as a located defect only if the shortest counterexample is exhibited and re-checked by a second, independent decider.

Deciders, fixed now:
- D-AC (ground truth for unavoidability of a finite X): the trie/Aho-Corasick automaton of X with a state terminal when any suffix of its label is in X; X is unavoidable iff the subgraph on non-terminal states is acyclic (equivalently, iff finitely many words avoid X; Prop. 1.6.3). Longest avoiding word = longest path, computed exactly.
- D-G: the graph of Prop. 1.6.7 implemented literally (vertices the prefixes of X; edge p -> s when s is the longest suffix of pa in the prefix set; X unavoidable iff every cycle meets X).
- D-D: breadth-first search over derivations (cases (i), (ii) of p. 31-32) from X to {eps} (Prop. 1.6.11).
- D-P: Prop. 1.6.6 periodic criterion, all primitive periods up to length k^n + n (n the maximal length in X).

Families: all subsets of binary words of length <= 3 (2^15 sets including eps), and all n-subsets for n = 2 (lengths <= 7), n = 3 (lengths <= 5), n = 4 (lengths <= 4, plus lengths <= 5 if within budget). Ternary checks only where the text states a k >= 3 claim.

Budget: 2 hours of wall-clock work for code and runs, 20 CPU-minutes per family. A family that does not finish is recorded as not run.

## Run notes (appended; the frozen rule above is unchanged)

1. D-D as frozen (breadth-first search over all derivations) is exact but slow; it ran on the whole length <= 3 family (`check_deciders.out`). For the 16 Example 1.6.17 sets it stalled, so those use `d_greedy`: follow any elementary derivation. That is exact, because every elementary derivation lowers total length and preserves S_X (Prop. 1.6.10), and the proof of Prop. 1.6.11 gives a step from any unavoidable set other than {eps}. D-P as frozen (periods up to k^n + n) is infeasible at n = 5 (2^37 candidates). For those sets it was capped at period 14 and serves as corroboration, not certification.
2. The families were enlarged within budget: n = 2 to length <= 8, n = 3 to length <= 6, n = 4 to length <= 5 for the printed list and length <= 6 for the repaired list, Problem 1.5.5(1) to length <= 6.
3. acow-errata (sha256 6c43cd6e..., matching sources/representations.tsv) was read for chapter 1. Its only entry, "page 35, line -10", amends the last sentence of the proof of Prop. 1.6.7. Nothing on Example 1.5.16 or Example 1.6.17.

## Results

See `findings.tsv`. Three located defects: Prop. 1.6.7 is false as stated (shortest counterexample {a, bb, baa}); Example 1.6.17's F_4 is incomplete: 16 minimal unavoidable sets are missed at length <= 5. It is repaired by {aa, b*, (ab)*, babb}, its reversal and their exchanges, with a proof that their sections are unavoidable, and the repair is exact at length <= 6. A first candidate with ababa in place of (ab)* failed at length 6 (`check_ex1617_gap_first_candidate.out`); it is kept as evidence; and Example 1.5.16 misdescribes P and Q, with the conclusion unaffected. The rest of the range agrees with the text wherever it was checked. Records: library/constructions/unavoidable-set-deciders.md, library/laws/unavoidable-set-structure.md, library/laws/sofic-subshift-entropy.md.

Coverage under the rule of research/explore/surface-page-denominators/LOG.md: pp. 23-35 and 37-39 are now cited as read (16 pages). Together with pp. 3 and 11, already cited by library/laws/return-boundary-prefix-thresholds.md, that makes 18 of 39. Not read in this pass: pp. 1-22 (secs. 1.1-1.4, except pp. 3 and 11) and p. 36 (problems on secs. 1.2-1.3).
