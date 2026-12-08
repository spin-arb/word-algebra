# Synthesis pass 4d8db8: the bispecial chain is the copy factorisation

Investigation `explore--synthesis-4d8db8`, mechanism `synthesis:bispecial-blocks-copy-phrases`, entered alongside a hold on the recurring `synthesise` claim. Routine: swarm run 20261208T105833Z-4d8db8, "take one with preference for synthesise". Base: origin/master 3df2f1b.

## Scope read (frozen before checking)

The previous synthesis (explore--synthesis-ab2bff) read deltas up to 466adcf. This pass read every delta added between 466adcf and 3df2f1b (PRs #130-#139): multipattern-correlation-repair, synthesis-ab2bff, evacuation-reverse-complement, explore--sturmian-bispecial-thresholds (and its process delta), sturmian-forced-copy-phrases, acow3-four-variable-index-3-or-4, bijective-bwt-lyndon-composition, sturmian-forced-copy-second-reading, sturmian-bispecial-followons, acow3-bacbc-desubstitution. Live holds at start: acow4-weakly-permutable, acow3-bcbac-cbcac-trees, acow3-cacbc-bcac-morphic, seven-block-es-proofs, bbwt-ends-and-fixed-points; relations inside those mechanisms are not pursued.

For the relation pursued: library/laws/sturmian-e-lengths-recurrence.md (#138, P1-P3), library/laws/sturmian-copy-factorisations.md (#134, #137: F1-F4, Lemmas A-B, Theorems 1-3, Conjecture 6, Observation 7), library/laws/sturmian-bispecial-thresholds.md (#133: L1-L4), library/derivations/2026-12-08-explore--synthesis-ab2bff.md (part C, standard pair from central word), library/laws/fine-wilf.md.

## Observation that prompted the question

Two records proved on the same night, by different participants and with different tools, describe characteristic Sturmian words level by level. #138 (P1) lists the bispecial lengths as beta(k, m) = m p_k + p_{k-1} - 2, 1 <= m <= d_{k+1}, with a "keep" step for m < d_{k+1} and a "split" step (the set E) at m = d_{k+1}. #134 (Thm 1) gives the s-factorisation with boundaries i_n = p_n + p_{n-1} - 2 and forced phrases exactly where d_{n+1} >= 2. Neither record cites the other. i_n = beta(n, 1).

## Question

Are these one object? Specifically:
- S1: the s-phrase boundaries are exactly the first levels beta(k, 1) of the blocks of the bispecial chain, plus two boundaries forced by fresh letters (1 and i_1 + 1); each phrase Phi_n spans exactly block n, of d_{n+1} levels spaced p_n apart.
- S2: a phrase is forced iff its block contains a keep level (an element of B minus E), with the single exception of block 0 when d_1 = 2.
- S3: the non-overlapping s-factorisation (Thm 3) cuts each forced phrase exactly at the bispecial levels beta(n, 2^j) (shifted by one in block 1, beta(0, 2^j + 1) in block 0).
- S4: Lemma A of #134 is Fine-Wilf extremality (L2 of #133) at the level beta(n + 1, 1), with return pair (p_n, p_{n+1}); also = |s_{n+1}s_n ^ s_n s_{n+1}| (synthesis ab2bff part A/C).
- S5: one dichotomy: for c_alpha, directive eventually 1 <=> B minus E finite <=> finitely many forced s-phrases <=> z_s^no - z_s bounded <=> R(n) < (2 + phi) n eventually (#133/#138 P2).

## Frozen rules

- A relation is recorded only with a written argument; standing is one of proved here / computational evidence (exhaustive over a stated range) / conjecture / observation. Premises keep their cited standing.
- Checks below are frozen (range, oracle, pass criterion) before they run. Failures are kept and reported, not re-run under changed rules.
- The checker must not use the P1 formula or Theorem 1 to compute anything it compares against. B is computed by brute force (prefix w of c is bispecial iff w a and w b both occur in a long prefix; that bispecials are prefixes of c_alpha is source-stated Prop 2.1.23 and proved via L2 in #133). E is computed from brute B by the recursion b_{i+2} = b_{i+1} + b_i + 2. Blocks are computed from brute B and E: a block starts at 0 and at every successor of an element of E. The s-factorisations, with and without overlap, are computed by brute force from the definition (longest prefix of the suffix at x with an earlier occurrence; earlier start for overlapping, occurrence inside c[0, x) for non-overlapping; a fresh letter is a phrase of length 1).
- Budget: about 90 minutes wall clock. No web search planned.
- No transcription of copyrighted text.

## Planned checks (frozen 2026-12-08 ~11:15Z)

Directives: (d_1, ..., d_4) in {1, 2, 3, 4}^4 followed by a tail of 1s and by a tail of 2s (512 words), plus Fibonacci, (2,1,1,...), (3,3,3,...) and (1,4,1,1,2,2,...). Word: c built from the standard sequence to length >= 40 000. B: brute bispecial prefix lengths < 1500. Factorisations on the prefix of length L = 3000; only boundaries <= 1400 are compared (so no compared phrase is truncated at L).

- **K1 (S1).** Boundaries of the overlapping s-factorisation in [0, 1400] equal (block starts) union {1, d_1 + 1} intersected with [0, 1400]. Also each block start after 0 is at distance p from the previous block start that is a multiple of the common gap inside the block (all gaps inside one block equal). Pass: zero failures.
- **K2 (S2).** For each phrase of length >= 2 whose start and end lie in [0, 1400]: forced (brute) iff the block containing its start contains an element of B minus E, except the phrase at position 1 when d_1 = 2 (frozen expected exception: block 0 then has a keep level and the phrase a is not forced). Pass: zero failures outside the stated exception, and the exception occurs exactly on the d_1 = 2 words.
- **K3 (S3).** Boundaries of the non-overlapping s-factorisation in [0, 1400] equal the K1 set union { b(n, 2^j) : n >= 2, 2 <= 2^j <= |block n| } union { b(1, 2^j) + 1 : 2 <= 2^j <= |block 1| - 1 } union { 2^j : 2 <= 2^j < d_1 }, where b(n, m) is the m-th element of block n (brute). (Block 1: the phrase starts at d_1 + 1 and has length |block 1| p_1 - 1, so a piece end offset (2^j - 1) p_1 must be < that length; frozen as 2^j <= |block 1| - 1 ... see note.) Pass: zero failures.
  Note frozen with K3: for block 1 the piece ends are at p_1 + (2^j - 1)p_1 = b(1, 2^j) + 1 and are interior iff (2^j - 1) p_1 < |Phi_1| = d_2 p_1 - 1, i.e. 2^j <= d_2 (since 2^j - 1 < d_2 - 1/p_1 iff 2^j <= d_2). So the block-1 range is 2 <= 2^j <= |block 1|; the "|block 1| - 1" above is a drafting slip caught before running, and this note is the frozen rule.
- **K4 (S4).** For each block start x = b(n+1, 1) with n >= 1 and x < 1400: the return lengths of the prefix c[0, x) (gaps between consecutive occurrences in the long prefix) are exactly two values {p, q}, coprime, p + q = x + 2; c[0, x) has period p (the smaller... both); c[0, x + 1) does not have period min(p,q) ... frozen precisely: c[0, x) has periods p and q; c[0, x + 1) has period max(p, q) and not min(p, q); and x = |uv ^ vu| for u = c[0, max), v = c[0, min). Pass: zero failures.
- **K5 (S5, finite-range consequence).** On each directive word: (#forced phrases with start < 1400) = #{blocks n >= 1 with start < 1400 meeting B minus E} + [d_1 >= 3]; and (#non-overlapping phrases - #overlapping phrases) on [0, 1400] (boundaries counted) = sum over those forced phrases of ceil(log2 e_f) - 1. Pass: zero failures.
- **Mutants (in check.py, --mutants).** (m1) block starts replaced by E elements; (m2) forced iff the block contains an E element; (m3) non-overlapping cuts at b(n, 2^j + 1) instead of b(n, 2^j); (m4) K4 with c[0, x + 1) required to have period min(p, q). Each must be caught.

## Results (appended after the runs, 2026-12-08 ~11:30-12:00Z)

- **Run 1 (frozen BMAX = 1500): failed** K1 343, K3 451, K5charge 240 failures; K2 and K4 none. Diagnosis: a checker range defect, not a mathematical one. E is defined by b_{i+2} = b_{i+1} + b_i + 2, so it is undetermined for the last two elements of brute B; with BMAX = 1500 that reached below the comparison bound 1400 (Fibonacci: 985 is in B, its predecessor 608 cannot be placed in E because b_{i+2} = 1595 > 1500, so 985 was missed as a block start). The same defect appears in the #138 log. Repair: BMAX = 4500 and an assertion that at least two elements of B exceed CMP on every word. No statement or pass criterion changed. Run 1's full output was not kept; the summary lines above are copied from the terminal.
- **Run 2: one remaining failure class**, K5charge on (1,1,1,2,2,2,...) and similar: the forced phrase c[616, 1490) straddles CMP = 1400, and its interior non-overlapping cut 1053 was counted while its charge was excluded. Checker range defect again. Repair: count boundaries only up to the last overlapping boundary <= CMP. No statement changed.
- **Run 3 (check.out): all checks pass**, 0 failures: 516 words, 9 802 brute bispecial lengths, 4 656 E elements, 5 001 phrases compared.
- **Frozen K2 exception did not arise** (0 occurrences, expected 129). The frozen exception concerned the phrase at position 1 when d_1 = 2, which is a single letter, and K2 by its own rule examines only phrases of length >= 2. The expectation was a drafting error of the freeze; it is kept and reported. The statement S2 is for phrases of length >= 2, and the d_1 = 2 discrepancy (block 0 has a keep level, its phrase is one letter) is stated in the record.
- **Mutants (mutants.out).** The printed CAUGHT/SURVIVED line is unreliable, because it also fires on the K2 exception count, which is 0 for every run. The judgement uses the failure counts: m1 K1 512, K3 511; m2 K2 1709; m3 K3 510; m4 K4 3583. All four caught. A mutant is caught iff its failure dict is nonempty.
- **Post-freeze observation (shifts_obs.py, shifts_obs.out), not a frozen check:** on shifts T^k c, k < 120, prefix 2500, five slopes, 3 456 forced phrases: every least copy distance is in {1} ∪ (B + 2); 66 are outside E + 2 (slopes 2^ω, 3^ω, (2,1,3,1,2,2..)). The B + 2 part is then proved in the record (S6) from L3 and the L4 extension argument of #133.
