# Ochem-Pinlou's answer to acow Problem 3.3.2, re-derived and checked

Investigation `equations-and-constraints--acow3-long-pattern-entropy-compression`, mechanism `source:ochem-pinlou-2013-problem-3.3.2`. Base: origin/master c0c494a. Draws on research/equations-and-constraints/acow3-ternary-pattern-indices (final.tsv) and library/laws/avoidability-index-bounds.md (which points at this paper as "external source-stated, not read").

## Question (bounded)

acow Problem 3.3.2 (manuscript p. 117) asks whether l_{n2} = 3 * 2^{n-1} and l_{nk} = 2^n for k >= 3, where l_{nk} is the least length from which every pattern on n variables is k-avoidable. Ochem and Pinlou (arXiv:1301.1873v1) state a positive answer (their Theorem 2; the lower bounds are the families Z_n and R_n). Does their argument hold up step by step, and which of its steps can be checked exactly here?

## Source pin

- P. Ochem, A. Pinlou, *Application of entropy compression in pattern avoidance*, arXiv:1301.1873v1 [cs.DM], 9 January 2013 (the PDF's footer date reads 8 October 2018, the arXiv build date). Retrieved 2026-12-08 from https://arxiv.org/pdf/1301.1873 , 159,126 bytes, sha256 `3b0d24c9c15ea9078eb6bb2062c11402a0768fba674faa629b806790181729f8`. 11 pages. Published version Electron. J. Combin. 21(2) (2014) #P2.7 (bibliographic, not read here; differences from v1 unknown).
- Locators below are arXiv v1 page numbers, section and paragraph numbers as printed. No text is transcribed; statements are paraphrased.

## Hypotheses taken from the source without checking (source-stated)

H1. Lemma 3 (Bell-Goh 2007): every doubled pattern with at least 6 variables is 3-avoidable.
H2. Lemma 5 (Esperet-Parreau): C_{t,r,d} <= C_{t+d-1,d} for partial Dyck words with descents >= d.
H3. Lemma 6 (Esperet-Parreau): the growth rate gamma_d of Dyck words with all descents >= d is phi_d(tau)/tau at the unique root tau in (0,1) of phi_d - x phi_d', with phi_d(x) = 1 + x^d/(1-x).
H4. The k <= 3 base cases from the literature (Thue; Roth 1992; Cassaigne 1994 and Ochem 2006).

## Frozen rules and budget (written before any computation)

R1. **Constants.** Recompute gamma_24, gamma_40, gamma_48, gamma_100 by bisection on P_d(x) = (1-x)^2 + (1-d)x^d + (d-2)x^{d+1} in exact rational arithmetic to an interval of width < 1e-12, then gamma_d = phi_d(tau)/tau with interval bounds. A printed constant c "holds" iff the certified upper end of gamma_d is <= c. Also check P_d's derivation from phi_d symbolically (by hand, recorded) and numerically at 20 rational points.
R2. **g_k.** Compute g_5(48) = (24^4/4!)^{1/48} and g_4(100) = (50^3/3!)^{1/100} exactly as rational powers compared against the printed bounds (c^ell > base, in integers/rationals). Check g_k(q(k)) <= g_5(48) for 5 <= k <= 200 exactly and give a written argument for all k; check the true h_k(ell) = number of admissible (k-1)-sets against the bound for small k, ell.
R3. **OGF maximum.** For every ordered 4-tuple (a1..a4) with ai >= 2 and 24 <= sum <= 99, compute b_ell (number of (l1..l4) >= 1 with sum ai li = ell) for ell <= 99 exactly, and find max b_ell^{1/ell}. The printed claim (max at |p| = 24, (2,2,2,18), ell = 46, b = 84, 84^{1/46} < 1.10112) holds iff the computed argmax and value agree. Cross-check b by a second method (direct enumeration) on a random sample of 500 (tuple, ell).
R4. **Final products.** 1.15685 * 1.21973 * sqrt 2 < 2 and 1.27575 * 1.10456 * sqrt 2 < 2 checked exactly (square both sides).
R5. **Claim 1.** Written re-derivation; exhaustive check that every pattern with at most k variables and length L = f 2^{k-1} (f = 2, 3; k <= 3, and k = 4 for f = 2 at L = 16) has a doubled factor with k' variables and length >= f 2^{k'-1}. Budget: patterns enumerated in first-occurrence normal form.
R6. **Base cases k <= 3 against the census.** Using only verdicts already on master (acow3-ternary-pattern-indices/final.tsv, the binary classification), check (a) every 3-variable pattern of length 8 has a factor of index <= 3 known there, and (b) every pattern on at most 3 variables of length 12 has a factor known 2-avoidable there. A pattern without such a factor among factors of length <= 7 is reported as such (unknown here, not a counterexample).
R7. **Algorithm.** Implement AvoidPattern and the record decoder of Lemma 4 for a few small doubled patterns (including the paper's own example) and check decode(encode(V)) = V on random inputs; reproduce the printed example (k = 3, p = ACBBCBBABCAB) at steps 24-25.
R8. **ABCCBADD.** The source's conclusion says ABCCBADD is not 2-avoidable. Try an exhaustive binary backtracking search for words avoiding it; a terminating search certifies the claim (exact). Budget: 30 minutes of CPU; otherwise unknown here.

Total budget about three hours of work. No result is called a proof unless written out; computations are computational evidence (exact where stated). No second reader.

## Log

### 2026-12-08, session 0bc655f7f4ea

Order of work: R1-R4 (constants.py), R5-R6 (basecases.py, handoff.py), R8 then R7 (avoid.c, crosscheck.py, r7.py). Outputs in runs/.

Deviations (appended, none change a rule's decision criterion):
1. R2's first version compared g_k(q(k))^{48 q(k)} as exact rationals up to k = 200; the powers are astronomically large and the run was stopped. Replaced by exact integer comparison for 5 <= k <= 8 and 60-digit decimal logarithms with a stated margin for 9 <= k <= 200, plus the written argument below for all k.
2. R3 ranks the 3,179,669 ordered tuples' coefficients (150,005 multisets; b_ell depends only on the multiset) by floating logarithm; the top value is then confirmed exactly against the printed bound and against the runner-up (84^44 > 69^46 checked as integers).
3. R8's independent Python search was too slow for ABCCBADD (the C search takes 100 s); the Python search was run instead on AABAA, ABAB, AABB and ABCABC, where it visits exactly the same number of nodes as avoid.c, and the 93-letter ABCCBADD witness and both its extensions were re-checked by a brute-force matcher written separately.
4. R7's roundtrip list first included AABAA, which is not doubled (B occurs once); the encoder's assertion |A_1...A_k| <= ell/2 caught it. Replaced by AABBA.

## Results

**R1 (gamma_d), exact intervals.** gamma_24 = 1.2757405788..., gamma_40 = 1.1819654518..., gamma_48 = 1.1568476214..., gamma_100 = 1.0860268413.... P_d agrees with (1-x)^2 (phi_d - x phi_d') at 80 rational points, and the derivation is short: multiply phi_d - x phi_d' by (1-x)^2. gamma_d = min over (0,1) of phi_d(x)/x (its only critical point is tau), so phi_d(x)/x at any rational x is a rigorous upper bound. The printed bounds for d = 24 and d = 100 hold. **The printed "gamma_40 <= 1.15685" (p. 8) is false: 1.15685 is gamma_48, and gamma_40 = 1.18197.** The very next sentence and the conclusion use the constant for descents of length at least 48, where it is correct, so the slip is in the label only and the proof is unaffected. gamma_d is strictly decreasing for 4 <= d <= 120 (interval-separated).

**R2 (g_k).** g_5(48) = 13824^{1/48} < 1.21973 (and not < 1.21972); g_4(100) = (125000/6)^{1/100} < 1.10456 (and not < 1.10455). g_k(q(k)) <= g_5(48) holds exactly for 5 <= k <= 8 and with ln-margin at least 0.15 for 9 <= k <= 200. Written argument for all k >= 4: with A = k - 1, B = ln((k-1)!) and x >= q(k), the function (A ln(x/2) - B)/x decreases once ln(x/2) > 1 + B/A; since B/A <= ln(k-1), it suffices that q(k)/2 = 3 * 2^{k-2} > e(k-1), true for every k >= 4 (12 > 8.2 at k = 4, and the left side doubles while the right grows by e). The source says the floor-form g_k(ell) is decreasing; with the floor this is not literally monotone from odd to even ell, but the bound it needs, C(floor(ell/2), k-1)^{1/ell} <= g_k(q(k)) for ell >= q(k), follows from the continuous majorant above (q(k) is even, where the two agree) and is confirmed for k = 4..8 over 400 lengths each. For every k >= 9 the needed g_k(q(k)) <= g_5(48) also follows by hand: ln g_k(q(k)) <= (k-1) ln(3 * 2^{k-2}) / (3 * 2^{k-1}) <= k(k-1) / (3 * 2^{k-1}) (as ln 3 + (k-2) ln 2 <= k), which is 0.094 at k = 9 and decreases from there, against ln g_5(48) = 0.1986.

**R3 (the OGF maximum).** Reproduced exactly: among all 4-tuples a_i >= 2 with 24 <= sum <= 99 and all 24 <= ell <= 99, the maximum of b_ell^{1/ell} is at (2,2,2,18) (|p| = 24), ell = 46, b_46 = 84 (78 solutions with l_4 = 1 and 6 with l_4 = 2), and 84^{1/46} = 1.101114 < 1.10112. It is unique; the runner-up is the same tuple at ell = 44 (b = 69, 1.101012). A separate triple-loop count agrees on 500 sampled (tuple, ell).

**R4.** 1.15685 * 1.21973 * sqrt 2 = 1.99552 < 2 and 1.27575 * 1.10456 * sqrt 2 = 1.99283 < 2, exactly. The margins are thin (0.2 % and 0.4 %); with the exact gamma_48 and g_5(48) the first product is 1.99551.

**R5 (Claim 1).** Re-derived: if p (at most k variables, length >= f 2^{k-1}) is not balanced, some variable is missing from one half of length floor(|p|/2) >= f 2^{k-2}, which has at most k - 1 variables; induct. A variable occurring once lies in at most one half, and the middle letter of an odd-length pattern in neither, so 'not balanced' always yields such a half. Exhaustive check: no pattern on at most k <= 3 variables of length f 2^{k-1} (f = 2, 3; 88,574 patterns at length 12) lacks a balanced factor of the required length.

**R6 (k <= 3 base cases against master).** (a) Every one of the 966 patterns on exactly 3 variables of length 8 has a factor of index <= 3 recorded on master (with or without the residual-indices record), so the k = 3 case of Theorem 2(a) is reproduced from master's records (their standings: mostly independently-proved, some literature- or source-dependent; final.tsv). (b) Of the 86,526 patterns on exactly 3 variables of length 12, 86,305 have a factor that master records as 2-avoidable; **221 have none** (344 without the residual-indices record). For those the k = 3 case of Theorem 2(b) rests on the literature (Cassaigne 1994; Ochem 2006 Table 1) and is unknown here. A greedy cover by 9 length-8 factors would close them if each were shown 2-avoidable (runs/handoff.out: abbcbbab 70, abbcbbac 58, abacaaba 51, abaacaba 21, abccaccb 11, abbcabbc 4, abcbabbc 3, abbacaab 2, abcbabaa 1); their status is unknown, and some may be 2-unavoidable, in which case longer factors are needed. Lengths 8, 9, 10, 11 leave 91, 114, 135 and 158 such patterns; at 11 they include R_3 = aabaacaabaa, which is 2-unavoidable.

The source's own k = 3 sentence (p. 2) says every *binary* pattern of length at least 12 is 2-avoidable; read with its context it must mean ternary (3-variable) patterns, since binary patterns are 2-avoidable from length 6 (Roth, two lines earlier). Recorded as a printed slip.

**R7 (AvoidPattern and Lemma 4).** The printed example (k = 3, p = ACBBCBBABCAB, the 26-letter V) is reproduced exactly at steps 24 and 25: w_25 = 0010, D = 0^25 1^21, L = [{2, 3}], X = [0111000000]. On 480 random inputs over 8 doubled patterns (5,172 erasures), decoding the record and final word returns V every time and the final word avoids p. The encoder needs the pattern doubled only for |A_1 ... A_k| <= floor(ell/2), as the source says.

**R8 (ABCCBADD).** Exhaustive binary search terminates: the longest binary word avoiding ABCCBADD has length 93 (381,673 nodes, first letter fixed by symmetry). So ABCCBADD is 2-unavoidable, as the source's conclusion states; with its square CC it is 3-avoidable, so its index is 3. Exact: a terminating exhaustive search is a proof of the finite statement, given the matcher; the matcher agrees node for node with an independent Python search on four smaller patterns, and the witness is re-checked by brute force.

## Verdict

Ochem-Pinlou's reduction and counting are sound as far as checked here, and every printed constant that the conclusion uses holds exactly; Problem 3.3.2 is answered positively: l_{n2} = 3 * 2^{n-1} and l_{nk} = 2^n for all k >= 3 and n >= 1. Standing: the argument re-derived here (independently-proved modulo H1-H4), with H1 (Bell-Goh), H2-H3 (Esperet-Parreau) and the k = 3 part of H4 for Theorem 2(b) source-stated. Two printed slips (the gamma_40 label, p. 8; 'binary' for 'ternary', p. 2), neither affecting the proof. No second reader.

Budget: about two hours of work; under the frozen three.
