+++
id = "law.unavoidable-set-structure"
kind = "law"
notation = "F(Y) the set of factors of words of Y; a simple set is {u} or u* for a word u; an n-section of a family {X_1, ..., X_m} of sets is an n-element set of words containing a factor of each X_i; sec_n(X_1, ..., X_m) the n-sections; U_n the unavoidable n-element sets over A = {a, b}; ~ the exchange of a and b"
standing = "source-stated (Theorem 1.6.16, Rosaz; Example 1.6.5; Problems 1.5.4-1.5.6); independently-proved (unavoidability of every 4-section of the two added families below); located defect (the printed F_4 of Example 1.6.17 is incomplete); computational-evidence (Example 1.6.17 with the repair, n <= 4, inside word-length windows (n = 4: length <= 6); Problem 1.5.5(1) for words of length <= 6; Problem 1.5.6 exactly)"
statement = "For each n the family of unavoidable n-element sets is a finite union of families of n-sections of simple families, and the least possible maximum number of simple sets is exactly n (Rosaz). Over two letters, U_2 and U_3 are the n-sections of the printed F_1, F_2, F_3; the printed F_4 misses the families {aa, b*, (ab)*, babb}, {aa, b*, (ab)*, bbab} and their exchanges, which cover 16 minimal unavoidable 4-sets of words of length <= 5 such as {aa, abb, bbbb, ababa}; with them added, U_4 coincides with the 4-sections for all words of length <= 6. Minimal unavoidable sets exist of every size n >= k; the only irreducible unavoidable 4-set up to exchange and reversal among words of length <= 6 is {aa, aba, abb, bbb}; Rosaz's 7-element set is unavoidable but every one-letter extension of one of its words makes it avoidable."
hypotheses = ["A finite, k = Card A >= 2", "U_n and Example 1.6.17 concern A = {a, b}; Theorem 1.6.16 holds over any finite alphabet", "families identify {w} with w (p. 34)"]
sources = [
  "acow; acow-ms; manuscript pp. 30, 33-35; ch. 1, sec. 1.6.1-1.6.2; Example 1.6.5, definitions of family, n-section, simple, dimension (p. 33), Examples 1.6.13-1.6.15, Theorem 1.6.16 with proof (p. 34), Example 1.6.17 (pp. 34-35)",
  "acow; acow-ms; manuscript pp. 37-38; problems numbered 1.5.2, 1.5.4, 1.5.5, 1.5.6 under the heading Section 1.5 (they concern sec. 1.6)",
  "acow; acow-ms; manuscript pp. 38-39; Notes: Theorem 1.6.16 and Problems 1.5.5, 1.5.6 attributed to Rosaz 1998, Problem 1.5.4 to Rosaz 1995, the Ehrenfeucht question that Problem 1.5.6 answers negatively; Schutzenberger 1964 for the first appearance of unavoidable sets",
]
dependencies = ["library/constructions/unavoidable-set-deciders.md", "library/laws/fine-wilf.md"]
evidence = ["research/word-structures/acow1-finite-infinite-words/LOG.md", "research/word-structures/acow1-finite-infinite-words/check_structure.py", "research/word-structures/acow1-finite-infinite-words/check_structure.out", "research/word-structures/acow1-finite-infinite-words/check_ex1617_gap.py", "research/word-structures/acow1-finite-infinite-words/check_ex1617_gap.out", "research/word-structures/acow1-finite-infinite-words/check_ex1617_gap_first_candidate.out", "research/word-structures/acow1-finite-infinite-words/check_examples.out"]
+++

# The structure of unavoidable sets of fixed cardinality

Manuscript pages of `acow-ms`; printed locators unknown. Unavoidability is decided by `library/constructions/unavoidable-set-deciders.md` (test 4 there), with derivations as the independent check.

## Sections and dimension (p. 33)

An n-section of a family F = {X_1, …, X_m} is an n-element set X of words with X ∩ F(X_i) ≠ ∅ for every i. Because replacing a word by a factor, or adding words, preserves unavoidability, an n-section of F is unavoidable as soon as every "worst" choice is, one word from each F(X_i). A family 𝒳 of n-sets has *finite dimension* when it is a finite union of families sec_n(X_{i,1}, …, X_{i,m(i)}) of sections of simple families, and its dimension is the least possible max m(i). Example 1.6.15: the one-element sets have infinite dimension, since no finitely many words have every word as a factor of one of their powers.

## Theorem 1.6.16 (Rosaz; p. 34)

*The family of unavoidable n-element sets has dimension exactly n.*

Argument as given. Let R_n(Y) be the n-sets X with X ∪ Y unavoidable. By induction R_n(Y) has dimension ≤ n. *Case 1:* there are n + 1 words u_i whose periodic two-sided words u_i^ζ are pairwise distinct and avoid Y. Every X ∈ R_n(Y) then contains a common factor of two of the u_i^ζ. These common factors form a finite set T, because for primitive non-conjugate u, v a common factor of u^ζ and v^ζ has length at most |u| + |v| − 2 (Fine and Wilf). So R_n(Y) = ⋃_{t ∈ T} {Z + t : Z ∈ R_{n−1}(Y + t)}. *Case 2:* at most n periodic orbits avoid Y, and R_n(Y) is the n-sections of {u_1*, …, u_k*} (Prop. 1.6.6). The lower bound uses a minimal unavoidable n-set (Example 1.6.5). The Fine–Wilf bound used in Case 1 holds for all 26198 pairs of primitive non-conjugate binary words of length ≤ 7, and 521 pairs attain it (`check_examples.out`).

