# Periodic structures in words (Lothaire III, ch. 8)

Investigation `factorisation-and-periodicity--appcw8-periodic-structures`, mechanism `appcw8-periodic-structures`. Opened 2026-12-07 under the 7 December campaign leads (docs/campaigns/2026-12-07.md, lead 3). Surface row `appcw-8`: 2 of 44 manuscript pages cited before this investigation.

## Frozen before reading (2026-12-07T21:20Z)

**Question.** Which constructions, laws with hypotheses and algorithms of chapter 8 of `appcw` (repetitions, maximal repetitions, square counts, longest extension functions, s- and Lempel-Ziv factorisations, gapped repeats, local periods, K-repetitions and K-runs) can be recorded as locally intelligible library records with standing, and which finite statements admit exhaustive executable checks?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825; decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34; both re-verified locally 2026-12-07 after a plain-HTTP download). Chapter 8 is manuscript pp. 399-442, PostScript ordinals 411-454 (sources/navigation.tsv). Converted locally with Ghostscript `pdfwrite` and `pdftotext -layout`; the working copy and extracted text are not committed. Printed (2005) locators unknown throughout.

**Range and completeness rule.** Read every page 399-442 (sec. 8.0-8.9). A numbered item (proposition, theorem, lemma, corollary, example; algorithms named in small capitals are counted separately) counts as covered when a record cites it with its manuscript page and either paraphrases it with hypotheses or says explicitly that it is a pointer only. The census is taken from the text during the read and written below before any record.

**Accuracy rule.** Paraphrase only; no transcription (pseudocode is described, not copied). Every assertion carries one standing: source-stated (page and item), independently-proved (argument written here), computational-evidence (script and output committed), or unknown. A finite check never upgrades a general statement beyond computational-evidence. A disagreement between a printed statement and brute force is recorded as a candidate erratum against the manuscript only after the implementation of the printed form has been re-read against the page.

**Executable witnesses.** Brute-force definitions (periods, maximal repetitions, squares, factorisations, local periods, Hamming repetitions) written from the definitions on pp. 400-401, 410-411, 421-422 and 428, independent of the chapter's algorithms; each algorithm or formula compared with them over all words of a range fixed in the script before running (binary at least to n = 14, ternary to n = 9 where cost allows; Fibonacci words f_0..f_20 or more).

**Budget.** About four hours of wall time, no single computation over 10 minutes. Stop on budget with an exact handoff of uncovered items.

## Item census (taken during the read, 2026-12-07, before any record was written)

All of pp. 399-442 read (text layer; no formula needed a render beyond those noted under results). There are no Problems; sec. 8.9 is Notes. Numbered items with manuscript page:

- Sec. 8.1 (6): Proposition 8.1.1 (400-401); unnumbered worked example of maximal repetitions in 1011010110110 (401); Theorem 8.1.2 Fine and Wilf (401); Lemma 8.1.3 (401, proof sketched as a case analysis); Corollary 8.1.4 (401); Proposition 8.1.5 (402).
- Sec. 8.2 (8): Theorem 8.2.1 (402); Lemma 8.2.2 three squares (402); Lemma 8.2.3 (i)-(iv) (403, (iii) and (iv) pointer only); Theorem 8.2.4 (403-404); unnumbered v$v$v remark (404-405); Theorem 8.2.5 (405, proof 405-407); Lemma 8.2.6 (405-407); Theorem 8.2.7 (407, proof not given); Theorem 8.2.8 (407).
- Sec. 8.3 (3 + 1 algorithm): LP_v definition and the example v = 101101011011 (408); the two-case argument (408-409) and algorithm Longest-Prefix-Extension (410); LP_{v|w}, LS_v, LS_{w|v} (409-410); s-factorisation and Lempel-Ziv factorisation in two variants each, with the example w = 1100101010000 (410-411).
- Sec. 8.4 (3 + 2 algorithms): Theorem 8.4.1 (412); Right-Repetitions (413); Theorem 8.4.2 (413); algorithm Maximal-Repetitions with the type 1 / type 2 split (413-415); Theorem 8.4.3 (416); unnumbered counting of k-powers d_k(i) by two counter arrays (416).
- Sec. 8.5 (2): quasi-square definition (416); Lemma 8.5.1 (417); Theorem 8.5.2 (418).
- Sec. 8.6 (3): delta-repeat definition and the split (a)-(d) (418); Lemma 8.6.1 (419); Lemma 8.6.2 (420); Theorem 8.6.3 (421); unnumbered fixed gap word variant GR_v (421).
- Sec. 8.7 (5 + 1 algorithm): centred squares, internal/external, MLP_w (421-422); Theorem 8.7.1 CFT (422, pointer); Lemma 8.7.2 (424); Theorem 8.7.3 (425); Right-Local-Squares (426); Lemma 8.7.4 (427); Theorem 8.7.5 (427).
- Sec. 8.8 (8 + 4 algorithms): Hamming K-square, K-repetition, K-run definitions and three examples (428); Example 8.8.1 (429); Lemma 8.8.2 (430) and the (000100)^n example; Theorem 8.8.3 (431); Mismatch-Right-Repetitions (431); Lemma 8.8.4 (432); Lemma 8.8.5 (432); Process-Block (433); Theorem 8.8.6 (433); K-Repetitions (434); Mismatch-Right-Subruns (435); Runs-Third-Stage (438); Theorem 8.8.7 (439); Corollary 8.8.8 (439).
- Sec. 8.9 Notes (439-442): attributions; the Crochemore-Rytter strengthening |y|+|z| <= |x| of Lemma 8.2.2 and the log_phi bound; Fraenkel-Simpson square counts in Fibonacci words; distinct squares <= 2n; sum of exponents in f_n ~ C F_n with 1.922 <= C <= 1.926; three squares minimal for infinite binary words.

