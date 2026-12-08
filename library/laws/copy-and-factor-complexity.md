+++
id = "law.copy-and-factor-complexity"
kind = "law"
notation = "w = w[0..n-1]; w[i,j) the factor at positions i..j-1. p_w(k) = number of distinct factors of length k (factor complexity); delta(w) = max_{1<=k<=n} p_w(k)/k; gamma(w) = least size of a string attractor. z_s, z_s^no = number of factors of the s-factorisation with, resp. without, copy overlap; z_LZ, z_LZ^no = the same for the Lempel-Ziv factorisation (appcw sec. 8.3.2); m_D = number of factors of the dictionary factorisation of appcw sec. 1.8.5. A run is a maximal repetition of exponent >= 2 with its least period p; exp R = |R|/p. E(w) = largest exponent of a factor of w."
standing = "independently-proved (T1-T5, arguments below); literature-stated (z = O(delta log(n/delta)), KNP arXiv:1910.02151v3 Lemma II.2; Fibonacci factor shapes, Fici arXiv:1508.06754v1 remark after Prop. 9, citing Berstel-Savelli 2006, not read); computational-evidence for every finite check in research/word-structures/copy-and-factor-complexity/cx.out; no second reader"
statement = "delta <= gamma <= z_LZ <= z_s <= 2 z_LZ - 1, and z_LZ <= z_LZ^no, z_s <= z_s^no. Greedy s-factorisation (each variant) is an optimal parse into letters and earlier factors. Periodicity charge: every s-factor without a non-overlapping earlier copy sits, with its nearest copy, in a run of exponent > 2, distinct such factors in distinct runs, and z_s^no - z_s <= sum over those runs of (ceil(log2 exp R) - 1). Growth: n <= max(2, E(w))^(z_s - 1)."
hypotheses = ["finite words over any finite alphabet, n >= 1", "factorisations exactly as defined on appcw manuscript pp. 410-411 (overlapping copy: an earlier occurrence starting before the factor; non-overlapping: one ending by its start)", "the dictionary factorisation is the LZ78-type one of appcw p. 82, a different measure that shares the name Ziv-Lempel"]
sources = [
  "appcw; appcw-ms; manuscript pp. 410-411; ch. 8, sec. 8.3.2; the four factorisations (s- and Lempel-Ziv, with and without copy overlap) and the example w = 1100101010000",
  "appcw; appcw-ms; manuscript p. 82; ch. 1, sec. 1.8.5; dictionary (Ziv-Lempel) factorisation, its Fibonacci example and the m log m / n entropy remark (pointer only)",
  "appcw; appcw-ms; manuscript pp. 439-442; ch. 8, sec. 8.9 Notes; the Lempel-Ziv 1976 complexity of a string named as the origin of the factorisation (pointer only)",
  "literature; Kociumaka, Navarro, Prezza, arXiv:1910.02151v3; Definition II.1 (delta), Definition II.3 (attractor), Lemma II.2 (z = O(delta log(n/delta)), via Raskhodnikova et al.), Lemma II.4 (delta <= gamma), Lemma III.2 (delta <= 2, gamma >= floor(log n)/2 on prefixes of the word with b exactly at powers of two)",
  "literature; G. Fici, Factorizations of the Fibonacci infinite word, arXiv:1508.06754v1; Proposition 9 and the remark after it (Crochemore factorisation of the Fibonacci word: a, b, a, then the reversed finite Fibonacci words), citing Berstel and Savelli, MFCS 2006, LNCS 4162",
]
dependencies = ["library/constructions/appcw8-longest-extension-frontier.md", "library/constructions/appcw1-word-algorithms.md", "library/laws/sturmian-characterisations.md"]
evidence = ["research/word-structures/copy-and-factor-complexity/LOG.md", "research/word-structures/copy-and-factor-complexity/cx.py", "research/word-structures/copy-and-factor-complexity/cx.out", "research/word-structures/copy-and-factor-complexity/cx.run1.out", "research/word-structures/copy-and-factor-complexity/findings.tsv"]
+++

# Copy complexity and factor complexity

Two ways of saying a word is "repetitive" meet here. **Factor complexity** counts what is there: p_w(k), the number of distinct length-k factors, and its normalisation δ(w) = max_k p_w(k)/k. **Copy complexity** counts how many pieces it takes to write the word if every piece is a fresh letter or a copy of something already written: the s- and Lempel-Ziv factorisations of appcw sec. 8.3.2. This record proves the exact chain joining them, separates the part of copy complexity that is plain periodicity from copies at a distance, and charges the periodic part to runs.

Manuscript pages of `appcw-ms` (2004 pre-publication manuscript); printed locators unknown. "Checked" means an exact computation from the definitions, with 0 failures, over all binary words of length ≤ 16 and all ternary words of length ≤ 10 (γ: binary ≤ 12, ternary ≤ 7), in `cx.out`. This is computational evidence and not proof, and no second reader has seen it.