## Minimal sets of every size (Example 1.6.5, p. 30)

Over {a, b}, X_n = {aa, aba, ab²a, …, ab^{n−2}a, b^{n−1}} is minimal unavoidable with n elements. Over k ≥ 3 letters, X_{n−k+2} ∪ (A − {a, b}) is minimal unavoidable with n elements. Verified for n = 2, …, 12 (binary) and k = 3, n = 3, …, 9.

## The binary families for n ≤ 4 (Example 1.6.17, pp. 34-35)

Printed: F_1 = {ε}; F_2 = {a, b*}, {a*, b}; F_3 = {aa, bb, (ab)*}, {aa, b*, bab}, {a*, b*, ab} and exchanges; F_4 = {aa, bbb, babbab, (ab)*}, {aa, bbb, babab, (abb)*}, {aa, b*, babab, bbabb}, {aaa, b*, bab, baab}, {a*, b*, bab, baa}, {a*, b*, bab, aab} and exchanges. The claim is U_n = ⋃_{i ≤ n} sec_n(F_i).

Exhaustive comparison over all n-sets of binary words (including ε) inside a length window (`check_structure.out`, `check_ex1617_gap.out`):

| n | window | unavoidable and a section | unavoidable, no section | section, avoidable |
|---|---|---|---|---|
| 2 | length ≤ 8 | 525 | 0 | 0 |
| 3 | length ≤ 6 | 9275 | 0 | 0 |
| 4 | length ≤ 5 | 55135 | **16** | 0 |

**Located defect.** The 16 uncovered sets are {aa, w, b^j, ababa} with w ∈ {abb, bba, babb, bbab} and j ∈ {4, 5}, and their exchanges. Each is unavoidable (confirmed by the greedy derivation test and by the periodic test up to period 14) and minimal. A direct argument for the first one: a two-sided word avoiding aa, abb and b⁴ has all a's isolated, every b-run after an a of length 1, and b-runs of length ≤ 3, so it is (ab)^ζ, which contains ababa. No printed family covers them; for example, ababa is not a factor of babab, nor of bbabb, and b⁴ is not a factor of bbb.

**Repair (candidate).** Add G = {aa, b*, (ab)*, babb}, its reversal G′ = {aa, b*, (ab)*, bbab}, and the exchanges of both. *Every 4-section of G is unavoidable (independently proved):* a 4-section containing ε or a contains {ε} or a set {a, b^j}, both unavoidable. Otherwise it contains aa, some b^j, a factor f of (ab)^ω and a factor of babb, and it suffices that {aa, b^j, f, babb} is unavoidable. In a two-sided word avoiding aa and babb every a is isolated and every b-run that follows an a has length 1. So either no a occurs and the word is b^ζ, which contains b^j, or the word ends with the right tail (ab)^ω, which contains f. G′ follows by reversal. A first candidate with ababa in place of (ab)* covered length ≤ 5 but left 48 sets uncovered at length ≤ 6, such as {aa, abb, bbbb, ababab} (`check_ex1617_gap_first_candidate.out`). The argument above shows why: any factor of (ab)^ω will do. With the four added families, every unavoidable 4-set of binary words is a section and every section is unavoidable: 55151 sets at length ≤ 5 and 413817 at length ≤ 6 (`check_ex1617_gap.out`). Whether Rosaz 1998 or the 2005 printing lists these families is unknown. The acow errata do not mention Example 1.6.17.

## Irreducible sets and the Ehrenfeucht question

- *Problem 1.5.5(1) (p. 38).* An unavoidable X is irreducible when it is minimal and, for each x ∈ X and each proper factor y of x, X − x + y is not minimal. Over all 4-sets of nonempty binary words of length ≤ 6, the only irreducible one up to exchange and reversal is {aa, aba, abb, bbb} (`check_structure.out`), as the problem states. Irreducibility of a set depends only on shorter words, so the window result is exact for sets with words of length ≤ 6.
- *Problem 1.5.6 (Rosaz; p. 38).* X = {aaa, bbbb, abbbab, abbab, abab, bbaabb, baabaab} is unavoidable (and minimal), and for every x ∈ X and letter c, both X − x + xc and X − x + cx are avoidable. Verified exactly, all 28 cases (`check_examples.out`). This answers negatively the Ehrenfeucht question (Notes, p. 39) of whether some one-letter extension always keeps an unavoidable set unavoidable.
- *Problem 1.5.4 (Rosaz 1995; p. 38), source-stated, not checked.* A finite X is a subset of a minimal unavoidable set iff it is separable, i.e. each x ∈ X is the only element of X occurring in some periodic two-sided word.
- *Problem 1.5.2 (p. 37), source-stated, not checked.* The order generated by uv < uxv (x ∈ X) is a well quasi-order iff X is unavoidable, a generalisation of Higman's theorem.
