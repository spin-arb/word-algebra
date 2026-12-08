+++
id = "law.sturmian-e-lengths-recurrence"
kind = "law"
notation = "as in library/laws/sturmian-bispecial-thresholds.md: c_alpha the characteristic word with directive sequence (d_1, d_2, ...), s_{-1} = b, s_0 = a, s_k = s_{k-1}^{d_k} s_{k-2}; B = b_0 < b_1 < ... the bispecial lengths (b_0 = 0); w_i the bispecial factor of length b_i; E = {b_i : b_{i+2} = b_{i+1} + b_i + 2}; at w_i the two circuits of L1 are I_i (never traversed twice in a row) and R_i, with lengths written I_i, R_i too; the walk of w_i is the sequence over {I, R} of circuits traversed; D_i the least number of consecutive R between two I; rho_2 and internal/external central squares as in library/structures/central-local-periods-of-infinite-words.md; R(n) the recurrence function"
standing = "independently-proved here (no second reader): the level description of every bispecial factor (B, return words, run lengths), E + 2 = {|s_k|}, the closed form of R(n), and on c_alpha the law 'external iff j in E with rho_2 = j + 2'. These were computational evidence in library/laws/sturmian-bispecial-thresholds.md (#133). The proofs use L1-L4 of that record and source-stated facts it cites. Computational evidence: research/explore/sturmian-bispecial-followons/check.out, nine slopes, 0 failures, five of six mutants caught (the sixth is vacuous, see LOG.md)."
statement = "Let x be Sturmian with directive sequence (d_1, d_2, ...), d_1 >= 1. (P1) The bispecial lengths are m|s_k| + |s_{k-1}| - 2 for k >= 0 and 1 <= m <= d_{k+1}, in increasing order. At that level the return words are R = s_k and I = s_k^{m-1} s_{k-1}, and the R-runs of the walk take exactly the values d_{k+1} - m + 1 and d_{k+1} - m + 2. The step to the next level keeps R exactly when m < d_{k+1}. Hence E is the set of levels with m = d_{k+1}, and E + 2 = {|s_k| : k >= 1}. When d_1 = 0, exchanging a and b shifts the index: E + 2 = {|s_k| : k >= 2}. (P2) R(n) = n - 1 + |s_k| + |s_{k+1}| for |s_k| <= n < |s_{k+1}| (also when d_1 = 0, where the k = 0 range is empty). Equivalently R(n) = n + e_k + e_{k+1} + 3 for e_k + 2 <= n < e_{k+1} + 2, with e_0 = -1. So the 2 + phi statement about Problem 8.3.9 in the #133 record holds unconditionally: R(n) < (2 + phi) n for all large n iff the directive sequence ends in 1s. (P3) On c_alpha, the minimal central square at the cut after x_j is external iff j is in E, and then rho_2 = j + 2. Otherwise an internal square of period r(x_0...x_j) <= j + 1 exists."
hypotheses = ["x Sturmian (aperiodic, complexity n + 1), binary alphabet {a, b}; d_1 >= 1 unless stated", "the empty word counts as bispecial", "P1 and P2 are statements about the language, so they hold for every Sturmian word of the slope; P3 is about c_alpha only (on its shifts the external periods also take intermediate bispecial lengths, as the #133 record shows)", "R(n) is the least m such that every length-m factor contains every length-n factor"]
sources = [
  "acow; acow-ms; manuscript pp. 53-56; ch. 2, Prop 2.1.19 (the factor set of a Sturmian word is closed under reversal) and Prop 2.1.23 (left special factors are the prefixes of c_alpha), as recorded in library/laws/sturmian-characterisations.md",
  "acow; acow-ms; manuscript pp. 60-62; ch. 2, Corollary 2.2.9 and Theorem 2.2.11 (central words are palindromes, and are the palindrome prefixes of characteristic words), as recorded in library/constructions/central-words.md and library/constructions/standard-sturmian-words.md",
  "acow; acow-ms; ch. 2, sec. 2.2; c_alpha as the limit of its standard sequence s_n = s_{n-1}^{d_n} s_{n-2}, as recorded in library/constructions/standard-sturmian-words.md",
  "acow; acow-ms; manuscript pp. 259-260 and 271-272; ch. 8, Proposition 8.3.2 and Problem 8.3.9, as recorded in library/laws/infinite-word-local-period-characterisations.md and library/laws/acow8-chapter-problems.md",
  "The Morse-Hedlund formula for R(n) is recalled, not located in the pinned sources. P2 is proved here independently of it and agrees with it.",
]
dependencies = ["library/laws/sturmian-bispecial-thresholds.md", "library/laws/sturmian-characterisations.md", "library/constructions/central-words.md", "library/constructions/standard-sturmian-words.md", "library/structures/central-local-periods-of-infinite-words.md", "library/laws/infinite-word-local-period-characterisations.md", "library/laws/acow8-chapter-problems.md"]
evidence = ["research/explore/sturmian-bispecial-followons/LOG.md", "research/explore/sturmian-bispecial-followons/check.py", "research/explore/sturmian-bispecial-followons/check.out", "research/explore/sturmian-bispecial-followons/findings.tsv"]
+++

