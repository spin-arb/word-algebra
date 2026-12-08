claim: transformations-and-realisations--appcw2-conjugate-search
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/appcw2-conjugate-search/ (LOG.md, findings.tsv, conj.py, runs/)

**What was asked:** A preference take in transformations and realisations (run 20261208T133013Z-98ca0d). The least-covered row of the programme was appcw-2 at 94%: pp. 149-150 (read by statement only) and p. 154 were uncited, and the earlier delta named the conjugate search as the chapter's last open part.
**What I found:** The manuscript numbers the suffix-link optimisation 2.8.2 and the conjugate search 2.8.3. All of the chapter's computable claims there hold on finite exhaustive ranges, and several sharpen. The optimised link f-hat bounds the per-letter delay by Card alph(x) + 1 link moves, against |x| + 1 with f; the bound is proved and reached for one to three letters. The distance |x| + |y| - 2 LCF(x, y), which the source gives without argument, is a metric: the triangle inequality comes from overlapping two common factors inside the middle word. Prop. 2.8.3's automaton A(xx) has exactly 2|x| + 1 states plus the circular left-special factors of x that are not prefixes of xx. That gives at most 3|x| + 1 - Card alph(x) states, a bound attained in every case checked. x . w A^{-1} is the shortest sufficient text. The exercises are solved: a^h b^h has a trie of conjugates with 3h^2 + h + 1 nodes (Problem 2.8.1). On S(xxcy), the marker c is needed only if every suffix starting in xx is marked; without it (aa, eae) gives a false hit (Problem 2.8.2). Problems 2.7.1-2.7.2 each take one pass over the suffix-link tree of A(y).
**What changed:** library/constructions/appcw2-conjugate-search.md; the investigation record; the surface row appcw-2 (54 of 54 pages).
**Validation:** Oracles come from factor sets, end-position sets and explicit conjugate lists. Checks: 10 643 476 pattern/text pairs, 681 472 metric triples, 300 385 suffix-tree pairs and about 3 900 single words, with 0 failures.
**What's next:** The exact maximum of Theorem 2.8.1's move count (< 2|y|, observed 1.9|y|) is still unproved. A closed form for the largest trie of conjugates is open.
**Caveats:** Finite ranges. Manuscript pages only. The proofs and exercise solutions are this record's own. No second reader.
**Incidents:** none
**Utility:** 2 | closes ch. 2's coverage and adds three short proved laws (delay constant, metric, |A(xx)|)
