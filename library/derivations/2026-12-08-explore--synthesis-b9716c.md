```toml
id = "synthesis-2026-12-08-pointwise-vs-collective-evaluation"
kind = "derivation"
notation = "A totally ordered; w = w_1...w_n; content c = (c_1, ..., c_k) a composition of n, S(c) = {c_1, c_1 + c_2, ..., c_1 + ... + c_{k-1}}; R(c) its rearrangement class; y the nondecreasing rearrangement. std(w) in S_n: sigma_i = rank of position i when positions are ordered by (w_i, i) (ties left to right); destd_c(sigma)_i = y_{sigma_i}. Des(sigma) = {i : sigma_i > sigma_{i+1}}, iDes(sigma) = Des(sigma^{-1}), iAsc = [n-1] minus iDes. std_R: ties right to left. std_C: equal letters a, whose block in y is [L+1, L+m], ranked in the cyclic position order L+1, ..., n, 1, ..., L. A statistic s is std-invariant if s(w) = s(std w); a word map T is std-equivariant if T preserves content and std(T w) = T(std w)."
standing = "C1-C3: proved here (standard quasisymmetric folklore; novelty not claimed). L (occurrence-tracking lemma): proved here. Corollaries: Phi and Schensted std-equivariance proved via L plus the source-stated iDes preservation of Phi on permutations (cow Problem 10.6.3, checked n <= 8 in library/constructions/cow10-fundamental-transformations.md) and the standard Schensted shape argument; exc std_C-invariance proved here. Classification of non-equivariant maps and non-invariant statistics: computational evidence (first counterexamples exhibited, so these negative statements are proved by the counterexamples). Conjugacy and omega skeletons: compositions of library/laws/ebwt-multi-necklace-first-return.md and library/constructions/bijective-bwt.md (both independently-proved, no second reader of this composition). Evidence: research/explore/synthesis-b9716c/ (check.out, check2.out, check3.out, mutants.out), all gated checks 0 failures except the frozen hypothesis H, refuted and kept. No second reader."
statement = "Words of length n factor as (skeleton, filling) in four ways in the library: ordinary standardisation (R(c) <-> {sigma : iDes sigma subset S(c)}), the omega-standardisation of Gessel (acow Thm 11.6.1), the Schensted pair (P, Q), and the standard permutation of a primitive necklace (an n-cycle). (C2) A content-preserving word map is computed by its permutation skeleton (std(T w) = T_S(std w)) iff T_S satisfies iDes(T_S sigma) subset iDes(sigma); the lift is then unique, T = destd_c o T_S o std, and if T_S is bijective it preserves iDes exactly. (C3) For std-invariant statistics, equidistribution on every rearrangement class of length n is equivalent to equidistribution on every class {sigma in S_n : iDes sigma = S}; so one permutation computation certifies a word law for every alphabet. (L) A word algorithm that compares a processed occurrence x with a later one a only through x <= a / x > a acts on std(w) exactly as on w; so cow's second fundamental transformation Phi and Schensted insertion are std-equivariant, and the word form of cow Theorem 10.6.2 (INV Phi = MAJ) is a corollary of the permutation case. The cow first fundamental transformation, acow phi and Psi, BBWT, the BWT and reversal are not std-equivariant (counterexamples 221 and 11); des, maj, inv are std-invariant and exc, den, imv are not. exc is invariant under the cyclic standardisation std_C, but its fibres are not of descent type, and den is not std_C-invariant: the Euler and maj-den laws on words do not reduce to permutations by this mechanism. BBWT is computed by its omega skeleton: std(BBWT w) = (r o sigma(w) o r)^{-1} in the position-to-rank convention, sigma the Gessel normalisation, r the reversal of [n]."
hypotheses = ["A totally ordered, words finite; compositions have positive parts (zero parts change nothing)", "C2 is stated for all compositions of a fixed n at once (the necessity argument uses the composition with S(c) = iDes sigma)", "L needs every comparison to be between an occurrence and a strictly later occurrence of the input, weak (<=) on the earlier side; it says nothing about maps that compare by global structure (Lyndon or increasing factorisations)", "den is computed with r = the largest letter on words and r = n on permutations (library/laws/maj-den-equidistribution.md cyclic intervals)"]
sources = [
  "cow; cow-ch10-scan; printed pp. 200-203, 212; sec. 10.6, Theorem 10.6.2, Problem 10.6.3; as recorded in library/constructions/cow10-fundamental-transformations.md and library/laws/cow10-rearrangement-laws.md",
  "acow; acow-ms; manuscript pp. 291-292, 309-313; ch. 10, secs. 10.0, 10.10-10.11; phi, Psi, exc, den; as recorded in library/laws/maj-den-equidistribution.md",
  "acow; acow-ms; manuscript pp. 147-149; ch. 5, sec. 5.2; Schensted insertion and the cross-section theorem; as recorded in library/laws/knuth-equivalence-cross-section.md",
  "acow; acow-ms; manuscript pp. 331-336; ch. 11, secs. 11.5-11.6, Theorem 11.6.1; as recorded in library/constructions/gessel-normalisation.md and library/constructions/bijective-bwt.md",
  "Synthesis evidence: research/explore/synthesis-b9716c/ (LOG.md, common.py, check.py, check2.py, check3.py, mutants.py and their .out files, findings.tsv)"
]
dependencies = ["library/constructions/cow10-fundamental-transformations.md", "library/laws/cow10-rearrangement-laws.md", "library/laws/maj-den-equidistribution.md", "library/laws/knuth-equivalence-cross-section.md", "library/constructions/schensted-insertion.md", "library/constructions/gessel-normalisation.md", "library/constructions/bijective-bwt.md", "library/laws/ebwt-multi-necklace-first-return.md", "library/laws/acow10-q-counting-and-equidistribution.md"]
```

