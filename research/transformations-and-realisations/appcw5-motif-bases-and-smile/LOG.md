# appcw ch. 5 remainder: spacers, Smile, Pratt, maximality, tiling bases, covering sets

Investigation `transformations-and-realisations--appcw5-motif-bases-and-smile`, mechanism `appcw5-spacers-smile-maximality-bases`. Draws on `research/transformations-and-realisations/appcw5-network-expressions/` (master 9eff962), whose LOG hands off exactly this range. Append-only.

## Frozen before any code ran (2026-12-07, about 23:20Z)

**Question.** Do the parts of Lothaire III ch. 5 that the first record set left unrecorded (sec. 5.3 spacers, Mitra-dyad, Smile, Pratt, pp. 240-244; sec. 5.4.1 maximality and bases, pp. 244-245; sec. 5.5.2 minimal covering set, p. 248) admit located library records, and do their finite claims hold under exhaustive checking?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825; decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34; both re-verified 2026-12-07 after a plain-HTTP download). Manuscript pp. 240-250 are PostScript ordinals 252-262 (chapter 5 starts at PS 239 = ms p. 227, sources/navigation.tsv). Working copy via Ghostscript `pdfwrite` (PS pages 251-262) and `pdftotext -layout`; neither is committed. Printed (2005) locators unknown throughout.

**Range and completeness rule.** Read every page 240-250 (pp. 249-250 are the chapter notes, read for attribution only). Units: the definitions of network expression with spacers and its exact, d-approximate and constrained-spacer occurrences (p. 241); Mitra-dyad (p. 241); Smile's pseudo-code, two versions and stated complexities (pp. 242-243); meta-differences and interval extensions (p. 243); Pratt's spacer constraints (pp. 243-244); maximality (p. 244); basis and tiling-motif claims (a)-(d) and the worked example (p. 245); minimal covering set (p. 248). A unit is covered when a record or findings row cites it with page and either paraphrases it with hypotheses or says why it is only pointed at.

**Accuracy rule.** As in the drawn-on LOG: paraphrase only; every assertion carries one standing (source-stated with page, independently-proved with the argument here, computational-evidence with committed script and output, or unknown); a finite check never upgrades a general claim; rendered pages are re-read before a discrepancy is asserted.

