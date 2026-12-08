# Synthesis across the records merged on the night of 7-8 December 2026

Investigation `explore--synthesis-561b16`, mechanism `synthesis:cross-record-2026-12-07-08`, entered alongside a hold on the recurring `synthesise` claim. Routine: swarm run 20261208T034223Z-561b16, "take one with preference for synthesis". Base: origin/master b1dc934.

## Scope read (frozen before checking)

The 37 deltas added to frontier/deltas/ between 9eff9622~1 and b1dc934 (PRs #75-#115, merged 2026-12-07 21:51Z to 2026-12-08 03:40Z), and, where a relation was pursued, the library records and investigation logs they cite (listed per relation below). This is the first synthesis pass in this repository; nothing earlier is re-administered.

## Question

Which relations connect records that were written independently tonight, such that one record's open item, hypothesis or observed threshold is settled, explained or sharpened by another's? Which of those admit a finite executable check?

## Frozen rules

- A relation is recorded only if it composes at least two records written by different investigations, and its argument is written out. Pure re-statements are not recorded.
- Standing for each relation is one of: proved here (argument written, from premises whose standing is stated), computational evidence (exhaustive over a stated finite range), conjecture, or observation. A premise that is recalled rather than located is labelled `recalled` and never cited to a page.
- A finite check is frozen (range, oracle, pass criterion) in this log before it runs. A failure is kept and reported, not re-run under changed rules.
- Budget: about two hours of wall clock; three executable relations at most; any further connections are recorded as observations with their evidence pointers.
- No transcription of copyrighted text; locators are the citing records' own.

## Planned checks (frozen 2026-12-08 ~04:05Z)

- **R1 (evacuation and recoils).** Premise from library/operators/coplactic-operations.md (Problem 5.5.1(3)/(4)): maj and comaj are equidistributed on STab(lambda) "rests on the recalled fact that evacuation sends recoil sets D to m - D". Construction: evacuation built from the jeu de taquin of library/laws/plactic-schur-littlewood-richardson.md (delete the entry 1, slide the hole outwards, relabel). Check: for every standard tableau with m <= 10 cells, (a) evac is an involution, (b) shape-preserving, (c) Rec(evac t) = { m - i : i in Rec(t) }, and (d) for every word w over {1..4} of length <= 8, Q(w#) = evac Q(w) where w# is the reverse-complement (w#_i = n + 1 - w_{m+1-i}). Pass: zero failures. Recoil convention as in the record: i is a recoil of t iff i+1 lies in a strictly higher row (French convention, rows counted upwards) - equivalently i in Des(w) iff i in Rec(Q(w)), which (e) checks directly as calibration.
- **R2 (Duval extensions settle acow Problem 8.2.13 with room to spare).** Premises: library/laws/acow8-left-local-period-theorem.md (Problem 8.2.13 stated as open, checked binary n <= 12) and library/laws/ehrenfeucht-silberger-extremal-lengths.md (Duval extension bound |v| <= |u| - 2, source-stated from Holub-Nowotka; maximum extensions exist exactly from |u| = 6 in range). Claim: Problem 8.2.13 is a corollary, and already holds for length 2n - 1 (period n), and the length-2n - 2 version fails exactly when n >= 6. Check: binary, every word u of length n <= 11 that is unbordered, extended to length 2n - 2 and 2n - 1 under the hypothesis "every unbordered factor has length <= n", by depth-first search with pruning. Pass: at 2n - 1 every survivor has period n (n <= 11); at 2n - 2 a survivor with period > n exists iff n >= 6.
- **R3 (Fibonacci attainment at central-word lengths).** Premise: library/structures/binoids-infinite-word-monoids.md, Prop. 1.3.14 sharpness observed on the Fibonacci word for n = 1, 2, 4, 7, 12 only (n <= 12). Conjecture to test: for a Sturmian word, a factor of length 2n - 1 all of whose length-n factors are conservative (not right special) exists iff n - 1 is the length of a bispecial factor. Check: Fibonacci (n <= 200), and the characteristic Sturmian words of slopes with continued fractions [0;2,1,1,...], [0;1,2,1,2,...], [0;3,3,3,...], [0;1,1,2,3,1,4,...] (n <= 120), using prefixes long enough that the factor sets of length <= 2n+1 are saturated (check: the count of distinct length-k factors equals k + 1 for every k used). Pass: the two sets agree on every n tested. A disagreement refutes the conjecture as stated and is recorded.

## Results (appended after the runs, 2026-12-08 ~04:20Z)

- R1: pass. r1_evac.out: 13 231 standard tableaux (m <= 10), 87 380 words; zero failures in (a)-(e). The word "evacuation" was searched in a working pdftotext copy of acow-ms (hash verified against the pin; copy not committed): no occurrence.
- R2: pass on the frozen range n <= 11. Run then extended to n <= 16 (beyond the frozen range, stated here): still zero failures, and the length-2n-2 counts 1, 1, 4, 6, 10, 17, 31, 42, 72, 117, 179 equal the maximum-extension counts of library/laws/ehrenfeucht-silberger-extremal-lengths.md (3).
- R3: pass on all five slopes; saturation held at every length used. A proof for all Sturmian words was then written (in the derivation record), from the factor-graph structure.
- mutants.py: three mutants (evac without label reversal; Duval hypothesis weakened to n + 1; bispecial offset shifted) all caught.
- One harness slip before the first R3 run: the continued-fraction helper had dead code from a draft; rewritten before any output was produced, so no result was affected.
