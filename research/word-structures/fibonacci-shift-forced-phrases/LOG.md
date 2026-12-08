# Forced copy phrases of the Fibonacci shifts T^k f

Investigation `word-structures--fibonacci-shift-forced-phrases`, mechanism `fibonacci-shift-forced-phrase-bound`, session 5ce37dc02850, opened 2026-12-08T12:49Z, run 20261208T124645Z-51c970. Draws on `library/laws/sturmian-copy-factorisations.md` at 0c7c0e41 (Theorem 1, Lemma A, F2, F3, Conjecture 6 and Observation 7).

## Frozen before computing (2026-12-08T12:58Z)

**Question.** Conjecture 6 at the Fibonacci slope: does every shift T^k f have finitely many forced s-phrases, and does every forced phrase end by (phi^6 - 1)(k + 1) + 1? Prove what can be proved; otherwise sharpen the evidence and hand off exactly.

**Accuracy rule.** A step is "proved" only if every inequality and index range is written out and holds for every k in the stated range; any base case not covered by the general argument is checked by exhaustive computation from the definitions and named as such. Computation never upgrades a general claim; it can make a statement about a finite range of k exact only when a proved lemma rules out phrases beyond the computed prefix. Definitions are those of law.copy-and-factor-complexity through law.sturmian-copy-factorisations: the overlapping s-factorisation (longest prefix with an occurrence starting earlier; a fresh letter otherwise) and "forced" (every earlier occurrence overlaps the phrase).

**Method.** First observe the phrase starts of T^k f in the coordinates of f (position X of T^k f is position X + k of f), compared with the phrase boundaries B(m) = F_m - 2 of f itself; then prove a synchronisation lemma and a bound on the level where synchronisation must occur. Computation: the suffix-automaton factoriser `sam.c` of the second reading (cross-checked there against brute force), re-checked here against a separate quadratic brute force on small k, then all k < 20 000.

**Budget.** About 3 h wall time; no single computation over 10 minutes. Stop on budget with an exact handoff.

## Observation (2026-12-08T13:10Z)

Phrase starts of T^k f written in f-coordinates (`fac.py`-style exploration, not kept; reproduced by `check.py` P4) fall, after a short transient, exactly on f's own phrase boundaries B(m) = F_m - 2, with f's phrase lengths and copy distances. Worked examples, starts in f-coordinates with (length, copy distance):
- k = 7: 10 (4, 3), 14 (10, 5), 24 (16, 8), 40 (26, 13), 66 (76, 55), then 142 = B(12) and every B(n) after; forced: all five listed.
- k = 12: 24 (16, 8), 40 (26, 13), 66 (42, 21), 108 (123, 89), then 231 = B(13) onward; forced: all four listed.
Before synchronisation the starts are F_{m-1} + F_{m-4} - 2 (24 = 21 + 5 - 2, 40 = 34 + 8 - 2, 66 = 55 + 13 - 2, 108 = 89 + 21 - 2) with copy distance F_{m-3}: runs through F_{m-1}. The synchronising phrase starts in [k + F_{m-1}, B(m)] and copies at distance F_{m-1}.

## Results (2026-12-08T13:40Z)

**Proved (Theorem 8 in the law record).** Lemmas C (a phrase starting by B(m) ends by B(m+1), from Theorem 1's maximality), D (a phrase starting in the window W_m = [k + F_{m-1}, B(m)] ends exactly at B(m+1)), E (after that, every phrase is f's own and unforced), F (a run of period F_{m-3} through F_{m-1}), P' (least periods of prefixes of f) and P (the prefix of length F_n - 1 recurs before F_{n+1} only at F_n). The main step: if F_{m-3} >= k + 2, some phrase starts in W_m or W_{m+1}; the phrase covering B(m) either starts at F_{m-1} - 1, impossible by Lemma P and the alternation of last letters, or at F_{m-1} + j with 0 <= j < k, where Lemma F carries it into W_{m+1}. So every T^k f has finitely many forced phrases, all ending by F_{M+1} - 2 - k < (phi^6 - 1)(k + 1) + 1 for k >= 1. This proves Observation 7's sharpened form for every shift.

**Checked** (`check.py` -> `check.out`, about 2 min 15 s): P1 Lemma A, P', P and the alternation on the frozen small ranges, 0 failures; P2 `sam.c` against a quadratic brute force on T^k f, k < 300, prefix 1500, 0 mismatches; P3 all k < 20 000, prefix 400 000: last forced end = F_{M+1} - 2 - k for all 19 998 shifts with forced phrases, only k = 0, 1 without, bound never exceeded; P4 k < 2000: first window at level exactly M (k >= 2; k = 1 synchronises at level 6 and k = 0 is f), sync phrase ends at B(M+1), only unforced f-phrases after; P5 a.f has one forced phrase (x = 3, length 4), b.f none, prefix 300 000.

A first P4 run flagged k = 1 (sync at level 6 < M = 8): the theorem gives only an upper bound on the level, and k = 1 has no forced phrase; the exact-level comparison was restricted to k >= 2. No other change.

**Not proved.** Exactness (Conjecture 9: the bound F_{M+1} - 2 - k is attained for every k >= 2, so every such shift has a forced phrase) needs the lower bound: no window is reached before M and the synchronising phrase is forced. The examples point to a chain of phrases [F_{m-1} + F_{m-4} - 2, F_m + F_{m-3} - 2) inside the Lemma F runs; the missing piece is an upper bound on those phrases (no source beyond the run), which needs occurrences of non-prefix factors, not only Lemma P. Conjecture 6 for other intercepts (a.f, b.f are not shifts) and other slopes is untouched.

Walnut (automatic-sequence decision procedure) was cloned but building it was refused in this environment, as for earlier investigations; the proof here is by hand.
