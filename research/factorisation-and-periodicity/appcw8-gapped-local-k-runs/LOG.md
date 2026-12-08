# Investigation log: gapped repeats, local squares and K-runs end to end (Lothaire III, ch. 8, secs. 8.5-8.8)

Investigation `factorisation-and-periodicity--appcw8-gapped-local-k-runs` (mechanism `appcw8-secs-8-6-8-8-algorithms-end-to-end`). Append-only. Opened 2026-12-08T02:45Z by a scheduled take-one with a preference for factorisation and periodicity. Draws on `research/factorisation-and-periodicity/appcw8-periodic-structures` (master 7b8312c), whose exact handoff names this range: "the index arithmetic of Lemmas 8.6.1-8.6.2 and the delta-repeat algorithm against brute force; Right-Local-Squares end to end against MLP; K-Repetitions and K-runs end to end". `words.py` is copied unchanged from that investigation (brute-force definitions); everything else here is new.

## Why this range

The `appcw-8` surface row cites sec. 8.6 (pp. 418-421), Right-Local-Squares (p. 426) and the K-repetition/K-run algorithms (pp. 432-439) at pointer level only, and lists 8.5.2, 8.6.1-8.6.3, 8.7.3, 8.7.5, 8.8.5-8.8.8 as not executed. `frontier.py evidence` for "delta-repeat", "8.6.3", "Runs-Third-Stage" finds nothing else.

## Source pin

- `appcw-ms` (sources/representations.tsv): `mainappcow.ps.gz` sha256 `a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825`, re-downloaded over plain HTTP and hash-matched 2026-12-08; decompressed sha256 `6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34` (matches). PostScript ordinals 426-454 rendered with Ghostscript `pdfwrite`, text by `pdftotext -layout`; neither committed. Manuscript page = ordinal − 12 (navigation.tsv row `appcw-8`).
- Range read in full: pp. 416-439 (sec. 8.5 to the end of sec. 8.8), and the Notes p. 439-442 for attributions only.

## Bounded question

Do the gapped-repeat case analysis and index arithmetic of sec. 8.6 (the split (a)-(d), Lemmas 8.6.1-8.6.2, the GR'' copying argument, Theorem 8.6.3 and the GR_v variant), the divide-and-conquer quasi-square algorithm of Theorem 8.5.2, Right-Local-Squares and the whole local-period algorithm of Theorems 8.7.3/8.7.5, and the K-repetition and K-run algorithms of sec. 8.8 (Lemma 8.8.5, Process-Block, K-Repetitions, Mismatch-Right-Subruns, the three K-run stages, Theorems 8.8.6-8.8.7, Corollary 8.8.8) compute exactly the sets the chapter defines? Which printed forms are defective, with smallest witnesses and checked repairs?

## Conventions frozen before any run (2026-12-08T02:55Z)

- Words are 1-based as in the manuscript. A factor occurrence is an interval [s..e].
- δ-repeat (p. 418): occurrence w[s..s+2p+δ−1] with w[s..s+p−1] = w[s+p+δ..s+2p+δ−1], p ≥ 1. Encoded (s, p). GR = all of them. The copies are L = [s..s+p−1], R = [s+p+δ..s+2p+δ−1], the gap G = [s+p..s+p+δ−1].
- LZ factorisation: the one of words.py (`lz_factorisation`, overlapping copies allowed; p. 411), b_0 = 0, b_i = |f_1…f_i|. The source assumes a_n unique: every word tested in sec. 8.6 is u# with # fresh.
- "Interval X contains the frontier between f_i and f_{i+1}" is ambiguous in the text. Two readings are frozen and both are run: **F2** (both letters): X ∋ b_i and X ∋ b_i + 1; **F1** (the letter before): X ∋ b_i. The reading under which the printed bounds of (a)-(d) hold is reported; neither is assumed to be the author's.
- Quasi-squares (p. 416): u, v of equal length n; (ℓ, p) with 1 ≤ ℓ, ℓ+2p−1 ≤ n and u[ℓ..ℓ+p−1] = v[ℓ+p..ℓ+2p−1].
- Local periods (pp. 421-422): MLP_w(i), 1 ≤ i ≤ n−1, the least p such that a square of period p is centred at i under conditions (i)-(ii) (letters outside w free); internal iff i−p ≥ 0 and i+p ≤ n.
- K-repetition / K-run of period p (p. 428): as in c4_approximate.py of the draws-on investigation (maximal occurrences; 2p ≤ length). The source excludes words with fewer than K mismatches at the period from K-repetition statements (p. 429), so for each p with h(w[1..n−p], w[p+1..n]) < K the K-repetition set for that p is excluded from comparisons (as in the draws-on check of Theorem 8.8.3). Theorem 8.8.3 is used with its repaired end ℓ + p + LP^(k)(p+1) and LS^(K−k) (finding of the draws-on investigation); the printed forms are not re-tested.
- p_0 = 1 (smallest period allowed; the source says p_0 is pragmatic, p. 432).

