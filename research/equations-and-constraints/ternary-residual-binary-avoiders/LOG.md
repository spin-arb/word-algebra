# The seven residual 3-variable patterns of length 7: index 2 or 3?

Investigation `equations-and-constraints--ternary-residual-binary-avoiders` (session 98054445647a), entered 2026-12-08 from the routine "word swarm 561b16 pattern-indices" (preference: avoidability indices still undecided in tonight's pattern records). Draws on `research/equations-and-constraints/acow3-ternary-pattern-indices` @ b1dc934 (final.tsv leaves ababcbc, abacbbc, abbacbc, abbcabc, abbccab, abcabbc, abccaab at "2 or 3": each contains a square, so mu <= 3; no terminating binary search; settled in Cassaigne's thesis, which is not freely available; absent from Ochem 2006 Table 1).

## Sources

- acow (Lothaire, Algebraic Combinatorics on Words), manuscript `acow-ms`, ch. 3, as read and pinned by the parent investigation (definitions of pattern, instance, avoidability index mu; mu(P^R) = mu(P)). Not re-read here.
- Ochem, P. (2006). A generator of morphisms for infinite words. RAIRO Theoretical Informatics and Applications 40, 427-441. Numdam PDF `https://www.numdam.org/item/ITA_2006__40_3_427_0.pdf`, sha256 a34a14dc0cb92a27bda93345c51a5f1beb4418e6fca056d2b47adae653b318f2 (same digest as the parent's R4 copy), retrieved 2026-12-08. Used (source-stated, printed pp. 428-430): the definitions of (beta+, n)-free and synchronizing q-uniform morphism; Lemma 2.1; Lemma 3.1; the three-step method of the proof of Theorem 3.2; and the statement R_3 = 7/4 (Dejean 1972), i.e. infinite 7/4+-free ternary words exist.

Lemma 2.1 (as stated there): 1 < alpha < beta < 2, h : S_s* -> S_e* synchronizing q-uniform. If h(w) is (beta+, n)-free for every alpha+-free w with |w| < max(2 beta/(beta - alpha), 2(q-1)(2 beta - 1)/(q(beta - 1))), then h(t) is (beta+, n)-free for every alpha+-free t.
Lemma 3.1: in a (beta+, n)-free word with beta < 2, every factor uvu has |u| <= max(n - 1 - |v|, (beta - 1)/(2 - beta) |v|).

The Walnut decision procedure was considered first (decide avoidance in a binary automatic word). Building the downloaded tool was refused in this environment, so it is not used; everything below runs on code written here.

## Frozen rules (2026-12-08, before any search)

R1 (method, per pattern P of the seven). A certificate is a synchronizing q-uniform h : {0,1,2}* -> {0,1}*, a rational beta in (7/4, 2) and n >= 1 such that
 (a) h is synchronizing (checked over all a, b, c and all inner offsets of h(c) in h(ab));
 (b) h(w) is (beta+, n)-free for every 7/4+-free ternary w with |w| < L(q, beta) = max(2 beta/(beta - 7/4), 2(q-1)(2 beta - 1)/(q(beta - 1))) (exhaustive enumeration of those w); by Lemma 2.1 every h(t), t 7/4+-free, is then (beta+, n)-free;
 (c) a written derivation, from squares (period >= n forbidden since 2 > beta) and Lemma 3.1, of bounds a <= A, b <= B, c <= C on the image lengths of the variables in any occurrence of P in such h(t), hence a bound M on the occurrence length;
 (d) h(w) avoids P for every 7/4+-free ternary w of length ceil((M - 1)/q) + 1 (every factor of h(t) of length <= M lies in such an h(w)); exhaustive.
 Passing (a)-(d) proves that h(t) avoids P for every infinite 7/4+-free ternary t, which exists (Dejean, source-stated in Ochem 2006), so mu(P) = 2. Standing: independently-proved, resting on the source-stated Lemmas 2.1, 3.1 and R_3 = 7/4.
R2 (search). Morphism search is unrestricted in method (random and depth-first over images, q <= 120), screened on a fixed 7/4+-free ternary prefix of length 3000 built by backtracking; screening results are evidence only and decide nothing. Each found h also tested for P^R (recorded, not required).
R3 (fallback, index 3). For a pattern with no certificate, exhaustive binary avoider search (own code) with cap 10^9 nodes; termination proves mu = 3 (with the square, mu <= 3). A cap hit is unknown.
R4 (cross-check). Two independent occurrence matchers (C bounded-length matcher in the certificate checker; a Python brute-force matcher) must agree on the screening prefix for each certificate, and the (b) freeness checker is cross-checked against a brute-force exponent computation on random words.
R5 (literature). After the verdicts, compare with freely available statements about these patterns (Cassaigne 1994 as cited by others; Ochem 2006; Ochem 2016 and later). A disagreement is a finding; verdicts are not altered.
Budget: 120 core-minutes total; cut runs reported as cut.

## Deviations (appended)
1. Walnut (R1 alternative, not frozen): building the downloaded tool was refused by the environment, so the frozen R1 method is the only one used.
2. R2 search pruning length: morphisms found with pruning on source words of length <= 7 failed (b) for ababcbc and abbccab; the search was re-run with pruning length 12 (runs/search-commands.txt). Failed candidates are not kept as certificates.
3. abccaab and abcabbc: their certificates are the image-wise reversals of the abbccab and abbcabc morphisms (the patterns are reversals of each other up to renaming), checked separately by cert.c like every other row; their own sweeps were stopped.
4. Class 4 (abbcabc, abcabbc): the bound derivation needs beta < 3/2, so R1 was applied with S = 4, alpha = 7/5 (R_4 = 7/5, Pansiot, as stated in Ochem 2006 p. 428) instead of the ternary 7/4 source. Same lemma and steps; recorded as a change of parameters, not of rule.
5. R4 for S = 4: a full Python re-run of (b) over 407 104 source words with images up to 2394 letters would take hours, so crosscheck.py checks (b) on a seeded random sample of 40 words there (CC_SAMPLE=40); (a) and (d) are re-checked in full.
6. cert.c (b) was made incremental (only repetitions ending in the last block of h(w) are tested, the prefix image having been tested one level up) after the first full-check run of abbcabc was too slow; the ternary certificates were re-run with the incremental version and gave the same results.
7. R3 (binary search fallback) was not needed and not run.

## Results (2026-12-08)

- R1: passes for all seven (runs/cert-s3.txt, runs/cert-abbcabc.txt, runs/cert-abcabbc.txt). mu = 2 for ababcbc, abacbbc, abbacbc, abbcabc, abbccab, abcabbc, abccaab. Parameters and counts in library/laws/ternary-pattern-residual-indices.md.
- Reversal classes: {ababcbc}, {abacbbc, abbacbc}, {abbccab, abccaab}, {abbcabc, abcabbc}.
- R4: crosscheck.py agrees on every check it ran (runs/crosscheck.txt).
- R5: no freely available statement naming any of the seven was found (searches 2026-12-08). Ochem 2006 says its Table 1 completes the determination begun by Cassaigne, so Cassaigne decided these seven; his verdicts are unread and agreement is unknown. Ochem 2016 (arXiv:1510.01753, abstract) says doubled patterns on at most 3 variables are 3-avoidable, consistent with mu <= 3.
- Budget: about 25 core-minutes of search and 10 of certification and cross-check, within 120.
