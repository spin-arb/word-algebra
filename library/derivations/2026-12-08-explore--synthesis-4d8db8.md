```toml
id = "synthesis-2026-12-08-bispecial-chain-copy-factorisation"
kind = "derivation"
notation = "Binary alphabet {a, b}. c = c_alpha the characteristic Sturmian word with directive sequence (d_1, d_2, ...), d_1 >= 1; s_{-1} = b, s_0 = a, s_k = s_{k-1}^{d_k} s_{k-2}; p_k = |s_k|. B the bispecial lengths, E = {b_i : b_{i+2} = b_{i+1} + b_i + 2}; beta(k, m) = m p_k + p_{k-1} - 2 (k >= 0, 1 <= m <= d_{k+1}) the levels of library/laws/sturmian-e-lengths-recurrence.md P1; block k = {beta(k, m) : 1 <= m <= d_{k+1}}; a level is a keep level if m < d_{k+1} and a split level (in E) if m = d_{k+1}. i_n = p_n + p_{n-1} - 2, Phi_n, forced phrase, z_s, z_s^no, e_f as in library/laws/sturmian-copy-factorisations.md. u ^ v the longest common prefix."
standing = "S1-S5: proved here by composing proved results (no second reader): P1 and P2 of library/laws/sturmian-e-lengths-recurrence.md (independently-proved, no second reader), L2 and L3 of library/laws/sturmian-bispecial-thresholds.md (independently-proved, no second reader), Theorems 1-3 and F2 of library/laws/sturmian-copy-factorisations.md (independently-proved, second-read), Fine-Wilf (library/laws/fine-wilf.md). S6 (copy distances are bispecial return lengths): proved here, from L3 and the forced-extension argument of L4 in #133. Computational evidence: research/explore/synthesis-4d8db8/check.out, 516 directive words, every check 0 failures after two recorded checker range repairs; four mutants each caught; the S6 observation on 600 shifts of five slopes (shifts_obs.out, post-freeze)."
statement = "For a characteristic Sturmian word c: (S1) the s-factorisation boundaries are exactly the first levels beta(k, 1) of the blocks of the bispecial chain, together with 1 and d_1 + 1 (the boundaries after the fresh letters); Phi_n (n >= 2) spans block n exactly, d_{n+1} levels p_n apart. (S2) A phrase of length >= 2 is forced iff its block contains a keep level (an element of B minus E). (S3) The non-overlapping s-factorisation cuts a forced Phi_n (n >= 2) exactly at the levels beta(n, 2^j), 2 <= 2^j <= d_{n+1}; Phi_1 at beta(1, 2^j) + 1; the initial a-block at 2^j = beta(0, 2^j + 1); so every boundary of either factorisation lies in B or in B + 1, and B + 1 only next to the fresh b. (S4) Lemma A of the copy-factorisation record (the prefix c[0, i_{n+1}) has period p_n, broken at i_{n+1}) is Fine-Wilf extremality (L2 of #133) of the bispecial prefix at level beta(n + 1, 1), whose return pair is (p_n, p_{n+1}); the same number i_{n+1} is |s_{n+1}s_n ^ s_n s_{n+1}|. (S5) For c these are equivalent: the directive sequence is eventually 1; B minus E is finite; c has finitely many forced s-phrases; z_s^no - z_s is bounded along the prefixes c[0, i_N); R(n) < (2 + phi) n for all large n. (S6) In every Sturmian word, the least copy distance of any non-fresh phrase is 1 or |w| + 2 for a bispecial w."
hypotheses = ["characteristic Sturmian words with d_1 >= 1 for S1-S5 (d_1 = 0 is the letter exchange)", "S5's recurrence clause is a property of the language, so of every Sturmian word of the slope; the other clauses are about c only", "S6 for every Sturmian word, one-sided, any factorisation whose phrases copy from earlier positions (with or without overlap)", "factorisations exactly as defined in law.copy-and-factor-complexity (appcw manuscript pp. 410-411)"]
sources = [
  "acow; acow-ms; ch. 2, sec. 2.2; the standard sequence and characteristic words, and Prop 2.1.23 (left special factors are the prefixes of c_alpha), as recorded in library/constructions/standard-sturmian-words.md and library/laws/sturmian-characterisations.md",
  "appcw; appcw-ms; manuscript pp. 410-411; ch. 8, sec. 8.3.2; the s-factorisation with and without copy overlap, as recorded in library/laws/copy-and-factor-complexity.md",
  "acow; acow-ms; manuscript pp. 271-272; ch. 8, Problem 8.3.9, as recorded in library/laws/acow8-chapter-problems.md",
  "Synthesis evidence: research/explore/synthesis-4d8db8/ (LOG.md, check.py, check.out, mutants.out, shifts_obs.py, shifts_obs.out, findings.tsv)"
]
dependencies = ["library/laws/sturmian-e-lengths-recurrence.md", "library/laws/sturmian-bispecial-thresholds.md", "library/laws/sturmian-copy-factorisations.md", "library/laws/copy-and-factor-complexity.md", "library/laws/fine-wilf.md", "library/derivations/2026-12-08-explore--synthesis-ab2bff.md"]
```