Total: 38 numbered or explicitly labelled items (6 + 8 + 3 + 3 + 2 + 3 + 5 + 8), 8 named algorithms, Notes.

Records planned: maximal repetitions (runs) as a structure with the counting laws (Fibonacci exact count, square bounds); the longest extension / frontier construction (Theorem 8.4.1, Main's bound, Maximal-Repetitions, d_k counting); local periods (centred squares, the minimality-pruning lemma, external squares); Hamming K-repetitions and K-runs. Quasi-squares and gapped repeats as part of the frontier construction record.

## Results (2026-12-07)

Scripts and outputs: `words.py` (brute-force definitions), `c1_combinatorics.py`/`c1.out` (secs. 8.1-8.2 and Notes), `c2_algorithms.py`/`c2.out` (secs. 8.3-8.4), `c3_local.py`/`c3.out` (secs. 8.5, 8.7), `c4_approximate.py`/`c4.out` (sec. 8.8). The first runs of c1 and c4 are kept unchanged as `c1.run1.out` and `c4.run1.out`: c1's first run measured composed repetitions by the part's own least period (an error in the check, corrected to the repetition's period, after which c(n) matches) and crashed on an index range; c4's first run tested Lemma 8.8.4 only without a unique last letter and did not yet classify Theorem 8.8.3's surplus outputs by whether they touch an end of the word. Every FAIL line in c2.out, c3.out and c4.out is a printed form compared with brute force, next to the repaired form, which passes; c1.out has no FAIL. Findings in `findings.tsv`.

Renders (110 dpi, working copy not committed) were used to confirm the printed text at pp. 415 (Maximal-Repetitions), 416 (d_k recurrence), 431 (Theorem 8.8.3, Mismatch-Right-Repetitions) and 435 (Mismatch-Right-Subruns).

- Secs. 8.1-8.2: every finite statement checks, including the worked example, Proposition 8.1.1, Lemma 8.1.3, the three-squares lemma and its Notes strengthening, Lemma 8.2.3 (i)-(iv), Theorem 8.2.4's bound, Theorem 8.2.5 with its initial values and c(n), and the Notes' Fibonacci square counts (distinct squares only from n = 5).
- Sec. 8.3: Longest-Prefix-Extension as printed is correct on 241 486 words; all four factorisation examples reproduce.
- Sec. 8.4: Theorems 8.4.1 and 8.4.2 check (8.4.1's "period p" is not the least period); the Maximal-Repetitions pseudocode has two defects against its own prose, and the d_k recurrence is off by one; both repaired.
- Sec. 8.5: Lemma 8.5.1 checks exactly on 1 118 480 pairs.
- Sec. 8.7: CFT (both forms), MLP <= p(w), both-external squares; Lemma 8.7.2 needs its symmetric clause; Lemma 8.7.4's procedure computes RS as defined.
- Sec. 8.8: all examples, Example 8.8.1 and Lemma 8.8.2 check; Theorem 8.8.3's end position and the pseudocode's line 9 are wrong, repaired; Lemma 8.8.4 needs a unique last letter.

Coverage against the census: all 38 items are cited by page in the five records. Items with finite executable checks: 8.1.1, the p. 401 example, 8.1.3, 8.1.4 (through 8.1.3), 8.1.5; 8.2.1 (prefix bound), 8.2.2, 8.2.3, 8.2.4, the v$v$v remark, 8.2.5, 8.2.6; LP example and algorithm, the factorisation example; 8.4.1, 8.4.2, Maximal-Repetitions (as an output equality), d_k counting; 8.5.1; 8.7.1, 8.7.2, 8.7.4; the p. 428 examples, 8.8.1, 8.8.2, 8.8.3, 8.8.4. Not executed (pointer level): 8.1.2 (Fine-Wilf, recorded elsewhere), 8.2.7, 8.2.8 (maxima tabulated only), 8.4.3 (time bound), 8.5.2, 8.6.1, 8.6.2, 8.6.3, 8.7.3, 8.7.5 (end to end), 8.8.5, 8.8.6, 8.8.7, 8.8.8, and the algorithms Right-Local-Squares, Process-Block, K-Repetitions, Mismatch-Right-Subruns, Runs-Third-Stage.

Exact handoff (not done within budget): the index arithmetic of Lemmas 8.6.1-8.6.2 and the delta-repeat algorithm against brute force; Right-Local-Squares end to end against MLP; K-Repetitions and K-runs end to end; whether the 2005 printing corrects p. 415, p. 416 and p. 431; a pinned copy of Bannai et al. 2017 to replace the cited-only runs-theorem paragraph.