## Hypotheses and decision rules (frozen before any run)

- G0 (calibration) brute-force GR against a second brute force (scan of all (s,p)); quasi-square brute force against the definition with u = v (must equal square occurrences). A mismatch stops the run.
- G1 the case split of sec. 8.6 under F1 and F2: GR' ∪ GR'' = GR disjointly; GR'_i are disjoint; (a)-(d) partition each GR'_i; the printed bounds hold: (a) p ≤ ℓ_{i+1}−1−δ; (b) p ≤ ℓ_i + ℓ_{i+1} − 2 and the right copy starts strictly after b_{i−1}+1; (c) right copy inside w[b_i+2..b_i+ℓ_{i+1}−1], p ≤ ℓ_{i+1}−2; (d) right copy inside f_{i+1}[2..m_i−1], p ≤ m_i − 2. Every failure gets the smallest witness, and the bound is re-measured (the exact maximum) under the reading.
- G2 Lemma 8.6.1: for every i with ℓ_{i+1} > δ+1 and every p ∈ [1..ℓ_{i+1}−1−δ], (8.6.1) ⇔ GR^lrt_i has a repeat with copy length p, and the starts of those repeats are exactly the interval (8.6.2) (with t_i, LP-hat and LS-hat as printed on p. 419).
- G3 Lemma 8.6.2: the forward map (start in w ↦ j in w′, w′′) and the printed inverse (left copy w[b_i−δ−m_i+j+3..], right copy as printed) are checked; GR^mid_i ↔ QS(w′, w′′) is a bijection.
- G4 Theorem 8.5.2's divide and conquer (Lemma 8.5.1 for QS^lm, its mirror for QS^rm, recursion on halves, n padded where odd as stated nowhere: odd n handled by splitting at ⌊n/2⌋, reported) returns exactly QS(u, v).
- G5 Theorem 8.6.3 end to end: GR' by (a) Lemma 8.6.1, (b) and (c) by longest-extension constructions written here (the source says only "appropriate longest extension functions"), (d) by G4 on w′, w′′; GR'' by copying from the LZ reference ("the method of the second stage of Maximal-Repetitions"); the union equals GR. GR_v (sec. 8.6.2) by filtering families: equals brute force.
- G6 Right-Local-Squares (p. 426) run literally (with the t_i of line 6 and the restriction of line 13), inside the full local-period algorithm of Theorem 8.7.5 (copy from the non-overlapping left copy, Right-Local-Squares and its mirror, then RS of Lemma 8.7.4 and p(w) for both-external): equals brute-force MLP. The minimality-check count per period is recorded against the bound 3(p−q) (p ≥ 2q: 2(p−q)) of p. 424-425.
- G7 Lemma 8.8.5 bound on all K-repetitions touching the head of B_{i−1} and not that of B_i (u#, K = 1, 2). K-Repetitions (p. 434) three stages end to end, Process-Block literal, third stage by copying from the LZ reference: equals the brute-force set of maximal K-repetitions. Recursion depth of Process-Block against ⌈log₂ K⌉ (p. 433).
- G8 Mismatch-Right-Subruns (p. 435) against brute-force K-squares touching ℓ with the right root right of ℓ (end positions in [ℓ+p..ℓ+2p]); K-runs assembled as maximal unions of consecutive K-squares (end positions) equal brute-force maximal K-runs; Corollary 8.8.8 (K-squares from K-runs) exact. Runs-Third-Stage is implemented only if budget remains; otherwise handed off.
- Ranges: binary u of length ≤ 11 and ternary ≤ 7 (then u#), δ ∈ {1, 2, 3, 4}; K ∈ {1, 2}; Fibonacci prefixes to length 200 for G5, G6. Every printed form found to fail is compared with brute force next to a repaired form; a disagreement counts as a candidate erratum only after re-reading the page.
- Standing: every result is computational evidence over these ranges unless a proof is written here; no second reader.

## Budget

About three hours of wall time, no single computation over 10 minutes; stop with an exact handoff of what is not done.

### Amendment before any run (2026-12-08T03:05Z)

Reading the printed interval (8.6.2) against the definitions before coding shows it admits left copies that end at b_i or start at b_i + 1, which neither F1 nor F2 does. Two further readings of "X contains the frontier after b" are therefore added to G1-G3 before any run: **F0** (the letter after): X ∋ b + 1; **FT** (touches): X ∋ b or X ∋ b + 1. All four readings are run and reported; the decision rules are otherwise unchanged. Case (d) is printed as "the right copy contains neither frontier", which literally also includes case (a) repeats; it is run both literally ((d) as printed) and as the text's next sentence intends (neither copy contains frontier i, so the frontier lies in the gap), and the overlap is reported.

## Results (2026-12-08)

Scripts and outputs, in run order: `g1_gapped.py`/`g1.out` (G0-G5, secs. 8.5-8.6), `g1b_repair.py`/`g1b.out` (repairs after g1), `g2_local.py`/`g2.out` (G6), `g2b_sensitivity.py`/`g2b.out` and `g2c_far_clause.py`/`g2c.out` (sensitivity of G6, added after g2, not frozen rules), `g3_krep.py`/`g3.out` (G7-G8), `g3b_subrun_variants.py`/`g3b.out` (which change in the subrun repair is needed). Every script ran in under 20 s. g3_krep.py was edited before its kept output: the first run's Process-Block discarded every output starting at the first position of a block, including in the first block where position 0 is no head (an error in the check, not in the source); the fixed rule discards only outputs touching an actual processed head. That first run's output was not kept; its counts are superseded by g3.out. Findings in `findings.tsv`. Page renders (110 dpi, not committed) confirmed the printed text of p. 420 (Lemma 8.6.2's proof) and p. 435 (Mismatch-Right-Subruns lines 9-11).

- **Readings (G1-G3).** Of the four frozen readings of "contains the frontier", only FT (the copy touches it: contains b_i or b_i + 1) makes all printed statements of sec. 8.6 hold: every bound of cases (a)-(d), Lemma 8.6.1's iff and its exact start interval (8.6.2) on 29 450 (i, p), and the forward map of Lemma 8.6.2. F1, F0 and F2 each fail several bounds and Lemma 8.6.1; F2 and F0 also break the GR'' copying argument. The reading is a clarification, not a defect: Theorem 8.4.1's "containing a position" and sec. 8.8's explicit "touch" point the same way.
- **Lemma 8.6.2 (G3).** Two printed defects, both repaired: the inverse map omits + p in the right copy's position (render-checked; smallest 010001#, delta = 3), and the window w' starts before position 1 near the start of the word (1992 (w, delta, i) in range; smallest 001010#, delta = 4), repaired by padding with a fresh letter. With both repairs GR^mid_i is exactly the image of QS(w', w'') and the whole Theorem 8.6.3 pipeline returns GR.
- **Theorem 8.5.2 (G4)** and **GR_v (G5)** are exact as described.
- **Local periods (G6).** Right-Local-Squares as printed, inside the full algorithm, is exact on 62 284 words and Fibonacci prefixes to 300. The mirrored clause of Lemma 8.7.2 (needed for the lemma itself, per the draws-on investigation) is not needed in line 13, whose square s_q is the leftmost of its run. The exhaustive range turned out insensitive to the far clause of line 13 (g2b): dropping it changes nothing on binary words up to 16, but does on a random word of length 54 and on the Fibonacci prefix of length 300, which g2.out covers. Removing the caps of lines 7-8 changes no output (they matter for time only). The per-period check counts exceed the stated bounds by one (closed intervals), harmlessly.
- **K-repetitions (G7).** Lemma 8.8.5 holds with slack. K-Repetitions as printed misses exactly the repetitions touching the last position n (no stage covers the last block's head); repaired by one extra first-stage step. Process-Block needs an unstated discarding rule, and its depth is ceil(log2(K+2)), not ceil(log2 K).
- **K-runs (G8).** Mismatch-Right-Subruns as printed (render-checked) has both slips of Mismatch-Right-Repetitions; both changes are needed. The head-plus-copy decomposition behind the three K-run stages, the run assembly and Corollary 8.8.8 are exact.

Coverage of the census items of the draws-on investigation that it left at pointer level: 8.5.2, 8.6.1, 8.6.2, 8.6.3, the GR_v variant, Right-Local-Squares, 8.7.3, 8.7.5, 8.8.5, Process-Block, K-Repetitions, 8.8.6 (correctness, not time), Mismatch-Right-Subruns, 8.8.7 (what the stages produce, not the printed third stage), 8.8.8 now have executable checks. Still not executed: Runs-Third-Stage's list mechanics (lines 1-40, p. 438) and every running-time claim (8.4.3, 8.5.2, 8.6.3, 8.7.3, 8.7.5, 8.8.6, 8.8.7 as time bounds).

## Exact handoff

- Implement Runs-Third-Stage literally (S[i], A[p], islast, isempty, left_s(p)/right_s(p) lists, backward copying) on top of explored-interval lists from stages 1-2 restricted as on p. 436, and compare with brute-force K-runs; the source says backward copying and a non-overlapping copy are needed for correctness, which is testable by mutation.
- Operation counts against the stated time bounds (e.g. total minimality checks / n, Process-Block work / (nK log K)).
- Whether the 2005 printing corrects p. 420 (Lemma 8.6.2) and p. 434-435 (K-Repetitions' last block, Mismatch-Right-Subruns): unknown, not consulted.