# Pointwise against collective evaluation: skeletons, fillings and standardisation

## The question

When can a word transformation, or the distribution of a statistic over a class, be computed by enumerating whole fibres instead of evaluating word by word? The library already contains four instances of one shape, recorded separately and never compared: a word of length n is the same thing as a **skeleton** (a permutation, a tableau pair or a cycle) together with a **filling** whose admissibility is read off one descent-type set of the skeleton. A transformation is collectively evaluable along a skeleton exactly when it acts on the skeleton alone and keeps the admissibility set. This record proves that criterion for ordinary standardisation, sorts the library's maps by it, and records where it fails and why.

| skeleton | words <-> pairs | filling admissible iff | library record |
|---|---|---|---|
| ordinary std | w <-> (std w, c) | iDes(std w) subset S(c) | (C1 below) |
| omega-std (Gessel) | w <-> (sigma(w), s) | s strictly descends at each descent of sigma (acow Thm 11.6.1) | gessel-normalisation |
| Schensted | w <-> (P, Q) | P semistandard of shape sh Q | knuth-equivalence-cross-section |
| conjugacy | primitive necklace <-> (n-cycle pi, c) | iDes(pi) subset S(c) | ebwt-multi-necklace-first-return |

## C1. Standardisation fibres (proved here; standard)

Fix a composition c of n. For w in R(c), destd_c(std w) = w, because the positions of rank c_1 + ... + c_{a-1} + 1 up to c_1 + ... + c_a carry the letter a. So std is injective on R(c). Within a letter block the ranks increase left to right, so if k and k + 1 lie in the same block, sigma^{-1}(k) < sigma^{-1}(k + 1), i.e. k is not in iDes(sigma). Hence iDes(std w) subset S(c). Conversely, if iDes(sigma) subset S(c), then w = destd_c(sigma) has content c and its equal letters carry increasing ranks left to right, so std w = sigma. Check K1: 256 classes, n <= 8, 0 failures.

## C2. The lifting criterion (proved here)

*Statement.* Let T_S : S_n -> S_n. A map T on words of length n that preserves content and satisfies std(T w) = T_S(std w) exists iff iDes(T_S sigma) subset iDes(sigma) for every sigma. It is then unique, T(w) = destd_c(T_S(std w)). If T_S is a bijection, then iDes(T_S sigma) = iDes(sigma) and T is a bijection of every R(c).

*Proof.* Necessity: given sigma, choose the composition c with S(c) = iDes(sigma) and set w = destd_c(sigma), so std w = sigma by C1. T w has content c, so by C1 iDes(T_S sigma) = iDes(std T w) subset S(c) = iDes(sigma). Uniqueness: a word is determined by its standardisation and content (C1). Sufficiency: define T by the formula; iDes(T_S std w) subset iDes(std w) subset S(c), so by C1 std(T w) = T_S(std w). For bijective T_S, summing |iDes| over S_n gives the same total on both sides, so each inclusion is an equality; then T_S maps {iDes subset S(c)} onto itself and T is a bijection of R(c).

So a word map either carries no information beyond a permutation map, or it does not lift at all: there is no third case.

## L. Occurrence tracking (proved here)

