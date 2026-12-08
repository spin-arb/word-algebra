# Copy complexity and factor complexity

Investigation `word-structures--copy-and-factor-complexity` (across `factorisation-and-periodicity`), mechanism `lz-copy-complexity-vs-factor-complexity`, session 6e58e1f252e8, opened 2026-12-08T01:14Z. Draws on `research/factorisation-and-periodicity/appcw8-periodic-structures` (897241be) for the brute-force repetition definitions and the four sec. 8.3.2 examples. Motivation (context only, assigns nothing): mibz2 #2783 found that periodicity-generating operations cannot reach a byte residual, while "near-copies at a distance" carry most of the remaining structure. The library had no record of factor complexity, copy complexity or how they relate (`frontier.py evidence` for Lempel, Ziv, "factor complexity", LZ77, "subword complexity": no hits).

## Frozen before computing (2026-12-08T01:40Z)

**Question.** For finite words, how do the four copy factorisations of appcw sec. 8.3.2 (s-factorisation and Lempel-Ziv factorisation, each with or without copy overlap), and the dictionary (LZ78-type) factorisation of appcw sec. 1.8.5, relate to each other and to factor complexity p_w(k) through delta(w) = max_k p_w(k)/k and the smallest string attractor gamma(w)? How much of copy complexity is periodicity, meaning phrases whose only earlier copies overlap them, and can that part be charged to runs?

**Sources.** appcw, representation `appcw-ms` (gzip sha256 a9303114..., decompressed 6822f3c0..., both re-verified 2026-12-08), manuscript p. 82 (sec. 1.8.5) and pp. 410-411 (sec. 8.3.2), read in a local Ghostscript + pdftotext conversion; printed locators unknown. Literature, read in the PDFs fetched 2026-12-08 (not committed): Kociumaka, Navarro and Prezza, arXiv:1910.02151v3 (sha256 bfc2776451f60aff7bf267f46775196bd3cb3465b52c9eaaeb638ec16492ac62), Definition II.1, Lemmas II.2 and II.4, Lemma III.2; G. Fici, "Factorizations of the Fibonacci infinite word", arXiv:1508.06754v1 (sha256 09cd2618b5d0e44087eda7f88612e12dccefa8bd0e6681d474bb66436f798551), Proposition 9 and the remark after it, which cites Berstel and Savelli (MFCS 2006, LNCS 4162) for the Crochemore factorisation of the Fibonacci word. Berstel-Savelli itself was not read; it is cited through that remark only.

**Accuracy rule.** Paraphrase only. Standings: source-stated (with locator), literature-stated (with arXiv locator), independently-proved (argument written in the record), computational-evidence (script and output committed), conjecture, unknown. A finite check never upgrades a general statement.

**Executable witnesses.** `cx.py` implements, from the definitions alone: p_w(k), delta, the four sec. 8.3.2 factorisations, the sec. 1.8.5 dictionary factorisation, optimal parses by dynamic programming (fresh letter or earlier factor, with or without overlap), runs (maximal repetitions of exponent >= 2) by brute force, and gamma by exhaustive search over position sets. Ranges fixed now: all binary words n <= 16 and all ternary words n <= 10 for every relation except gamma; gamma for binary n <= 12 and ternary n <= 7. Fibonacci: prefixes of the infinite Fibonacci word up to length 3000, and finite Fibonacci words up to F_20.

**Laws to test (frozen list, each pass/fail recorded as run).**
- C0 the four printed factorisation examples of p. 411 and the p. 82 Fibonacci example reproduce.
- C1 greedy optimality: z_s (resp. z_s^no) equals the minimum number of phrases in a parse into fresh letters and earlier factors with overlap allowed (resp. forbidden).
- C2 z_LZ <= z_s <= 2 z_LZ, and the same for the non-overlapping pair; LZ phrase ends and s-phrase ends are string attractors.
- C3 delta <= gamma <= z_LZ <= z_s.
- C4 periodicity charge: every s-factor with no non-overlapping earlier occurrence ("forced") lies with its nearest copy inside a run of exponent > 2, distinct forced factors in distinct runs; and z_s <= z_s^no <= z_s + sum over forced factors of (ceil(log2 e_f) - 1) <= z_s + sum over runs R of exponent > 2 of (ceil(log2 exp R) - 1), with e_f = (|f| + d_f)/d_f, d_f the least copy distance.
- C5 growth bound: n <= max(2, E)^(z_s - 1), E the largest exponent of a repetition in w.
- C6 Fibonacci: delta = 2 on every prefix of length >= 2; the s-factor lengths of the Fibonacci word are 1, 1, 1, then the Fibonacci numbers 3, 5, 8, ... as the cited remark implies, so z_s grows like log_phi n while delta stays 2.

**Budget.** About 2.5 hours of wall time; no single computation over 10 minutes. Stop on budget with an exact handoff.

## Results (2026-12-08T02:20Z)

`cx.py` against the frozen ranges: 55 checks, 0 failures (`cx.out`, about 23 s). `cx.run1.out` is the first run before two checks were added to C2 (z_s <= 2 z_LZ - 1 and z_LZ <= z_LZ^no, found sharp from the run1 ratios 3/2, 5/3, 7/4, 9/5) and one to C6 (Fibonacci runs of exponent >= 3 without forced factors); every line common to both runs is identical.

- C0: the four p. 411 examples and the p. 82 Fibonacci example reproduce.
- C1-C2: greedy optimality, z_LZ <= z_s <= 2 z_LZ - 1 (sharp), z_LZ <= z_LZ^no, z_LZ <= m_D, and both families of phrase ends are attractors (n <= 12).
- C3: delta <= gamma <= z_LZ; ceil(delta) < gamma first at aababb.
- C4: forced s-factors have a unique host run, of exponent > 2, injectively; the periodicity charge bound holds and is attained with positive charge on 33 988 of 65 536 binary words of length 16.
- C5: growth bound holds everywhere.
- C6: as frozen, plus the observation that the Fibonacci prefix of length 3000 has no forced s-factor.

Proofs of T1-T5 are written in library/laws/copy-and-factor-complexity.md. Every frozen law passed and was then proved, except C6, which is computational evidence plus literature.

Handoff (not done): a second reader for T1-T5; reading Berstel-Savelli 2006 directly; whether any Sturmian word has a forced s-factor; extending gamma beyond binary n = 12. Wall time about 1 h 10 min of the 2.5 h budget.