## The factorisations (source-stated, pp. 82, 410-411)

Say that w[i, j) has an **earlier copy** if it occurs starting at some s < i. The copy may run into w[i, j) (*overlapping*), or it may be required to end by i (*non-overlapping*).

- **s-factorisation.** A letter not seen before is a factor of its own; otherwise take the longest factor with an earlier copy. This gives z_s, and z_s^no for the non-overlapping variant. It is the Crochemore factorisation of the literature.
- **Lempel-Ziv factorisation.** Take the shortest factor *without* an earlier copy: the longest copyable prefix extended by one letter. The final factor may be a copyable remainder. This gives z_LZ and z_LZ^no.
- **Dictionary factorisation** (p. 82). Each factor is the shortest word not among the earlier factors, which is an earlier factor plus one letter (LZ78). The chapter 1 text and the chapter 8 text both call their factorisation Ziv-Lempel, but the two are different measures. On the Fibonacci prefix of length 3000, m_D = 223 while z_LZ = 17.

All five printed examples reproduce (`cx.out`, C0).

**Shift lemma** (used throughout, independently-proved). If w[i, j) has an earlier copy at s, then every suffix w[i′, j), i ≤ i′ < j, has an earlier copy at s + (i′ − i). The overlap condition is preserved, and so is the non-overlap condition, because s + j − i ≤ i ≤ i′. Every prefix of a copy is also a copy.

## T1. Greedy is optimal (independently-proved; checked)

For each variant, z_s equals the least number of pieces in any parse of w into single letters and factors of length ≥ 2 that have an earlier copy of that variant.

*Proof.* Let the greedy boundaries be g_0 = 0 < g_1 < ⋯ and the boundaries of any parse be b_0 = 0 < b_1 < ⋯. We show g_k ≥ b_k by induction. If g_k ≥ b_{k+1}, then g_{k+1} > b_{k+1}. Otherwise b_k ≤ g_k < b_{k+1}. If the parse piece w[b_k, b_{k+1}) has length 1, then g_{k+1} ≥ g_k + 1 = b_{k+1}. If it has length ≥ 2, it has an earlier copy, so by the shift lemma w[g_k, b_{k+1}) has one too. In particular w[g_k] is not a fresh letter, and greedy, taking the longest copy, reaches at least b_{k+1}. ∎

## T2. The sandwich z_LZ ≤ z_s ≤ 2 z_LZ − 1 (independently-proved; checked, sharp)

The same holds for the non-overlapping pair. Also z_LZ ≤ z_LZ^no, z_s ≤ z_s^no and z_LZ ≤ m_D.

*Proof.* z_LZ ≤ z_s: by the induction of T1, an LZ boundary at or after an s-boundary g_k reaches past g_{k+1}. The s-factor from g_k is a fresh letter or a copy. By the shift lemma its suffix from the LZ boundary is copyable, and an LZ factor extends beyond its longest copyable prefix. z_s ≤ 2 z_LZ − 1: the first LZ factor is one letter. Every later factor splits into its copyable prefix and one letter, and the final factor is a copyable remainder. That gives a valid parse into at most 1 + 2(z_LZ − 1) pieces, so T1 bounds z_s by it. The other inequalities follow from the same induction with the larger family of admissible copies. A non-overlapping copy is an overlapping copy, and a dictionary factor minus its last letter is an earlier factor, which is a non-overlapping copy. ∎

Sharpness: max z_s/z_LZ is exactly (2c − 1)/c for c = 2, 3, 4, 5 (3/2, 5/3, 7/4, 9/5). It first occurs at binary lengths 3, 5, 9 and 14, for example at bbabbbbbabaaab.

## T3. Attractors: δ ≤ γ ≤ z_LZ (independently-proved; checked)

The last positions of the Lempel-Ziv factors form a string attractor, and so do the last positions of the s-factors. Hence γ ≤ z_LZ ≤ z_s. δ ≤ γ is KNP Lemma II.4, re-proved here. Every length-k factor has an occurrence covering an attractor position, and each position lies in at most k windows of length k, so p_w(k) ≤ kγ.

*Proof of the attractor claim.* Take the leftmost occurrence [s, e] of a factor u. If it contains no last position of a factor, it lies inside a single factor with that factor's last position excluded. That part of the factor is copyable, so u has an earlier occurrence, which contradicts leftmostness. ∎

Gaps: δ < γ already at aababb (δ = 2, γ = 3). On the KNP family (b exactly at powers of two), δ ≤ 2 while γ ≥ ⌊log n⌋/2 (literature, Lemma III.2). In the other direction z = O(δ log(n/δ)) (literature, KNP Lemma II.2). The whole chain is therefore pinned within a logarithmic factor of the linear-time-computable δ.

## T4. Growth bound n ≤ max(2, E)^(z_s − 1) (independently-proved; checked)