*Lemma.* Let an algorithm read w left to right and, whenever it compares two letters, compare an occurrence x already read with the occurrence a being read, through x <= a or x > a only, moving occurrences according to the answers. Then on std(w) it performs the same moves, and its output on std(w) is the rank sequence of its output on w.

*Proof.* With ties ranked left to right, an earlier occurrence x and a later occurrence a satisfy x <= a iff rank(x) < rank(a). Induction on the number of comparisons.

*Consequences.*
- **Phi (cow sec. 10.6).** Phi(va) = gamma_a(Phi(v)) a compares the letters of Phi(v), all earlier, with the new last letter a by x <= a. By L, Phi(std w) is the rank sequence of Phi(w). This rank sequence is std(Phi w) iff equal letters keep their left-to-right order in Phi(w), which by C1 holds iff iDes(Phi(std w)) subset S(c). That follows from iDes(Phi sigma) = iDes(sigma), the source-stated cow Problem 10.6.3 (checked n <= 8 in the cow10 record). So Phi on words is the unique lift (C2) of Phi on permutations. Since INV and MAJ are std-invariant, INV Phi(w) = INV Phi(std w) = MAJ std(w) = MAJ w: the word form of cow Theorem 10.6.2 is a corollary of its permutation case.
- **Schensted.** Row insertion bumps the leftmost y > x, with y earlier than x; by L, P(std w) is the rank-labelled P(w) and Q(w) = Q(std w). The shape argument (equal letters form a horizontal strip and so appear left to right in the reading word) gives std-equivariance of the reading word of P. Since i is a descent of w iff i + 1 lies in a strictly lower row of Q(w), maj w = maj Q(w).

Both positive results of K2 (Phi; the Schensted reading word) are explained by L. K4 checks Q(w) = Q(std w), P(w) = destd P(std w) and maj w = maj Q(w) on all 7 648 words of W (3 letters to length 7, 4 letters to length 6).

## C3. The Mobius reduction (proved here; standard)

*Statement.* Let s, t be std-invariant statistics (possibly vector-valued). Then s and t are equidistributed on every rearrangement class of length n iff, for every S subset [n-1], they are equidistributed on {sigma in S_n : iDes sigma = S}.

*Proof.* By C1 and invariance, Dist_{R(c)}(s) = sum over S subset S(c) of Dist_{iDes = S}(s). Every subset of [n-1] is S(c) for exactly one composition, so the class distributions are the zeta transform of the refined ones on the Boolean lattice, and Mobius inversion recovers them. Check K3: 127 class sums and 635 Mobius recoveries for des, maj, inv, (des, maj), (des, inv); 0 failures.

*Use.* A finite computation on S_n, refined by iDes, certifies a word law for **every** alphabet size at that length. The cow10 record's INV/MAJ checks over 3 letters to length 8 and 4 letters to length 7 are subsumed by the S_8 iDes-refined check, which covers every rearrangement class of length 8. C3 says nothing about statistics that are not std-invariant.

## Classification of library maps and statistics (K2, K3: computed)

| map | std-equivariant on W | iDes(T sigma) subset iDes(sigma) on S_n, n <= 7 | first failure |
|---|---|---|---|
| Phi (cow 10.6) | yes | yes | (proved via L) |
| Schensted reading word of P | yes | yes | (proved via L) |
| FFT w-hat (cow 10.5) | no | no (n = 3: 231 -> 321) | 221 -> 221, 231 -> 321 |
| acow phi = T(., Com_CF) | no | no | 221 |
| acow Psi = T(., Com_H) | no | no | 221 |
| BBWT | no | no (n = 2) | 11 -> 11, 12 -> 21 |
| BWT last column T | no | no | 11 |
| reversal | no | no | 11 |

All negative entries are proved by their counterexamples, and none violates C2's necessity. The witness 221 is the same word the cow10 construction record gives as the smallest word whose increasing factorisation differs from the Lyndon factorisation for the reversed order: FFT and phi compare letters by factorisation structure, not by later-against-earlier comparisons, so L does not apply.

Statistics: des, maj, inv are std-invariant (a strict comparison of an earlier with a later position agrees with the comparison of their ranks). exc, den and imv are not: 221 has exc 1 and den 2, while std = 231 has exc 2 and den 3; 11 has imv 1, std = 12 has imv 0. (imv = inv + sum of binomial(c_a, 2), a class constant, so imv is std-invariant up to a constant on each class.)

## Where collective evaluation by standardisation fails: exc and den

The Euler law exc ~ des and the maj-den law (exc, den) ~ (des, maj) (library/laws/maj-den-equidistribution.md, library/laws/cow10-rearrangement-laws.md) involve statistics that are not std-invariant, so C3 does not apply to them.

