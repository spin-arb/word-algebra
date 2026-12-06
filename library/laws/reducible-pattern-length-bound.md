+++
id = "law.reducible-pattern-length-bound"
kind = "law"
notation = "p a pattern with n = |alph(p)| variables; Z_n the Zimin word (Z_0 = eps, Z_{n+1} = Z_n a_n Z_n); I(x, q) = x q_1 x q_2 x ... q_m x for a word q = q_1...q_m not containing x; R_n the set of reducible patterns in first-occurrence normal form with exactly n variables"
standing = "independently-proved (bound, uniqueness of the extremal pattern, generation principle); source-stated (the bound's consequence, Corollary 3.2.11, with a different argument); computational-evidence (counts of R_n for n <= 5); conjecture (top-length counts)"
statement = "A reducible pattern with n variables has length at most 2^n - 1, with equality exactly for the pattern I(x, q) built from a reducible q of length 2^(n-1) - 1 on n - 1 variables, that is for Z_n up to renaming of variables. Hence a pattern with n variables and length at least 2^n is irreducible, so avoidable (Theorem 3.2.1). Reducible patterns are generated exactly by inserting a set F of fresh letters into distinct gaps of a smaller reducible pattern and keeping those F that are free; this gives |R_n| = 1, 1, 2, 14, 438, 55572 for n = 0, ..., 5."
hypotheses = ["patterns over a countable variable set; reduction as in library/constructions/zimin-reduction.md", "n >= 0"]
sources = [
  "acow; acow-ms; manuscript p. 108; ch. 3, sec. 3.2.3; Corollary 3.2.11 (length at least 2^n implies avoidable, proved there from Corollary 3.2.10 by splitting at a once-occurring variable)",
  "acow; acow-ms; manuscript p. 102; ch. 3, sec. 3.2.1; Theorem 3.2.1 and the definitions used below",
]
dependencies = ["library/constructions/zimin-reduction.md"]
evidence = ["research/equations-and-constraints/zimin-avoidability/LOG.md", "research/equations-and-constraints/zimin-avoidability/enumerate_reducible.py", "research/equations-and-constraints/zimin-avoidability/h2h3.txt"]
+++

# Length of reducible patterns and their complete enumeration

Printed-edition locators are unknown. Definitions of free set, reduction and reducible are in `library/constructions/zimin-reduction.md`. All proofs below use only those definitions, not Theorem 3.2.1.

## Statement

**Theorem (independently proved).** Let p be reducible with n variables. Then |p| ≤ 2^n − 1. Equality holds exactly when p = I(x, q) for a variable x not in q and a reducible q on the other n − 1 variables with |q| = 2^(n−1) − 1. By induction the only such pattern in first-occurrence normal form is Z_n (with the variables renamed in order of first occurrence).

**Corollary (conditional on Theorem 3.2.1).** A pattern with n variables and |p| ≥ 2^n is avoidable. The source states and proves this as Corollary 3.2.11 on manuscript p. 108 by induction, splitting a pattern at a variable that occurs once. The route here is different and gives the extremal pattern as well.

## Proof

*Isolation.* Let F be free for p and q = δ_F(p), of length m. By the isolation lemma of the construction record, no two F-letters are adjacent in p. Every occurrence of an F-letter lies in one of the m + 1 gaps of q (before the first letter, between two letters, after the last), and each gap holds at most one occurrence. So p has at most m + 1 occurrences of F-letters and |p| ≤ 2m + 1, with equality exactly when every gap of q holds one F-letter.

*Bound by induction on n.* n = 0: the only reducible pattern is the empty one, of length 0 = 2^0 − 1. For n ≥ 1, a reducible p has a free set F with q = δ_F(p) reducible and exactly n − |F| ≤ n − 1 variables, since every non-deleted variable still occurs. By induction |q| ≤ 2^(n−|F|) − 1 ≤ 2^(n−1) − 1, so |p| ≤ 2(2^(n−1) − 1) + 1 = 2^n − 1.

*Equality.* Equality forces |F| = 1, say F = {x}, |q| = 2^(n−1) − 1, and every gap of q to hold one x: p = I(x, q). Conversely, for any q not containing x, the letter x is free in I(x, q): the factors of I(x, q) are x q_i and q_i x, so the neighbours of x^L are the vertices q_i^R and the neighbours of x^R are the q_i^L, and the components of x^L and x^R are separated (an edge never joins q_i^L to q_j^R). Deleting x returns q. So I(x, q) is reducible if q is.

*The extremal pattern is Z_n.* With s the shift a_i ↦ a_{i+1}, Z_1 = a_0 = I(a_0, ε). For the step note I(x, u c v) = I(x, u) c I(x, v) when c ≠ x does not occur in u or v. Then Z_{n+1} = Z_n a_n Z_n = I(a_0, sZ_{n−1}) a_n I(a_0, sZ_{n−1}) = I(a_0, sZ_{n−1} a_n sZ_{n−1}) = I(a_0, sZ_n). By induction the extremal reducible pattern with n variables is unique up to renaming, namely Z_n. ∎

## Complete enumeration (generation principle, independently proved)

**Generation.** p is reducible with n ≥ 1 variables iff there is a free F for p with δ_F(p) reducible, and p is then obtained from q = δ_F(p) by choosing for each of the |F| new letters a nonempty set of gaps of q, the sets pairwise disjoint (each gap gets at most one letter, by the isolation lemma), and inserting. Conversely, an insertion of this form gives a reducible pattern exactly when F is free in the result; freeness is a finite check. Normal-form representatives of R_n are collected over all |F| = 1, …, n. This enumerates R_n completely from R_0, …, R_{n−1}.

**Computed (computational-evidence, exact enumeration by this principle, `enumerate_reducible.py`).**

| n | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| \|R_n\| | 1 | 1 | 2 | 14 | 438 | 55572 |
| longest length | 0 | 1 | 3 | 7 | 15 | 31 |

Length distributions: R_3 has 1, 3, 5, 4, 1 patterns of lengths 3 to 7; R_4 has 1, 6, 22, 61, 89, 91, 74, 49, 28, 12, 4, 1 of lengths 4 to 15; R_5 has 1, 10, 61, 292, 1076, 2529, … of lengths 5, 6, … up to a single pattern of length 31 (full tables in the investigation output). Cross-checks: every enumerated pattern was independently tested reducible by the recursive search, with zero disagreements for n ≤ 5; for n ≤ 3 the enumerated set equals the set obtained by filtering all patterns with exactly n variables and at most 6, 10, 12 letters (n = 1, 2, 3) by the recursive search; for n = 4, all 344 reducible 4-variable patterns of length at most 10 found by direct filtering equal the 344 of length at most 10 in the enumeration. The unique pattern at each maximal length 2^n − 1 is Z_n, matching the Theorem.

## Observation (conjecture, not proved)

The number of reducible patterns of length 2^n − 1 − d for n ≥ 4 is 1, 4, 12, 28 for d = 0, 1, 2, 3 (n = 4 and n = 5 agree); at d = 4 the counts are 49 (n = 4) and 60 (n = 5). Whether the top-length counts stabilise in n is unknown.

## Not established here

Completeness of the reducibility test rests on the source's Theorem 3.2.1. The enumeration says nothing about how many reducible patterns exist for n ≥ 6. No relation to the order of the avoidability index is claimed.