# The E-lengths of a Sturmian word: standard words, recurrence and external squares

The [bispecial-thresholds record](sturmian-bispecial-thresholds.md) (#133) proved a circuit lemma L1 for the factor graph at a bispecial factor. It found that two Fibonacci thresholds live on a subset E of the bispecial lengths, but left three facts as evidence. Those facts were that E + 2 is the set of standard-word lengths, the closed form of the recurrence function, and that on c_α the external minimal squares sit exactly at E. This record proves all three from L1. The common tool is to follow the walk over {I, R} from one bispecial level to the next and to read the directive sequence off its run lengths.

## The step between levels (independently proved)

**L5 (recoding).** Let w be bispecial, and write the walk as R^{n_1} I R^{n_2} I ⋯ with every n_t ≥ 1 (I is isolated by L1). The next bispecial w⁺ occurs exactly at the starts of R-traversals (proof of L1). Its two circuits are therefore A = "an R followed by R", of length R, with return word U_R, and B = "an R followed by I", of length I + R, with return word U_R U_I. The walk of w⁺ is obtained by rewriting each block R^n I as A^{n−1} B.

- If every n_t ≥ 2 (D ≥ 2), then B is isolated. So I⁺ = B and R⁺ = A, and this is the **keep** step: R is kept, and the R-runs drop by one.
- If D = 1, the runs are 1 and 2, because a run of 1 and a run of 3 together would repeat both A and B, which L1 forbids. Then A is isolated, so I⁺ = A and R⁺ = B. This is the **split** step: the new circuit of length |w| + 2 becomes the repeated one.

**E is the set of split levels.** Since b_{i+2} − b_{i+1} = R_{i+1}, b_i lies in E iff R_{i+1} = b_i + 2. In a split, R_{i+1} = I_i + R_i = b_i + 2. In a keep, R_{i+1} = R_i ≤ b_i + 1. ∎

**Position 0 of c_α.** Every bispecial factor is a prefix of c_α (Prop 2.1.23). So w_{i+1} occurs at 0, and by L5 the walk of every level, read on c_α from position 0, starts with R.

## P1: the levels, and E + 2 = {|s_k|}

**L6 (runs of a characteristic word).** Let c be the characteristic word over {A, B} of a directive sequence (d, d′, …) with d ≥ 1. Then B is isolated, the A-runs between consecutive B take exactly the values d and d + 1, and c begins with A^d B.

*Proof.* Grouping the standard sequence two levels at a time gives c = σ(c′), where σ: A ↦ A^d B, B ↦ A and c′ is the characteristic word of (d′, …). Every block of σ starts with A, so B is followed by A and BB does not occur. Each B ends one block A^d B, and the A-run before it is d plus the number of single-A blocks just before it. Those single A are images of B in c′, which is isolated by the same argument. So the run is d or d + 1. The run is d at an occurrence of AA in c′, and d + 1 at an occurrence of BA. Both occur, since otherwise c′ would be (AB)^ω or have no B, and characteristic words are aperiodic. Both also occur after position 0, by uniform recurrence. ∎

**Theorem (P1).** Let d_1 ≥ 1. For k ≥ 0 and m = 1, …, d_{k+1} there is a level of length m|s_k| + |s_{k−1}| − 2, and these are all the bispecial lengths, in increasing order. At level (k, m) the return words are R = s_k and I = s_k^{m−1} s_{k−1}, and the R-runs are d_{k+1} − m + 1 and d_{k+1} − m + 2. Read on c_α from 0, the walk at level (k, 1) is the characteristic word of (d_{k+1}, d_{k+2}, …) over {R, I}.

*Proof.* The proof is by induction on k. For k = 0 the level is ε (length |s_0| + |s_{−1}| − 2 = 0). Its walk is c_α itself over the circuits a and b. By L6 with d = d_1 ≥ 1, b is isolated and aa occurs, so R = a = s_0 and I = b = s_{−1}, with runs d_1 and d_1 + 1.

Suppose the claim holds at (k, 1), and write d = d_{k+1}. While m < d the minimal run d − m + 1 is at least 2, so L5 performs a keep. R stays s_k, I becomes s_k · s_k^{m−1} s_{k−1}, the runs fall by one, and the length grows by R = |s_k|. At m = d the runs are 1 and 2, so L5 performs a split. The new R is s_k · s_k^{d−1} s_{k−1} = s_{k+1}, the new I is s_k, and the new length is d|s_k| + |s_{k−1}| − 2 + |s_k| = |s_{k+1}| + |s_k| − 2. That is the level (k + 1, 1).

The walk at (k + 1, 1) is the walk at (k, 1) cut into blocks R^d I (the new R) and single R (the new I). This cut is unique, since every I ends exactly one block R^d I. That is the inverse of the substitution A ↦ A^d B, B ↦ A of L6, so the new walk is the characteristic word of (d_{k+2}, …). Its runs are d_{k+2} and d_{k+2} + 1 by L6. ∎

**Corollary.** The split levels are m = d_{k+1}, of length |s_{k+1}| − 2. So E + 2 = {|s_k| : k ≥ 1}, and B ∖ E consists of the intermediate levels m < d_{k+1}. On Fibonacci every d_k = 1, so every level splits and E = B. When d_1 = 0, c_α begins with b. Exchanging the letters gives the directive sequence (d_2, d_3, …) with s′_k = s_{k+1} after the exchange, so E + 2 = {|s_k| : k ≥ 2}.

**What the d_k measure.** The run lengths of the walk at the first level of each block are the partial quotients. The number of keeps in block k is d_{k+1} − 1. So the bispecial chain is the continued-fraction expansion, one subtraction per level, which is the Euclidean reading of T2 in the #133 record.

## P2: the recurrence function

The reduction in #133 gives R(n) = n − 1 + max over length-n factors u of the longest gap between consecutive occurrences of u.

**Theorem (P2).** R(n) = n − 1 + |s_k| + |s_{k+1}| for |s_k| ≤ n < |s_{k+1}|.

*Proof.* Let b_{i−1} < n ≤ b_i. In G_n the left-special vertex l and the right-special vertex r are joined by a path P of b_i − n edges. The word P spells is w_i: it has l as prefix and r as suffix, and no bispecial length lies in [n, b_i). The two loops through P have the return lengths I_i and R_i of w_i, so the walk of x through G_n is the level-i walk. Each loop has I_i − |P| − 1, respectively R_i − |P| − 1, vertices that lie on that loop only. A vertex on P occurs once per traversal, so its gaps are I_i and R_i. A vertex only on the R loop occurs once per R, so its largest gap is I_i + R_i. A vertex only on the I loop occurs once per I, so its largest gap is I_i + (D_i + 1)R_i, using the largest run.

At level (k, m) this last value is (m − 1)|s_k| + |s_{k−1}| + (d_{k+1} − m + 2)|s_k| = |s_{k+1}| + |s_k|, the same for every m in the block. The I loop has a vertex of its own unless I_i = b_i − n + 1. Using R_{i−1} ≤ b_{i−1} + 1, this happens only when step i − 1 was a split and n = b_{i−1} + 1, that is, n = |s_k| − 1 at the level (k, 1). Then the largest gap is I_i + R_i = |s_k| + |s_{k−1}|.

Block k covers |s_k| − 2 < n ≤ |s_{k+1}| − 2. With the exceptional n = |s_k| − 1 moved to the block before, R(n) = n − 1 + |s_k| + |s_{k+1}| exactly for |s_k| ≤ n ≤ |s_{k+1}| − 1. When d_1 = 0 the letter exchange of the Corollary sends s′_k to s_{k+1}, so the same formula holds with an empty range at k = 0. ∎

This is the Morse–Hedlund form as recalled, now derived from L1 alone. In the E notation, e_k = |s_k| − 2, it reads R(n) = n + e_k + e_{k+1} + 3, with jumps of R(n) − n exactly at n ∈ E + 2. The exceptional vertex is why the jump falls at e + 2 and not at e + 1: at n = e + 1 the isolated loop is a single edge. The mutant that puts the jumps at e + 1 fails on all nine slopes. The 2 + φ argument of #133 used only this closed form, so its conclusion is now proved. Problem 8.3.9 as printed fails for exactly the Sturmian words whose directive sequence ends in 1s.

## P3: external squares on c_α

**Theorem (P3).** On c_α the minimal central square at the cut after x_j is external iff j ∈ E, and then ρ_2 = j + 2.

*Proof.* Let L = x_0 ⋯ x_j. L is a prefix, so it is left special and extends only to the right, to the shortest bispecial prefix w_i with b_{i−1} ≤ j < b_i. Its occurrences are those of w_i, so its first return r(L) is the first return of w_i on c_α. That return is R_i, because the walk starts with R.

If step i − 1 was a keep, r(L) = R_{i−1} ≤ b_{i−1} + 1 ≤ j + 1. If it was a split, r(L) = b_{i−1} + 2, which is at most j + 1 unless j = b_{i−1}. So r(L) ≤ j + 1 iff j ∉ E. When r(L) ≤ j + 1, L4 gives an internal square of period r(L), so the minimal square is internal.

Now let j = b_{i−1} ∈ E, π = w_{i−1} (so |π| = j), x = c_α[j] and y = c_α[j + 1]. Suppose there is an internal square of period p ≤ j + 1 at the cut. Its left half is the suffix of length p of πx. Because π is a palindrome (central, Thm 2.2.11), this half is ṽx with v = c_α[0 .. p − 2] (empty if p = 1). Its right half is c_α[j + 1 .. j + p] = y · c_α[j + 2 .. j + p]. Position j + 2 = R_i is an occurrence of w_i, a prefix of length b_i ≥ j + 1 ≥ p − 1, so the right half is yv. So yv = ṽx. If p = 1 this says y = x. If p ≥ 2, the last letters give v_{p−2} = x and the first letters give y = v_{p−2}, so again y = x.

But x ≠ y. Here x is the out-letter of the R circuit at π, the letter after π at position 0. y is the in-letter of the I circuit, the letter before π at j + 2, which ends the first I. The pair (in-letter of I, out-letter of I) is the one missing around π (L1). The language is closed under reversal (Prop 2.1.19) and π is a palindrome, so the missing pair is symmetric, and the in-letter and out-letter of I are equal. The out-letters of I and R differ, so y ≠ x. Hence no internal square exists. By L4 the minimal square is external with ρ_2 = r(L) = j + 2. ∎

On the Fibonacci word E = B = {F_n − 2}, which recovers Proposition 8.3.2 with a proof different from the source's induction. On [3, 3, 3, …] the external cuts are 2, 11, 41, 140, 467, 1547 below 2000, and the 11 intermediate bispecial lengths carry internal squares.

## Checks (computational evidence)

`check.py` reads everything off 60 000-letter prefixes by search, on the seven #133 slopes plus [0, 2, 3, 1, 1, …] (d_1 = 0) and [1, 4, 1, 1, 2, 2, …].

- C1: bispecial lengths < 5000 match P1. Below 400 a full factor-set scan confirms that all bispecials are prefixes. E matches {|s_k|} − 2, with the k ≥ 2 shift for d_1 = 0.
- C2: at every bispecial prefix < 2000 (14 to 22 levels per slope), the repeated loop, the return words, y_0 = R and the minimal and maximal R-run match P1.
- C3: R(n) for n ≤ 300 matches P2.
- C4: at every cut j < 1998, using lp.central as the oracle, the square is external iff j ∈ E, with ρ_2 = j + 2. The proof's two steps, x ≠ y and the prefix agreement at j + 2, also hold.

Mutants caught: M1′ (E = the m = 1 levels), M2 (jumps at e + 1), M3 (external at all of B) and M4 (R and I swapped). The frozen M1 is the law itself once negative lengths are dropped, so it is vacuous (LOG.md entry 2). Result: 0 failures (`check.out`).

## What is not shown

- No second reader.
- P3 is for c_α. On a general Sturmian word L4 still holds, but the external periods include intermediate lengths. A law for shifts T^m c_α in terms of the walk position of m is not attempted.
- The Morse–Hedlund paper is not read. P2 is proved without it and agrees with the formula as recalled.
- Episturmian and Arnoux–Rauzy words are not considered.