**Executable witnesses (frozen).**
- S1 `spacers.py`: occurrence of X = X1[min,max]X2 (and p = 3) from the p. 241 definition by brute force over all factorisations, against a two-stage Smile first-version search (occurrences of X1, then companions starting min..max after each end), on all words over {a,b} of length <= 10, k in {1,2}, d in {0,1}, gaps 0 <= min <= max <= 3, quorum q in {1,2,3}. Two quorum readings are frozen in advance because the source does not fix one for a single word: (Q-start) distinct start positions of the whole occurrence; (Q-tuple) distinct position tuples. The test is whether Smile's pruning (keep only X1 meeting the quorum) loses any solution under each reading.
- S2 `tiling.py`: d = 0, quorum 2, motifs in A(A ∪ •)*A. Maximal motif read as: equal to the meet (letterwise agreement, • elsewhere, trimmed) of its own occurrence list, i.e. no extension or specialisation keeps the same occurrences (p. 244's informal definition). Tiling motifs computed from the definition of the cited Pisanti-Crochemore-Grossi-Sagot paper as recorded below, checked against (b) fewer than n motifs and at most 2n total occurrences, and (c) reversal symmetry, on all words over {a,b} of length <= 14 and over {a,b,c} of length <= 9. The p. 245 example is recomputed, and words within one substitution or one indel of the printed word are searched for one whose basis is the printed one.

**Budget.** About two and a half hours of wall time; no single computation over 10 minutes. Stop on budget with an exact handoff.

## Secondary source used for definitions (pinned 2026-12-07)

p. 244 defines maximality only informally and p. 245 states the tiling-basis properties without definitions; the chapter notes (p. 250) attribute tiling motifs to Pisanti, Crochemore, Grossi and Sagot 2003. A free author copy of that conference paper ("A basis of tiling motifs for generating repeated patterns and its complexity for higher quorum", MFCS 2003) is on HAL: https://hal.science/hal-00620116v1/file/tiling.pdf, sha256 9f06b26026624191288fb4ec5b6573be924136a0f02ea6d69caef7218bfc0f62, 373416 bytes, retrieved 2026-12-07 over HTTPS. Used for Definitions 1-5, Lemmas 2-5, Theorem 2 and Corollary 1, cited by the paper's own numbering and printed page (pp. 4-8 of the HAL file). Not committed, not transcribed. The 2005 journal version (IEEE/ACM TCBB 2(1):40-50) has no free copy found; it is not used.

## Reading (2026-12-07, 23:20-23:35Z)

Read in full: manuscript pp. 240-250 (PS 252-262), and pp. 1-9 of the HAL paper. Census of units of the range, before records:

| p. | unit | kind |
|---|---|---|
| 240-241 | 5.3.1 network expression with spacers; exact, d-approximate and constrained-spacer occurrence; notations X1[min,max]X2..., X1*...*Xp | definitions |
| 241-242 | Mitra-dyad: p = 2 only, node per (factor, gap) pair, then Mitra-graph | algorithm (no pseudo-code) |
| 242 | Smile pseudo-code (p = 2), node-occurrences in the suffix tree, levels min..max below an X1 node | algorithm |
| 242-243 | Smile versions 1 and 2 (jump down and restart from the root on a temporarily modified tree T'); time and space bounds | algorithm, complexity |
| 243 | meta-differences (at least p - D of the parts occur, in order); interval extension X1[m1 +- e1]X2... | definitions |
| 243-244 | Pratt: four spacer constraints; queue-based, Speller-like | algorithm (described) |
| 244 | maximality (informal), d = 0 | definition |
| 245 | basis, tiling motifs, properties (a)-(d), worked example ATATACTATCAT | definitions, claims, example |
| 247-248 | 5.5.1 edit distance for each algorithm | open problem |
| 248 | 5.5.2 minimal covering set (informal, three conditions, threshold t) | open problem |
| 249-250 | notes: attributions | pointers |

## Arguments written here (independently-proved)

**M1 (maximality as a fixed point).** Write meet(L) for the pattern obtained by aligning s at every position of L, keeping a letter in a column where all aligned copies are inside s and agree, '.' elsewhere, and trimming '.' at both ends (columns left of the alignment point included). Claim: x is maximal in the sense of Definition 2 of the paper iff meet(L_x) = x with offset 0. (If.) Let y be a motif in which x occurs at offset l, with L_y + l = L_x. Every solid letter of y is common to all occurrences of y, hence to all copies of s aligned at L_x shifted by -l; so y is at most as specific as meet(L_x) shifted, which is x; together with x occurring in y, y = x. (Only if.) meet(L_x) is at least as specific as x (x occurs in every aligned copy) and occurs at every position of L_x, and nowhere else since x occurs wherever it does; so L_meet + offset = L_x, and maximality forces meet(L_x) = x at offset 0. The code's maximality test is this fixed point; the paper's examples (COMMITTEE, FABCXFADCYZEADCEADC, ATATATATA) are reproduced by it (tiling.out, self-test lines).

**M2 (the displacement remark of the paper, p. 6).** If y is maximal and L_y + d is a subset of L_x, then x occurs at offset d in y (so d >= 0). Every solid letter of x at offset j is the common letter of s at all positions l + d + j, l in L_y, so it is in meet(L_y) = y at column d + j; a column outside y's span would let y be extended, contradicting M1. Checked: 0 violations on all binary words of length <= 9.

**M3 (tiling as a covering test).** x is tiled iff the union of all L_y + d that are subsets of L_x, over maximal y different from x and all integers d, equals L_x: any tiling family consists of such sets, and conversely the family of all of them is a tiling family when its union is L_x. The code tests exactly this.

## Results

Ran `python3 -I spacers.py 10 5 > spacers.out` (1 min 58 s) and `python3 -I tiling.py 14 9 > tiling.out` (8 min 52 s). The rendered text of pp. 242 and 245 was re-read before the discrepancies below were written.

- S1: under the frozen quorum readings Smile (read on positions) disagrees with each natural single-word count: whole-occurrence starts (misses 20622, adds 15180 of 181512 instances), tuples (misses 30560), and last-part starts (misses 6862). It agrees exactly with the prefix-quorum condition, and with the word-count reading for sets of words (0 of 45384), as the argument in library/constructions/constrained-spacer-expressions.md shows. The p = 3 line of spacers.out lists only nonzero disagreement counts, so Q-prefix has 0 there.
- S2: the self-tests reproduce every worked example of the cited paper. Over all 62289 words in range, there are no exceptions to Lemma 2, Theorem 2, size < n, total occurrences < 2n, inclusion in the irredundant basis, reversal symmetry or Corollary 1. M2 has 0 violations on binary words of length <= 9.
- p. 245 example: printed basis motifs occur once each. Actual basis {A....C, ATA...T, TA..AT, TAT..T}. No one-edit neighbour over ACGT and no word of length 12-13 over ACT has the printed basis. Defect recorded, intended word unknown.
- An earlier draft of tiling.py computed the meet only from the alignment point rightwards. That missed left extensions and produced false maximal motifs, which the offset-consequence check exposed (11188 violations). It was fixed before any recorded run. Only the corrected outputs are committed.

## Coverage of the range

Every census unit above is cited in library/constructions/constrained-spacer-expressions.md (pp. 240-244, 248) or library/structures/tiling-motif-basis.md (pp. 244-245, 250). The open problem of p. 247-248 (edit distance per algorithm) is cited by findings only. With the earlier records this brings the chapter to 24 of 24 manuscript pages cited.

## Not done (next steps, unclaimed)

- Locate the 2005 journal example (TCBB 2(1)) if a free copy appears, to recover the intended word of p. 245.
- Smile version 2's tree surgery (T') has no executable check. Neither do the stated complexities.
- Higher quorum: the paper's Theorem 1 family s_k (Theta(n^2) irredundant motifs) and its exponential lower bound for q >= 3 are not checked.
