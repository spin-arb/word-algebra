+++
id = "law.sesquipower-unavoidability"
kind = "law"
notation = "M(k,n): least length forcing a factor that is a sesquipower of order n over k letters; Z(k,n): the same for a non-erasing image of the Zimin word Z_n; N(k,p,n): least length forcing over an ordered k-letter alphabet a factor u^p (u nonempty) or a factor w_1...w_n with (w_i) an n-sequence of Lyndon words, w_1 > ... > w_n; N_S(k,p,n): the same with the second alternative weakened to an n-divided factor (Shirshov)"
standing = "source-stated (Theorem 4.1.2, Propositions 4.3.1-4.3.3, Lemma 4.3.4, Theorems 4.4.4, 4.4.5 and the finiteness conditions of sec. 4.5); independently-proved (M(k,1), M(k,2), Z(k,2) in closed form; N_S <= N and M <= Z); computational-evidence (exact small values by exhaustive search, with an independent brute-force confirmation of every value whose search space allows it)"
statement = "Every long enough word over k letters has a factor that is a sesquipower of order n (Theorem 4.1.2). Every long enough word over an ordered k-letter alphabet has a p-th power factor or a factor whose bi-ideal canonical factorisation is a decreasing n-division into Lyndon words (Theorem 4.4.5, strengthening Shirshov). Exact small thresholds: M(2,3) = 13, Z(2,3) = 29, N(2,3,3) = 61, N(3,2,3) = 90 against N_S(2,3,3) = 8 and N_S(3,2,3) = 8. Requiring the Lyndon bi-ideal form makes the Shirshov threshold larger by an order of magnitude in these cases."
hypotheses = ["finite alphabets; for N and N_S the alphabet is totally ordered and the order matters (no renaming symmetry)", "sesquipowers allow empty middles g_i; Z(k,n) uses non-erasing morphisms (strict bi-ideal sequences), see library/constructions/bi-ideal-sequences.md"]
sources = [
  "acow; acow-ms; manuscript p. 121; ch. 4, sec. 4.1; Theorem 4.1.2 (existence of M(k,n)), derived from Proposition 3.1.4",
  "acow; acow-ms; manuscript pp. 124-126; ch. 4, sec. 4.3; infinite sesquipowers, Proposition 4.3.1 (recurrent iff sesquipower), Proposition 4.3.2, Proposition 4.3.3 (bound D(n) for uniformly recurrent words), p-power-free and omega-power-free, Lemma 4.3.4, Problem 4.3.2 (p. 140)",
  "acow; acow-ms; manuscript pp. 128-131; ch. 4, sec. 4.4; Theorem 4.4.4 and Theorem 4.4.5 with proof by Koenig's lemma",
  "acow; acow-ms; manuscript pp. 131-139; ch. 4, sec. 4.5; canonical representatives, Lemmas 4.5.1, 4.5.2, Proposition 4.5.3, Theorems 4.5.4, 4.5.5 (permutation property), Proposition 4.5.6, Lemma 4.5.7, Theorem 4.5.8 (iteration property C(2,m)), Theorem 4.5.9 (strong periodicity), Theorem 4.5.10 (minimal condition on principal bi-ideals)",
  "acow; acow-ms; manuscript pp. 142-143; ch. 4, Notes (attributions)",
]
dependencies = ["library/constructions/bi-ideal-sequences.md", "library/constructions/lyndon-descent-derivation.md", "library/constructions/zimin-reduction.md"]
evidence = ["research/factorisation-and-periodicity/bi-ideal-sesquipowers/LOG.md", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/thresholds.py", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/runs/", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/crosscheck.py", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/crosscheck.out", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/witness_check.out", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/witness_check2.out"]
+++

# Unavoidability of sesquipowers and the strengthened Shirshov theorem

Printed-edition locators are unknown; manuscript pages are `acow-ms` running heads. Definitions of bi-ideal sequences, canonical factorisations and n-divisions are in library/constructions/bi-ideal-sequences.md.

## Source-stated results (paraphrased)

**Theorem 4.1.2 (p. 121).** For every k and n there is M(k,n) such that every word of length at least M(k,n) over k letters contains a sesquipower of order n as a factor. The source derives it from the unavoidability of Z_n (Proposition 3.1.4), which is enough, since a non-erasing image of Z_n is a sesquipower.

