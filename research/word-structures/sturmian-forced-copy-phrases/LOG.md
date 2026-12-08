# Forced copy phrases of Sturmian words

Investigation `word-structures--sturmian-forced-copy-phrases` (across `factorisation-and-periodicity`), mechanism `copy:sturmian-forced-s-factors`, session 5fc2440fd9f4, opened 2026-12-08T06:58Z, run 20261208T065051Z-ab2bff. Draws on `research/word-structures/copy-and-factor-complexity` at 466adcfe (definitions of the s-factorisation with and without copy overlap, "forced" phrase, periodicity charge T5), whose record left open "whether Sturmian words ever have forced s-factors" and "an exact formula for z_s^no on Sturmian prefixes".

## Frozen before computing (2026-12-08T07:05Z)

**Question.** (Q1) Which phrases of the s-factorisation (Crochemore factorisation, overlapping copies) of a characteristic (standard) Sturmian word are forced, i.e. have no earlier non-overlapping copy, in terms of the directive sequence (d_1, d_2, ...)? (Q2) What is the s-factorisation without copy overlap of the same word, and hence the exact difference z_s^no - z_s on its prefixes? (Q3) Do Sturmian words that are not characteristic behave differently, in particular do Fibonacci-slope Sturmian words (all partial quotients 1) ever have forced phrases?

**Hypotheses and conventions.** Binary alphabet {a, b}. Standard sequence in the convention of the Berstel-Savelli slides: s_{-1} = b, s_0 = a, s_n = s_{n-1}^{d_n} s_{n-2}, d_n >= 1; the characteristic word c = lim s_n starts with a^{d_1} b. Every characteristic Sturmian word is of this form up to exchanging a and b. x~ is the reversal of x. Factorisation definitions exactly as in library/laws/copy-and-factor-complexity.md (appcw manuscript pp. 410-411); "c-factorisation" in the literature is the overlapping s-factorisation.

**Sources.** Freely available copies only, fetched 2026-12-08, not committed:
- J. Berstel, A. Savelli, slides "Crochemore factorization of infinite words" (talk on MFCS 2006 paper, LNCS 4162, pp. 157-166), https://lonati.di.unimi.it/miurvarese06/talks/savelli.pdf, sha256 ddc64adfe258177607849841b1394e062be4c1d0dcc3d1e3d2332e18efdad244. States c(s) = (a, a^{d_1-1}, b, a^{d_1} s~_1^{d_2-1}, s~_2^{d_3}, s~_3^{d_4}, ...). The paper itself (Springer, paywalled) is not read.
- M. Mohammad-Noori, N. Ghareghani, P. Sharifani, "On z-factorization and c-factorization of standard episturmian words", arXiv:1011.5971v1, sha256 8e33e52173b20eefbcb8f37e95cfb3928b7be3d44c3792154b9aa9480a18611e; Theorem 5 (z-factorisation), Remark 1 and Remark 3 (c-factorisation, recovering Berstel-Savelli Theorem 1 "from a point on"; Remark 1 is stated "by slight modification" of a proof, not proved in full).

**Accuracy rule.** Paraphrase only. Standings: literature-stated (with locator), independently-proved (argument in the record), computational-evidence (script and output committed), conjecture, unknown. A finite check never upgrades a general statement. Where my proof uses the Berstel-Savelli factorisation, the result is conditional on that literature statement and says so.

**Executable witnesses and frozen ranges.** `sfc.py` implements from the definitions alone (binary search on copy length with bounded `find`; cross-checked against a quadratic brute force on short words): the standard words, both s-factorisations, forcedness. Non-characteristic Sturmian words are taken as shifts T^k c of characteristic words, which are Sturmian with the same slope and another intercept (acow ch. 2).
- V1 Berstel-Savelli factorisation: every directive prefix (d_1..d_6) in {1..5}^6 followed by tails of 1s and of 2s, prefix length 20 000 (or the end of the first 12 phrases if shorter); complete phrases only (the last, truncated phrase excluded).
- V2 forced phrases are exactly the predicted ones (Q1), same range.
- V3 the non-overlapping factorisation equals the predicted refinement (Q2), same range, complete phrases only.
- V4 Fibonacci-slope and other slopes with nonzero intercept: all shifts T^k c, 0 <= k < 2000, of the Fibonacci word and of three other characteristic words, prefix length 5000; record which have forced phrases and the forced count.

**Budget.** About 2.5 hours wall time; no single computation over 10 minutes. Stop on budget with an exact handoff.

## Results (2026-12-08T08:05Z)

`sfc.py` (about 2 min): X0 the binary-search s-factorisation equals a quadratic brute force on 16 542 cases (all binary words of length <= 12 and 81 standard-word prefixes of length 300, both variants), 0 failures. V1-V3 on 2 x 15 625 directive prefixes, length 20 000: 0 failures each; 184 516 forced phrases seen. V2 also checks the least copy distance of every forced phrase and Lemma A (the prefix c[0, end) has period p and breaks at its end) for every phrase from Phi_1 on; a deliberately wrong distance makes V2 fail (sanity check run by hand, not committed as output).

`shifts.py` (about 20 s): V4 as frozen, plus a Fibonacci-only pass over the same shifts at prefix length 60 000. Only k = 0 and k = 1 avoid forced phrases; every other shift has 4-13, the last ending by position 27 059.

The predictions came from the Berstel-Savelli slide formula and from T5's doubling construction. Proofs were then written from the standard-word facts: the decisive step is Lemma A, that the prefix c[0, i_{n+1}) has period |s_n| exactly up to the end of the phrase Phi_n, so that every copy of Phi_n is synchronised modulo |s_n| (primitivity) and the earliest possible source is position i_n - |s_n| = |s_{n-1}| - 2. This gives Theorem 1 independently of the literature, the forced phrases (Theorem 2), and the exact non-overlapping factorisation (Theorem 3). Records: library/laws/sturmian-copy-factorisations.md.

A first unfrozen exploratory script with acow's d_1 >= 0 convention (`/tmp`, not committed) showed the same pattern; the committed scripts use d_1 >= 1 only, which loses nothing up to exchanging letters.

Handoff (not done): a second reader for Lemma A and Theorems 1-3; Conjecture 6 (finitely many forced phrases for every Sturmian word of Fibonacci slope; infinitely many iff d_n >= 2 infinitely often), whose natural route is the Ostrowski expansion of the intercept; the same question for standard episturmian words, where arXiv:1011.5971 gives the c-factorisation; cross-link from library/laws/copy-and-factor-complexity.md "Open", which this claim did not declare. Wall time about 1 h 10 min of the 2.5 h budget.