- **Refuted (frozen hypothesis H).** Ranking ties right to left does not repair this: 11 has exc 0 and std_R = 21 has exc 1. The refined permutation identity ((exc, den) on iDes = [n-1] minus S against (des, maj) on iDes = S) fails from n = 2 (K7, 253 of 255 sets).
- **Proved: exc is std_C-invariant.** Rank the occurrences of a letter a, whose block in y is [L+1, L+m], in the cyclic order L+1, ..., n, 1, ..., L. An occurrence at i <= L has y_i < a and rank >= L + 1 > i: an excedance on both sides. The j-th occurrence at a position i > L (left to right) has y_i >= a, so it is not an excedance, and i >= L + j = its rank, so it is not an excedance of std_C w either. Other letters are separated by the block bounds. Check K9: 7 648 words, 0 failures.
- **But the std_C fibres are not of descent type.** std_C is injective on each R(c) (255 classes), but its image equals {iDes subset S(c)} for only 21 of 63 compositions with n <= 6, and {iAsc subset S(c)} for 6 of 63: the tie order depends on the block position L, that is, on the content. So exc is collectively evaluable per class, not by one permutation computation refined by a descent set.
- **Refuted: den is not std_C-invariant** (2211: den 4; std_C = 3412: den 3; 2 561 failures on W).

So the word forms of the Euler and maj-den laws carry genuine word-level information under every standardisation tried here; whether some content-free standardisation makes (exc, den) invariant is **unknown**.

## Conjugacy and omega skeletons (compositions, checked)

- **Necklaces.** For a primitive necklace w of content c, std(BWT w) is an n-cycle and destd_c returns BWT w (K5: 75 886 necklaces). With C1, the number of primitive necklaces of content c is #{n-cycles pi : iDes(pi) subset S(c)} (255 classes, n <= 8). By C3's Mobius step, the number of n-cycles with iDes exactly S is the Mobius inverse of necklace counts by content: Gessel-Reutenauer's count by descent set and the necklace count by content are one table read two ways. The mutant replacing iDes by Des survived: sigma -> sigma^{-1} preserves cycle type and swaps Des with iDes, so both counts agree for every S.
- **BBWT.** BBWT is not std-equivariant, but it is a function of its omega skeleton: with this record's position-to-rank std, std(BBWT w) = (r o sigma(w) o r)^{-1} on all 7 647 nonempty words of W, and (sigma(w), content) is injective (K6). This is the bijective-bwt record's identity in the inverse convention. So BBWT is evaluated collectively over omega-std fibres, which acow Thm 11.6.1 describes as descent-compatible fillings, but not over ordinary std fibres: the two standardisations break ties differently (by position against by omega-powers of Lyndon conjugates), and 11 already separates them.

## Summary: when collective evaluation is available

1. **Pick the skeleton whose tie-break the map uses.** A map that compares only earlier against later occurrences (Phi, Schensted) uses positional tie-breaking (L); a map that compares conjugates by omega-powers (BBWT, the eBWT) uses Gessel's; a map that compares letters against their sorted position (exc) uses a content-dependent cyclic one.
2. **Check that the skeleton map preserves admissibility** (C2: iDes inclusion for ordinary std). Then the word map is the unique lift and carries nothing beyond its permutation.
3. **For statistics, check invariance under the same skeleton** and use the Mobius reduction (C3) when the fibres are of descent type. When they are content-dependent (exc under std_C), evaluation is per class, not per descent set.
4. **Class-constant maps** (the BWT on a conjugacy class, P on a Knuth class) are evaluated once per class; their image is enumerated through the skeleton (n-cycles with iDes subset S(c); SYT of the shape, with sum over R(c) of q^maj = sum_lambda K_{lambda,c} sum_{Q in SYT(lambda)} q^{maj Q}, K4: 127 classes).

## Boundaries

Empty and one-letter words: all maps fix them and every statement holds trivially (n = 0 is included in K1). One-letter alphabet: R(c) is a point, std is the identity permutation, and C1-C3 are trivial. Novelty is not claimed for C1-C3, the Kostka sum or the necklace count, which are standard; the contributions are L as a uniform reason for the library's equivariant maps, the classification, the exc/den obstruction and the cross-record identifications. No second reader.

## Evidence

research/explore/synthesis-b9716c/: LOG.md (three freezes and their results, including the refuted H and the equivalent mutant), common.py, check.py -> check.out (K1-K6), check2.py -> check2.out (K7-K8), check3.py -> check3.out (K9), mutants.py -> mutants.out, findings.tsv.