**Infinite sesquipowers (pp. 124-126).** An infinite word is a sesquipower when it is the limit of an infinite bi-ideal sequence. *Proposition 4.3.1:* a one-sided infinite word is recurrent iff it is a sesquipower. *Proposition 4.3.2:* a recurrent eventually periodic word is periodic. *Proposition 4.3.3:* in a uniformly recurrent t, there is D(n), with D(1) = r_t(1) and D(n) = r_t(D(n−1)+1) + D(n−1), where r_t is the recurrence index. Every factor w with |w| ≥ D(n) and wa a factor then ends with the n-th term of a bi-ideal sequence whose f_1 and middles all begin with a. *Lemma 4.3.4:* a uniformly recurrent word is periodic or ω-power-free. Problem 4.3.2 gives an ω-power-free word with p-th powers for every p.

**Theorem 4.4.4 (p. 128).** An ω-power-free one-sided infinite word over a finite ordered alphabet has, for every n > 1, a factor that is the n-th term of a bi-ideal sequence whose canonical factorisation is an n-division into Lyndon words w_1 > ⋯ > w_n. The proof is the construction in library/constructions/lyndon-descent-derivation.md.

**Theorem 4.4.5 (p. 131).** For all k, p, n there is N(k,p,n) such that every word of length ≥ N(k,p,n) over an ordered k-letter alphabet has a factor u^p with u ≠ ε, or a factor as in Theorem 4.4.4. The proof: the words with neither property form a factor-closed set; if it were infinite, Kőnig's lemma would give an infinite word in it, which either has a p-th power or is p-power-free and hence ω-power-free, and Theorem 4.4.4 applies. This strengthens Shirshov's theorem, where the factor is only required to be n-divided (Notes, p. 142).

**Finiteness conditions for finitely generated semigroups (sec. 4.5, pp. 131-139).** The canonical representative of an element is its least preimage in radix order. The canonical representatives of a factor-closed set form a factor-closed language (Lemma 4.5.1), and an infinite factor-closed set of elements has a uniformly recurrent word all of whose factors are canonical (Lemma 4.5.2). Its bi-ideal prefixes map to a bi-ideal sequence of pairwise distinct elements (Proposition 4.5.3). With these:

- *Theorem 4.5.4 (p. 134; Restivo–Reutenauer).* A finitely generated periodic semigroup is finite iff it is permutable. *Theorem 4.5.5:* it suffices that every n-sequence of the semigroup is permutable. The proof applies Theorem 4.4.4 to the irreducible uniformly recurrent word, which is ω-power-free by periodicity and Lemma 4.3.4. A nontrivial rearrangement with the same value then contradicts irreducibility, because the canonical factorisation is an n-division.
- *Proposition 4.5.6, Lemma 4.5.7, Theorem 4.5.8 (pp. 135-137).* A finite semigroup satisfies the iteration property C(n, m) for m = |S| + 1. C(n, m) with n ≠ 1 implies periodicity, and a finitely generated semigroup is finite iff it satisfies C(2, m) for some m. The right-iteration property D(2, m) is therefore also a finiteness condition.
- *Theorem 4.5.9 (p. 138; Simon).* For finitely generated S, the following are equivalent: S finite; S ∖ E(S) finite; S strongly periodic. The proof uses Ramsey's theorem with m = R(2; 3, p+1) − 1, where p = |S ∖ E(S)|.
- *Theorem 4.5.10 (p. 139; Coudrain–Schützenberger).* A finitely generated semigroup with the minimal condition on principal bi-ideals and all subgroups finite is finite. Proposition 4.5.3 supplies a strictly descending chain of principal bi-ideals s_n S¹ s_n.

These are recorded as source-stated pointers; no semigroup computation was done here.

## Exact small thresholds (computational evidence)

Method (`thresholds.py`): depth-first extension search. A word is pruned as soon as some suffix has the forbidden property, which is exact because every factor is a suffix of a prefix. For M and Z, letters are introduced in order of first occurrence (exact by renaming symmetry). For N and N_S all letters are tried, since the order matters. A threshold is reported only when the search terminates, and it equals the longest survivor's length + 1. Independent confirmation (`crosscheck.py`) recomputes the property from the definitions in `sesq.py`: brute-force permutations, explicit canonical factorisations, Lyndon test by suffixes. It checks that some word of length T − 1 avoids it and every word of length T has it, by full enumeration. Where full enumeration is too large, `witness_check.py` confirms only the lower bound (the survivor really avoids the property); the upper bound then rests on the single search.

