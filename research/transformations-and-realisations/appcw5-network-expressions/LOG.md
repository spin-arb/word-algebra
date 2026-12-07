# appcw ch. 5: inference of network expressions

Investigation `transformations-and-realisations--appcw5-network-expressions`, mechanism `appcw5-star-expression-inference`. Append-only.

## Frozen before reading the range (2026-12-07, before any code ran)

**Question.** Which constructions, hypotheses and transferable arguments of Lothaire III ch. 5 (inference of network expressions) can be recorded as locally intelligible records with standing, and which finite statements in it admit executable witnesses against a brute-force enumeration taken directly from the definitions?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, re-verified locally 2026-12-07 before use). Chapter 5 is manuscript pp. 227-250, PostScript ordinals 239-262 (sources/navigation.tsv). Converted locally with Ghostscript `ps2pdf`-equivalent `gs -sDEVICE=pdfwrite` and `pdftotext -layout`; neither the conversion nor any extracted text is committed. Printed (2005) locators are unknown throughout.

**Range and completeness rule.** Read every page 227-250. This chapter has no numbered propositions; its units are named models, problem statements, algorithms (with or without pseudo-code) and worked examples. The census of these units is taken during the read and listed below before records are written. A unit counts as covered when a record or a findings row cites it with its manuscript page and either paraphrases it with hypotheses or says why it is only pointed at (e.g. the source itself omits the algorithm's details).

**Accuracy rule.** Paraphrase only, no transcription. Every assertion carries one standing: source-stated (page and unit), independently-proved (argument written here), computational-evidence (script and output committed), or unknown. A finite check never upgrades a general statement beyond computational-evidence. Where the printed text and a computation disagree, both are recorded with the page; the rendered manuscript page is re-read before a discrepancy is asserted.

**Executable witnesses.** One script, `netexpr.py`, standard library only. (a) Brute-force star-model inference: enumerate every candidate word of length k over the alphabet and count positions with Hamming distance <= d, directly from the definition on p. 229-230. (b) The Speller occurrence-extension recursion of p. 236, implemented on positions (the Mitra-count reading of p. 237), compared with (a) on every word over {a,b} of length <= 10 and over {a,b,c} of length <= 7, all k <= 4, d <= 2, q <= 4; also the multi-word (common-to-a-set) variant on all pairs and triples of short words. (c) The worked examples on pp. 231 and 233, at every explicitly stated d. (d) Footprinter's table recursion (p. 238) against brute-force minimisation over all internal labellings and leaf factors on small trees. (e) The tiling-motif example on p. 245: occurrences and the overlap claim.

**Budget.** About three hours of wall time; no single computation over 10 minutes. Stop on budget with an exact handoff of uncovered units.

## Census of units (taken during the read, before records)

| p. | unit | kind |
|---|---|---|
| 227-228 | network expression; simple/flexible/structured; union restricted to letters | definitions |
| 228-229 | star expression in P(A)^+, don't care, exact occurrence | definitions |
| 229 | edit transcript, global alignment, cost function, Hamming and edit distance, d-occurrence | definitions |
| 230 | expression inference problem (repeated in a word; common to a set of words), quorum | problem statements |
| 230 | Closest substring problem | problem statement |
| 231 | Steiner string; counterexample ACAA / AAAC in AAAAAACAC, d = 1, q = 4 | worked example |
| 231 | Substring parsimony problem | problem statement |
| 231-232 | uniform property; Weeder prefix constraint | variant definitions |
| 232 | clique model; N-partite graph with 2d threshold; (d,q)-clique; clique problem | definitions, problem |
| 232-233 | Poivre relation R and its extension R_k | definition |
| 233 | clique solutions without star counterpart: ACAC, AGAG, ATAT (and TCTG) | worked example |
| 233-234 | other models (surprise, relative entropy) | pointed at only by the source |
| 234 | suffix tree and generalised suffix tree properties 1-5 | recalled definitions |
| 235-236 | Speller recursion, InitializeSpeller and Speller pseudo-code, complexity, V_H bound | algorithm |
| 236-237 | Speller for a set of words: bit arrays, l'(x) | algorithm variant |
| 237 | Mitra-count | algorithm (described as Speller on positions) |
| 237-238 | Footprinter table recursion | algorithm |
| 238 | substring parsimony with losses | pointed at |
| 238-239 | Winnower spurious-edge elimination, extendable clique, C(N-2, c-2) count | algorithm sketched; source omits details |
| 239-240 | Mitra-graph edge condition and lexicographic update | algorithm sketched |
| 240-241 | network expression with spacers; exact, d-approximate, constrained spacers; notation | definitions |
| 241-242 | Mitra-dyad | algorithm sketched |
| 242-243 | Smile, two versions; complexity | algorithm |
| 243 | meta-differences; restricted intervals | definitions |
| 243-244 | Pratt constraints | pointed at |
| 244-245 | maximal expression; basis; tiling motifs; example ATATACTATCAT | definitions, worked example |
| 245-246 | tandem arrays: prefix model, wagon, train (P1)-(P2), consensus model (P3) | definitions |
| 246-247 | Satellite: wagon DAG, bipartite graph G_x, final nodes | algorithm |
| 247-248 | open problems: edit distance; minimal covering set | open problems |
| 249-250 | notes (bibliography, complexities attributed to the literature) | notes |

## Attempt 1: witnesses and records (2026-12-07)

Ran `python3 -I netexpr.py > netexpr.out` (about 3 minutes) and `python3 -I tiling_meets.py > tiling_meets.out`. Rendered manuscript pp. 231, 233, 235 and 245 were re-read as images before any discrepancy was recorded.

Results (details in findings.tsv):

- Repaired Speller recursion: 0 disagreements with brute force on 233388 single-word instances and 3473907 set instances. The printed line 8 (p. 236) and the printed occ_x (p. 235) each disagree; shortest witnesses recorded.
- p. 231 Steiner example: occurrences confirmed; the side remark "AAAA is not itself a solution" is false (5 occurrences).
- p. 233 clique example: the clique at threshold 2 has no star centre at distance 1; the four-word claims hold at star distance 2 only.
- Star-to-clique inclusion: proved; 0 violations on 11694 expressions.
- Footprinter: 0 disagreements on 240 instances.
- p. 245 tiling example: the three printed basis motifs occur once each in the printed word.

Records written: library/constructions/star-expression-occurrence-extension.md, library/laws/star-and-clique-models.md, library/constructions/substring-parsimony-table.md.

Coverage against the census: covered in records, pp. 227-240, 247 and 249 (problem statements, star and clique models, Speller and its set variant, Mitra-count, Footprinter, Winnower and Mitra-graph as pointers, edit distance as open). Covered in findings only: p. 245 example. Not covered (handoff): spacers and their notation (pp. 240-241), Mitra-dyad and both versions of Smile (pp. 241-243), meta-differences and restricted intervals (p. 243), Pratt constraints (pp. 243-244), maximality and bases (pp. 244-245) beyond the example, tandem arrays and Satellite (pp. 245-247), minimal covering set (p. 248). Next justified step: Satellite's wagon/train graphs (pp. 246-247) admit the same brute-force cross-check against the (P1)-(P3) definitions, and Smile's first version is Speller restricted to the min..max window after each X1 occurrence.

## Attempt 2: Satellite (2026-12-07), the next step named above

Frozen before running: compare Satellite's two graph tests (p. 247) with exhaustive chain search over all wagons (i, j) under unit-cost edit distance, for all words over {a,b} of length <= 9, |x| <= 3, d <= 1, q in {2,3}, windows (1,2), (2,3), (k,k), (1,4); the consensus test only where |x| is in the window, as on p. 246. Both readings of "a path of length 2q" (vertices, edges) are tested, and the definition with and without (P2).

Ran `python3 -I satellite.py > satellite.out` (24 s) and `python3 satellite_repair.py > satellite_repair.out`. Rendered p. 247 re-read afterwards: it asserts that a node on a path of length 2q lies in a train satisfying (P1), (P2) and (P3).

- Wagon DAG test: 0 disagreements on 228928 instances.
- G_x: with the 2q-vertices reading it decides exactly (P1)+(P3); it misses (P2) on 3592 instances (shortest w = aa, x = aa, d = 1, q = 2, window [2,3]). The 2q-edges reading disagrees on 24354 instances.
- Repair (window-length wagon edges except the last): 0 disagreements on 188048 instances.

Record: library/constructions/tandem-array-train-tests.md. Coverage now adds pp. 245-246 to the records (18 of 24 pages). Remaining handoff: spacers and Smile (pp. 240-243), Pratt (pp. 243-244), maximality and bases beyond the example (pp. 244-245), minimal covering set (p. 248); a check of the 2005 printing and the cited tiling-motif paper.
