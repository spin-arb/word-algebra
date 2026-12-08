# appcw2-conjugate-search: Lothaire III sec. 2.8.2-2.8.3 and the chapter's last pages

Claim `transformations-and-realisations--appcw2-conjugate-search`, session f8366e9500ff, opened 2026-12-08T13:32Z on master `940bb3e`.

## Source

appcw, representation `appcw-ms` (gzip sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825; decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34; both match sources/representations.tsv; downloaded 2026-12-08T13:35Z). PostScript pages 113-168 (manuscript pp. 101-155) converted with Ghostscript `pdfwrite` and `pdftotext -layout`; working copy only, not committed. Manuscript pages from the running heads; printed locators unknown. Nothing is transcribed beyond identifiers, formula shapes and short labels.

Correction of the surface row's description: on the manuscript the section numbered 2.8.2 is "Optimization of suffix links" (pp. 149-150, Prop. 2.8.2) and the conjugate search is sec. 2.8.3 (pp. 150-151, Prop. 2.8.3). The row and the earlier delta called both "sec. 2.8.2 (conjugate search)".

## Bounded question (frozen before reading the pages closely)

Record sec. 2.8.2 (the optimised suffix link f-hat and Prop. 2.8.2), sec. 2.8.3 (LCF, the distance d, the conjugate-search problem, the trie-of-conjugates baseline, Prop. 2.8.3 with the A(x^2) and x.w A^{-1} variants), the Section 2.8 problems (2.8.1, 2.8.2) and the Notes pp. 153-154, so that pp. 149-150 and 154 become cited; check each computable statement against brute force.

Hypotheses to test (H1-H9):

- H1 Next(p) is contained in Next(f[p]) for every state p of A(x) with f[p] defined (p. 150).
- H2 The two definitions of f-hat (by strict Next inclusion, by out-degree) agree (p. 150).
- H3 LengthsOfFactors with f-hat in place of f outputs the same lengths l_i as with f (implicit in p. 150).
- H4 Prop. 2.8.2: with f-hat, the number of executions of line 5 per letter is at most Card alph(x); measure the exact maximum, with f and with f-hat.
- H5 LCF(x, y) = max_i l_i; and d(x, y) = |x| + |y| - 2 LCF(x, y) (p. 150) is a metric on A* (the text calls it a distance; the triangle inequality is not argued there).
- H6 Prop. 2.8.3: the positions i with l_i >= |x| computed on A(x^2) are exactly the end positions of occurrences of conjugates of x in y; the same holds with x . w A^{-1}, w the primitive root of x, and with no shorter prefix of x^omega.
- H7 Size: the trie of conjugates of x can be quadratic in |x| (Problem 2.8.1: give a family), while A(x^2) has at most 4|x| - 1 states.
- H8 Problem 2.8.2: conjugate occurrences read off S(x x c y).
- H9 Problems 2.7.1-2.7.2 (factors occurring at least k times; longest factor with two non-overlapping occurrences) from A(y), if budget allows.

## Decision rules (frozen)

- Oracles come from definitions only: factor sets, end-position sets (right-equivalence classes) and explicit conjugate lists; never from the construction under test.
- A statement is "verified on range" only with 0 failures on every word in its declared range; one failure makes it a counterexample, recorded with the shortest witness.
- Ranges: x over all words up to letter renaming on 1-4 letters to lengths 10, 10, 7, 6; y over all words on the same alphabet plus one extra letter not in alph(x) to lengths 8, 8, 5, 4 (paired checks); single-word checks (H1, H2, H7, H9) to lengths 16, 11, 8, 7.
- Budget: one session, at most about 2 h of compute and writing.
- Finite checks are evidence, not proof. Short proofs written here are this record's own, with no second reader.

## Attempts and results (2026-12-08)

1. `conj.py` implements A(x) (on-line construction), checked against end-position classes from the factor set (H1, words to length 11); f-hat by both definitions; LengthsOfFactors line by line with a counter on line 5; oracles from factor sets and explicit conjugate lists.
2. First H3 run was single-process with per-pair automaton builds and was too slow for the frozen range; restructured to build each pattern's automata once and to run patterns in 4 processes. Same range, same oracles.
3. Results, all 0 failures: H1-H2 (3 883 words), H3/H5/H6 (1 538 patterns, 10 643 476 pairs), H5 metric (681 472 triples), H6 minimal prefix (3 879 words), H7b exact state count of A(xx) (3 875 words), H8 (300 385 pairs, reduced to |x|, |y| <= 6 because the suffix-tree simulation is quadratic; declared here before the run), H9 (3 878 words).
4. H4 table: with f-hat the maximum per-letter link moves were 2, 3, 4 for 1, 2, 3 letters (4 letters: 3, not reaching 5 within |y| <= 4); with f, |x| + 1 wherever |y| allowed it. Proof of the k + 1 bound written in the record.
5. H7 found the unasked law |A(xx)| <= 3|x| - 1 (m >= 2) in the measured maxima (5, 8, 11, ..., 47 for m = 2..16); H7b then tested the exact formula from the left-special description before the proof was written.
6. H8 first variant (mark suffixes from s <= m) never needed the marker c; a second variant marking every suffix starting in x x shows c's role, failing first at (aa, eae) without it.

Verdicts frozen as in findings.tsv. Library record: library/constructions/appcw2-conjugate-search.md. Pages 149, 150 and 154 are now cited; the appcw-2 row becomes 54 of 54.