*Proof.* Let L_k be the length covered by the first k s-factors, so L_1 = 1. The next factor starts at i = L_k and has length ℓ. A fresh letter has ℓ = 1. Otherwise take an earlier copy at distance d with 1 ≤ d ≤ i. If ℓ ≤ d then ℓ ≤ i. If ℓ > d then w[i − d, i + ℓ) has period d and exponent (ℓ + d)/d ≤ E, so ℓ ≤ (E − 1)i. In every case L_{k+1} ≤ max(2, E) L_k. ∎

So a word whose critical exponent is E needs at least 1 + log_{max(2,E)} n copy phrases, however few distinct factors it has.

**Fibonacci word.** δ = 2 on every prefix. This is proved from p_w(k) ≤ k + 1 for factors of a Sturmian word (record `law.sturmian-characterisations`) and p(1) = 2, and checked for lengths 2-399. γ = 2 was checked for lengths 2-14. Its s-factors have lengths 1, 1, 1, 3, 5, 8, 13, …: from the fourth on they are the reversed finite Fibonacci words. This is literature-stated (Fici, after Berstel-Savelli) and checked for all complete factors up to length 3000. So z_s = log_φ n + O(1) while δ and γ stay at 2. Copy complexity separates from factor complexity and from attractors by a logarithmic factor on the most rigid aperiodic words there are.

## T5. Periodicity charge (independently-proved; checked, sharp)

Call an overlapping s-factor f = w[i, i + ℓ) **forced** if it has no non-overlapping earlier copy, and let d be its least copy distance (forcedness means d < ℓ).

1. **Host run.** X = w[i − d, i + ℓ) has period d and length ≥ 2d + 1. Its least period p divides d (Fine-Wilf, since |X| ≥ d + p). X extends to a unique run R with exp R ≥ (2d + 1)/d > 2.
2. **The factor reaches the end of its run.** R has period d, so the copy from i − d continues to the end of R, and the greedy factor satisfies i + ℓ ≥ end(R).
3. **Injectivity.** A later forced factor starts at or after i + ℓ ≥ end(R), so its own X′ cannot lie in R. Distinct forced factors therefore have distinct host runs, all of exponent > 2.
4. **Doubling replacement.** Replace f by pieces of lengths d, 2d, 4d, …, the k-th copied from position i − d. Each piece ends its source exactly where it starts (non-overlapping), and the content matches because the offset d·2^(k−1) is a multiple of the period d. ⌈log2 e_f⌉ pieces suffice, where e_f = (ℓ + d)/d, and the last piece may be truncated, since a prefix of a copy is a copy. Non-forced factors are already non-overlapping copies or letters.

With T1 for the non-overlapping variant, and with e_f ≤ |R|/d ≤ exp R:

  z_s ≤ z_s^no ≤ z_s + Σ_{forced f} (⌈log2 e_f⌉ − 1) ≤ z_s + Σ_{runs R, exp R > 2} (⌈log2 exp R⌉ − 1).

Equality holds throughout for a^n (z_s = 2, z_s^no = 1 + ⌈log2 n⌉). The middle bound is attained with a positive charge on 33 988 of the 65 536 binary words of length 16. The largest gap z_s^no − z_s for binary length ≤ 16 is 5, at b^11 a^5.

**Reading.** Copy complexity has two parts. The first is copies at a distance: phrases with a non-overlapping source, which carry the information "this block occurred before, elsewhere". The second is periodicity: forced phrases. The second part costs nothing beyond the logarithm of the exponents of runs whose exponent exceeds 2. A word with no factor of exponent > 2 has no forced phrases at all, so z_s = z_s^no and all of its copy structure is distance copies. The Fibonacci prefixes up to length 3000 have no forced factors either, although they contain cubes (checked).

## Consequences and use

- δ is computable in linear time (KNP Lemma II.5, literature) and gives a lower bound on the number of copy phrases of *any* letter-or-copy parse: δ ≤ γ ≤ z_LZ ≤ z_s. In the other direction z_s ≤ 4(δ log(n/δ) + δ) (literature constant, Lemma II.2 proof). Measuring δ on a corpus bounds what any LZ77-style copy model can achieve on it before one is built.
- When periodic operations are known not to reach a residual (as in mibz2 #2783, where 95% of residual cuts have local period > 64), T5 locates the remaining copy structure. All of it except Σ(⌈log2 exp R⌉ − 1) consists of distance copies, so the lever is a copy or match model with long distances rather than any repetition operator. This is context for the motivating question; nothing here measures that corpus.

## Open

- Is z_s^no ≤ 2 z_s (or z_s + O(#runs)) without logarithms? T5 is sharp for a^n, so no bound without logarithms holds in general.
- An exact formula for z_s^no on Sturmian prefixes, and whether Sturmian words ever have forced s-factors.
- Sharpness of δ ≤ γ at small n beyond the first witness aababb. γ was computed only up to binary length 12.