| quantity | value | witness of length value − 1 (avoids) | confirmation |
|---|---|---|---|
| M(k,1) | 1 | — | trivial |
| M(k,2) | k + 1 | a₁a₂⋯a_k | proof below; enumeration k = 2, 3 |
| M(2,3) | 13 | abababbbaaab | enumeration |
| Z(k,2) | 2k + 1 | a₁a₁a₂a₂⋯a_ka_k | proof below; enumeration k = 2, 3 |
| Z(2,3) | 29 | aabaabaabbabbabbbbbbaaaaaabb | search; survivor checked |
| N(2,3,2) | 7 | bbaabb | enumeration |
| N(2,4,2) | 10 | bbbaaabbb | enumeration |
| N(2,3,3) | 61 | abbabbababbabbaabbabbababbabbaabaababaabbaabbabbababbabbaabb | search; survivor checked |
| N(2,2,n), n ≥ 2 | 4 | bab | enumeration (n = 4); binary square-free words have length ≤ 3 |
| N(3,2,2) | 8 | cbcacbc | enumeration |
| N(3,3,2) | 15 | ccbbccaaccbbcc | search; survivor checked |
| N(3,2,3) | 90 | (89 letters, `runs/shirshov-bi_3_3_2.txt`) | search; survivor checked |
| N_S(2,3,2) | 5 | aabb | enumeration |
| N_S(2,4,2) | 7 | aaabbb | enumeration |
| N_S(2,3,3) | 8 | aabbabb | enumeration |
| N_S(2,4,3) | 11 | aaabbbabbb | enumeration |
| N_S(2,3,4) | 14 | aabaababbabba | enumeration |
| N_S(3,2,2) | 4 | abc | enumeration |
| N_S(3,3,2) | 7 | aabbcc | enumeration |
| N_S(3,2,3) | 8 | abcacbc | enumeration |

Capped searches (600 s wall each, shared CPU; lower bounds only, upper bounds `unknown`):

| quantity | lower bound | survivor | survivor checked by definitions |
|---|---|---|---|
| M(3,3) | ≥ 41 | `runs/sesq_3_3.txt` | yes (`witness_check2.out`) |
| M(2,4) | ≥ 191 | `runs/sesq_2_4.txt` | yes |
| Z(3,3) | ≥ 112 | `runs/zimin_3_3.txt` | yes |
| N(2,4,3) | ≥ 165 | `runs/shirshov-bi_2_3_4.txt` | yes |
| N(2,3,4) | ≥ 3801 | `runs/shirshov-bi_2_4_3.txt` | no (too long for the definitional checker); against N_S(2,3,4) = 14 |

The alphabet order is a < b < c. Run files are named `runs/MODE_k_n_p.txt`, with arguments in the order k, n, p.

*Closed forms (independently proved).* M(k,1) = 1. A sesquipower of order 2 lies in uA*u, so its first letter occurs twice. Conversely a repeated letter a…a is itself one, so M(k,2) − 1 is the longest word without a repeated letter, which is k. A non-erasing image of Z_2 = x_1x_2x_1 contains a letter occurring twice with a nonempty gap, and conversely aaa or a v a (v ≠ ε) is such an image. So the avoiding words are those in which every letter forms a single run of length ≤ 2, and the longest has length 2k.

*Comparisons.* N_S(k,p,n) ≤ N(k,p,n) always, since a factor as in (ii) is n-divided. The table shows the gap growing with n: at (2,3,2) the values are 5 vs 7, at (2,3,3) 8 vs 61, at (3,2,3) 8 vs 90, and at (2,3,4) 14 vs at least 3801. M(k,n) ≤ Z(k,n) always. Over two letters, M is 3 vs Z 5 at n = 2 and 13 vs 29 at n = 3. Reduction for N: by the decrease lemma (library/constructions/bi-ideal-sequences.md), condition (ii) is equivalent to a bi-ideal sequence of order n ending at the factor whose canonical factors are all Lyndon and whose first middle g_1 is nonempty. The search uses this form.

Not established: no general formula for M, Z or N is claimed. Values beyond the table are `unknown`, including any comparison with published bounds, since no literature values were consulted.