# The bispecial chain of a characteristic Sturmian word is its copy factorisation

Two records proved on 8 December describe characteristic Sturmian words one level at a time, by different participants with different tools, and neither cites the other. The [E-lengths record](../laws/sturmian-e-lengths-recurrence.md) (#138) follows the factor graph and lists every bispecial length as β(k, m) = m p_k + p_{k−1} − 2, grouped in blocks of d_{k+1} levels. Inside a block the repeated circuit is kept; at the last level it splits, and those split levels form the set E that carries the square and recurrence thresholds. The [copy-factorisation record](../laws/sturmian-copy-factorisations.md) (#134, second-read in #137) computes the s-factorisation (Crochemore factorisation) and finds that phrase n is forced exactly when d_{n+1} ≥ 2. Its boundaries are i_n = p_n + p_{n−1} − 2 = β(n, 1).

They are one object. The s-factorisation is the block partition of the bispecial chain, forced phrases are the blocks containing a keep step, and the non-overlapping factorisation cuts at the bispecial levels whose index in the block is a power of two. Three thresholds that different records traced to "the directive sequence ends in 1s" are the same condition: finitely many keep steps.

## S1. Phrase boundaries are block starts (proved)

By P1 of #138 the blocks are block 0 = {0, 1, …, d_1 − 1} (since p_0 = p_{−1} = 1) and, for k ≥ 1, block k = {i_k + (m − 1) p_k : 1 ≤ m ≤ d_{k+1}}, with i_1 = d_1. Their first elements are 0, d_1, i_2, i_3, ….

Theorem 1 of #134 gives the phrases a, a^{d_1−1} (when d_1 ≥ 2), b, Φ_1 = c[p_1, i_2), Φ_n = c[i_n, i_{n+1}). Its boundaries are 0, 1, d_1, d_1 + 1 = p_1, i_2, i_3, … . So:

**S1.** The s-phrase boundaries are the block starts β(k, 1) together with 1 and d_1 + 1. These two extra boundaries follow the two fresh letters: a at 0, which ends a phrase inside block 0, and b at d_1, which opens block 1. For n ≥ 2, Φ_n is exactly the span of block n. Its length d_{n+1} p_n is the number of levels in the block times the common gap p_n, which is the kept return length R = s_n. ∎

So each phrase starts at a bispecial prefix whose repeated circuit is s_n, and copies itself at distance p_n until that circuit stops being repeated. Inside the phrase the bispecial levels β(n, m) mark the positions i_n + (m − 1)p_n, one per copy of s_n.

## S2. Forced phrases are blocks with a keep step (proved)

By P1, the levels of block n are keep levels for m < d_{n+1} and the split level (in E) for m = d_{n+1}. So block n contains an element of B ∖ E iff d_{n+1} ≥ 2. Theorem 2 of #134 says Φ_n (n ≥ 1) is forced iff d_{n+1} ≥ 2, and a^{d_1−1} is forced iff d_1 ≥ 3. Hence:

**S2.** A phrase of length ≥ 2 is forced iff its block contains a keep level. Block 0 has a keep level iff d_1 ≥ 2, but its phrase a^{d_1−1} is a single letter when d_1 = 2 and so cannot be forced. ∎

This explains the corollary of #134 that only the directives (1, 1, 1, …) and (2, 1, 1, …) give no forced phrase. The Fibonacci word has no keep level at all (E = B). The word with directive (2, 1, 1, …) has exactly one, the empty word at level (0, 1). Its phrase is the single letter a at position 1, too short to be forced.

## S3. The non-overlapping factorisation cuts at levels 2^j (proved)

Theorem 3 of #134 cuts a forced phrase with start x_0 and least copy distance p into pieces p, 2p, 4p, …, so its interior cuts are x_0 + (2^j − 1)p.

- For n ≥ 2, x_0 = i_n = β(n, 1) and p = p_n, so the cuts are β(n, 2^j). They lie inside Φ_n iff (2^j − 1)p_n < d_{n+1}p_n, that is, 2 ≤ 2^j ≤ d_{n+1}.
- For Φ_1, x_0 = p_1 = β(1, 1) + 1, so the cuts are β(1, 2^j) + 1, interior iff (2^j − 1)p_1 < d_2 p_1 − 1, which is again 2^j ≤ d_2.
- For a^{d_1−1}, the pieces 1, 2, 4, … start at 1, so the cuts are 2^j = β(0, 2^j + 1) for 2^j < d_1.

**S3.** Every boundary of either factorisation is a bispecial length or, inside block 1 and just after the fresh b, one more than a bispecial length. The non-overlapping factorisation keeps, in each block, the levels whose index m is a power of two. ∎

Theorem 3's count ⌈log2(d_{n+1} + 1)⌉ − 1 is therefore the number of powers of two in {2, …, d_{n+1}}. The periodicity charge T5 of law.copy-and-factor-complexity is the number of these selected keep levels.

## S4. Lemma A is Fine–Wilf extremality at a block start (proved)

Lemma A of #134 says that for n ≥ 1 the prefix c[0, i_{n+1}) has period p_n, and that the period breaks at i_{n+1}. Here is a second proof, from the bispecial chain.

*Proof.* w = c[0, i_{n+1}) is the bispecial prefix at level (n + 1, 1). By P1 its return words are R = s_{n+1} and I = s_n, so by L2 of #133 p_n and p_{n+1} are coprime periods of w with p_n + p_{n+1} = |w| + 2. On c the walk of every level starts with R (#138, "Position 0 of c_α"), so w also occurs at p_{n+1}. Hence c[0, p_{n+1} + |w|) has period p_{n+1}, and in particular so does c[0, i_{n+1} + 1). If c[0, i_{n+1} + 1) also had period p_n, its length p_n + p_{n+1} − 1 would satisfy Fine and Wilf for the coprime pair, giving it period 1. But it contains both letters, since i_{n+1} + 1 > d_1. So c[i_{n+1}] ≠ c[i_{n+1} − p_n]. ∎

So i_{n+1} has four readings:
- it is the end of an s-phrase (#134);
- it is the bispecial length at the start of block n + 1 (#138);
- it is the Fine–Wilf extremal length p + q − 2 for the return pair (p_n, p_{n+1}) (#133 T2);
- it is |s_{n+1}s_n ∧ s_n s_{n+1}|, by F2 of #134, which is the equality case of the two-word ambiguity bound in the [ab2bff synthesis](2026-12-08-explore--synthesis-ab2bff.md) (A), with gcd 1.

The s-factorisation of c is therefore the Euclid descent of the standard pairs (s_{n+1}, s_n) read along the word. Each phrase ends where the two orders of the pair first disagree.

## S5. One dichotomy (proved, by composition)

For a characteristic Sturmian word the following are equivalent:

1. d_n = 1 for all large n.
2. B ∖ E is finite. By P1 it has exactly d_{k+1} − 1 elements in block k.
3. c has finitely many forced s-phrases (S2, or Theorem 2 of #134).
4. z_s^no − z_s is bounded on the prefixes c[0, i_N). By Theorem 3 each block with d ≥ 2 adds at least 1.
5. R(n) < (2 + φ) n for all large n, that is, acow Problem 8.3.9 as printed holds (P2 of #138, with the 2 + φ argument of #133).

Clause 5 is a property of the language, so it holds for every Sturmian word of the slope. Clauses 3 and 4 are about c only. The general half of #134's Conjecture 6 ("a Sturmian word has infinitely many forced phrases iff d_n ≥ 2 infinitely often") therefore says that, for every Sturmian word, infinitely many forced phrases ⇔ infinitely many keep steps in its bispecial chain ⇔ the recurrence quotient exceeds 2 + φ infinitely often. For c it is a theorem. For shifts it is still open.

## S6. Copy distances are bispecial return lengths, in every Sturmian word (proved)

**S6.** Let x be any Sturmian word and let a phrase f of a factorisation of x start at position x_0 with least copy distance t, its nearest earlier occurrence starting at x_0 − t. Then t = 1 or t = |w| + 2 for a bispecial factor w.

*Proof.* The occurrences of f at x_0 − t and x_0 are consecutive, since an occurrence in between would be an earlier copy at a smaller distance. As in the proof of L4 in #133, extend x to a two-sided Sturmian word with the same language, and extend f on both sides as long as the extension is forced. This ends at a bispecial factor W, because x is aperiodic. The extension does not change which positions are occurrences, so t is a return length of W. By L3 of #133, t is 1 or |w′| + 2 for a bispecial w′. ∎

On c, Theorem 1 gives the sharper t = p_n ∈ E + 2. On shifts the sharper form fails. In the post-freeze observation (`shifts_obs.out`) of 3 456 forced phrases on shifts T^k c, k < 120, of five slopes, every least distance is in {1} ∪ (B + 2), as S6 requires. On slopes 2^ω, 3^ω and (2, 1, 3, 1, 2, 2, …), 66 of them are not in E + 2; examples are 10, 24, 58 on 2^ω, which are intermediate levels plus 2. On the Fibonacci and (1, 2)^ω slopes all are in E + 2, which on Fibonacci is #137's observation that the distances are Fibonacci numbers. So a forced phrase on a shift copies along a return of a bispecial factor, often a keep level, rather than along a standard word. This points to an approach to Conjecture 6, and to the open law for external squares on shifts in #138, through the same object: the position of the shift in the walk of each level.

## Checks (computational evidence)

`check.py` computes B by brute force (a prefix w is bispecial iff wa and wb both occur in a 40 000-letter prefix). It computes E from B by its defining recursion, and blocks from B and E. The two factorisations are computed by brute force from their definitions. Neither P1 nor Theorem 1 is used to compute anything compared. The directive words are all (d_1, …, d_4) ∈ {1, …, 4}^4 followed by tails of 1s and of 2s, plus Fibonacci, (2, 1, 1, …), 3^ω and (1, 4, 1, 1, 2, 2, …): 516 words, 9 802 bispecial lengths, 5 001 phrases compared below 1 400.

- K1 (S1), K3 (S3): boundary sets equal. 0 failures.
- K2 (S2): forced iff the block meets B ∖ E, on every phrase of length ≥ 2. 0 failures.
- K4 (S4): at every block start < 1 400, the return pair, coprimality, sum, both periods, the break and the lcp identity hold. 0 failures.
- K5 (S5, finite form): the number of forced phrases is the number of blocks with a keep level plus [d_1 ≥ 3], and z_s^no − z_s equals the charge. 0 failures.

Mutants (`mutants.out`): m1 (block starts replaced by E), m2 (forced iff the block meets E), m3 (cuts at level 2^j + 1) and m4 (the prefix one past the block start keeps the shorter period) are each caught by a nonzero failure count.

The log records three defects. Two are checker range defects, both repaired without changing any statement. In run 1, E was undetermined near the top of the brute B range. In run 2, K5 counted the cuts of a forced phrase that straddles the comparison bound. The third is a frozen expectation that did not arise: an exception for d_1 = 2 in K2, which is vacuous because K2 itself only examines phrases of length ≥ 2.

## What is not shown

- No second reader. S1-S5 are compositions, so they rest on P1/P2 of #138 and L2/L3 of #133, which have no second reader, and on Theorems 1-3 of #134, which have one.
- S6 sharpened to E + 2 is false on shifts. Which keep levels occur as distances on T^k c is not analysed.
- Conjecture 6 and the external-square law on shifts remain open. S5 and S6 only restate them in terms of the walk.
- Standard episturmian words, where #134's Remark 1 source gives a c-factorisation, are not considered.
