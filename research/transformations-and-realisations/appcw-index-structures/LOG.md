# Structures for indexes (appcw ch. 2)

Investigation `transformations-and-realisations--appcw-index-structures`, mechanism `appcw2-suffix-index-size-laws`. Source: appcw, representation `appcw-ms` (gzip sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825 and decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34, both matching sources/representations.tsv; re-downloaded 2026-12-07), chapter 2, manuscript pp. 101-154 (PostScript pages 113-167, per sources/navigation.tsv; ms p. 101 = PS p. 113 confirmed on the converted heading). Text via Ghostscript `pdfwrite` and `pdftotext -layout`. Manuscript page numbers only; printed locators unknown. No source text is transcribed here beyond identifiers and formula shapes.

## Question, hypotheses, budget (frozen 2026-12-07T09:10Z, before reading the body)

Question: which constructions of chapter 2 (suffix trie, compact suffix tree, right contexts and the congruence they define, suffix automaton, compact suffix automaton, index operations, forbidden words, pattern-matching machine) and which size and structure laws can be recorded as locally intelligible library records with hypotheses and standing; which finite statements admit executable witnesses?

Budget: about three hours wall clock in this session; single-core Python; exhaustive checks over all words up to a stated length per alphabet size.

Frozen rules:
- R1 (located statements). Every library assertion names manuscript page and numbered item; anything not located is `unknown`. Arguments are restated independently, not transcribed.
- R2 (independent implementations). Suffix automaton and compact structures are computed twice: (a) by definition (classes of the right-context equivalence, computed from the explicit set of end positions of every factor) and (b) by an independent on-line construction. Any disagreement on any word refutes an implementation until resolved; nothing is reported from an unresolved disagreement.
- R3 (finite verification of stated bounds). Each stated numerical bound (state, edge, node counts; extremal words when stated) is checked exhaustively over all words of length 1..N for alphabet sizes 1..4 with N stated in the run file. Reported as computational verification over that range, not proof. A single counterexample is recorded as such; extremal (tight) cases are reported with the words attaining them, and exhaustively-derived characterisations of attainers are recorded as observations unless the source states them.
- R4 (forbidden words). The count bound on minimal forbidden words (Prop. 2.7.4) is checked by direct enumeration of minimal forbidden words from the factor set, independent of the automaton-based algorithm.

## Reading (2026-12-07, 09:15-09:45Z)

Read in full: pp. 101-125 (sections 2.0-2.4.2), 132-134 (section 2.5), 137-138 (index operations, as specified), 144-148 (sections 2.7 and 2.8.1), 152-154 (problems and notes). Read by statement only: Theorems 2.4.7-2.4.9 (pp. 128, 131), Props. 2.6.1-2.6.4 (pp. 138-142), Props. 2.8.2-2.8.3 (pp. 150-151). The algorithm code on pp. 126-131 and 139-143 was not checked line by line. Page attribution uses the running heads of the conversion (`ch2-pages` helper, not committed).

## Results (2026-12-07, 09:30-10:05Z)

- R2: the two suffix-automaton constructions (end-position classes; on-line with cloning) are isomorphic on every word enumerated (16 901 normal forms in sweep.py). There are two routes each to the compact suffix tree (fork/terminal count; explicit trie compaction) and to the compact suffix automaton (compaction of A(y); right-context quotient of S(y)). They agree everywhere. All 18 checks against the chapter's worked figures pass (check_figures.py, runs/check_figures.txt): Figures 2.1, 2.4, 2.5, 2.10-2.13, 2.18-2.19 and 2.22, and the counts on p. 124.
- R3: no counterexample to Props. 2.2.1, 2.4.1, 2.4.3, 2.5.2, 2.5.3, Lemma 2.4.2, Cor. 2.4.6, the per-letter state increment, or Problem 2.3.1. Ranges: k = 1, 2, 3, 4 letters, all lengths up to 14, 13, 9, 8 (runs/sweep_k*_N*.txt). Extremal attainers are listed in the run files. Three boundary findings: (C1) the compact-tree node bound 2n of Prop. 2.2.1 is attained only at n = 1; the true maximum is 2n-1 for n >= 2, proved in the law record and computed. (C2) The "iff" of Prop. 2.4.1 fails at n = 2 (aa). (C3) The proof of Prop. 2.5.3 writes fc(a^n) = n-1; it is n. Bounds are unaffected except as stated.
- R4: Prop. 2.7.4 holds over the whole range. Direct enumeration of I(y) is independent of the automaton algorithm. The bound is attained only by unary words and at n = 2. The binary maximum is n for 4 <= n <= 13, against the bound 2n-1.
- Structural law found while explaining the lower-bound attainers: st(y) = (n+1) + #(left-special factors that are not prefixes). The argument is in the structure record. Checked on 31 685 words (check_ls.py, runs/check_ls.txt), together with the 2n-1 tree bound. As a consequence, every Fibonacci prefix up to length 2000 has st = n+1.
- Theorem 2.8.1: the matching-statistics walk matches brute force on 259 842 binary (x, y) pairs (|x| <= 6, |y| <= 10). Moves counted as edge moves plus suffix-link moves stay below 2|y|, with maximum 1.9|y| (check_lengths.py). Figure 2.23 is reproduced.
- Problem 2.2.2 and 2.3.2 values (de Bruijn, Fibonacci, factor-automaton maxima) and the position-tree remark of p. 107: runs/extras.txt, runs/extremal.txt. The position tree is read as eps plus every factor whose longest proper prefix occurs at least twice. This reading reproduces Figure 2.4 (9 nodes) and is stated as a reading.

## Not done (next steps, unclaimed)

- Section 2.6 (index operations, the position transducer, Prop. 2.6.4) has no executable check yet. A natural one: occurrence counts as numbers of terminal-reaching paths in A(y), checked against brute force.
- Exercises 2.2.5 (counting squares and cubes of primitive words via the suffix tree) and 2.7.3 (the automaton of words avoiding a finite set) connect to periodicity and avoidability records elsewhere in the library. Not attempted.
- The Sturmian consequence of the left-special law needs a located record of "left-special factors of a characteristic Sturmian word are its prefixes" (acow ch. 2). That would turn the conditional consequence into a law.
- A sharper general upper bound for Card I(y) when alpha >= 2 (the binary maximum observed is n): not attempted.
