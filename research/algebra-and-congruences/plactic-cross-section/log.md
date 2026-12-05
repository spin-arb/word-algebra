# Plactic cross-section: investigation log

Investigation `algebra-and-congruences--plactic-cross-section`, mechanism `acow:ch5:plactic-knuth-schensted`. Append-only.

## 2026-12-05 20:15 UTC: frozen question, sources, budget and rule

**Question.** Which observations of words descend through the Knuth (plactic) congruence, and why does the Schensted tableau give a cross-section of the quotient? Output: three records (structure, construction, law) with independently written proofs, plus an exhaustive finite check, plus a table of observations that do and do not descend, each non-descent backed by an explicit counterexample.

**Source.** `acow` / `acow-ms` (sha256 of `livre.ps.gz` 24d07369…abd8e and of `livre.ps` 8b0beed1…20218 both re-checked on retrieval today), chapter 5, manuscript pp. 144–172, PostScript page ordinals 154–183 (navigation.tsv). Printed 2002 locators unknown. Items read: 5.1 (Schensted insertion, Theorem 5.1.1), 5.2 (Theorem 5.2.1, Definition 5.2.2, Propositions 5.2.3–5.2.4, Theorem 5.2.5), 5.3 (Theorem 5.3.1, Corollary 5.3.2, Theorem 5.3.3, Lemmas 5.3.4–5.3.6, Corollary 5.3.7, Theorem 5.3.10, Corollary 5.3.11), 5.4 (Lemma 5.4.4 only), Problems 5.2.1 and 5.2.4, chapter notes. Sections 5.4–5.6 otherwise only scanned for headings; nothing is asserted about them.

**Hypotheses entertained (not obligations).** (H1) Restriction to an alphabet interval is a monoid morphism of plactic monoids; restriction to a non-interval subalphabet is not. (H2) Reversal does not descend, but reversal composed with order reversal does. (H3) On two letters the plactic monoid embeds in (evaluation) x (bicyclic monoid), making precise the "monoid of parentheses" remark in 5.0.

**Frozen rule for the computation (fixed before running it).** Alphabets n = 1..4 with every length m such that n^m <= 70 000 (n=2: m<=12; n=3: m<=9; n=4: m<=8; n=1: m<=12). Pass only if all of the following hold with zero exceptions:
C1 Knuth classes (closure under the two relations at every position) equal the fibres of P.
C2 P(w) is a tableau, P(P(w)) = P(w), each class contains exactly one tableau.
C3 Greene: for m<=9, n<=3, l_k(w) and l'_k(w) (brute force over subsets, via Dilworth/Mirsky) equal partial sums of the shape and its conjugate.
C4 (P,Q) is injective, Q is a standard tableau of the shape of P, the explicit inverse reconstructs w, and each class has hook-length f^lambda elements.
C5 Q(s) = P(s^-1) for all permutations in S_n, n<=8.
C6 interval restrictions descend; some non-interval restriction fails (record counterexample).
C7 reversal-with-complement descends; plain reversal fails for n>=2 (counterexample); P(rev s) is the transpose of P(s) for s in S_n, n<=8.
C8 column reading of every tableau enumerated is congruent to it.
C9 number of tableaux of length k over n letters equals the coefficient of z^k in (1-z)^-n (1-z^2)^-(n(n-1)/2).
C10 the two-letter map to N^2 x bicyclic is injective on classes and multiplicative.
C11 standardisation descends and Q(w) = Q(std w).
A finite check refutes or supports; it proves nothing general. General claims rest on the written arguments.

**Budget.** This session: at most ~3 hours of work, one script, three records, one delta. Stop on completion or on a scoped obstruction.

## 2026-12-05 20:30 UTC: computation under the frozen rule

`check_plactic.py` run once: all 14 checks PASS (output in `check-output.txt`; 125 109 words for C1/C2/C4/C6–C11, 30 557 words for C3, all of S_0..S_8 for C5 and the standard part of C7; 73 s). Counterexamples found: restriction to the non-interval {1,3} separates 132 ≡ 312 into 13 and 31; plain reversal separates 121 ≡ 211 into 121 and 112. Mutation test: replacing x <= y by x < y in the first Knuth relation gives 12 classes instead of the 9 P-fibres for {1,2}^4, so C1 discriminates.

## 2026-12-05 20:40 UTC: addendum rule (frozen before running `check_addendum.py`)

While writing the proofs three further statements arose. Rule: on {1,2} with words of length <= 8 (and on {1,2,3} for A3), pass only if (A1) ab.a ≡ ba.a and b.ab ≡ b.ba with ab ≢ ba (two-sided non-cancellativity witness); (A2) the classes commuting with both generators are exactly those of (ba)^k, k <= 4; (A3) the order complement a_i -> a_{n+1-i} without reversal does not descend (counterexample recorded) on {1,2} and {1,2,3}; (A4) erasing all letters > c, and separately all letters < c, descends for every c on {1,2,3}^<=9 (the two halves of the interval lemma as proved).

## 2026-12-05 21:00 UTC: second addendum rule (frozen before running `check_addendum2.py`)

(A5) On {1,2,3}^<=9 and {1,2,3,4}^<=7: u ≡ v iff for every c the shapes of P(u|<=c) and P(v|<=c) agree (classes from P compared with classes from the shape chain). (A6) Exploratory, decides only whether the "unknown" in the structure record can be resolved by a counterexample: on {1,2,3}^<=9, do evaluation plus the restrictions to {1,2} and {2,3} separate plactic classes? A collision is a counterexample; no collision is evidence only.

Result: A5 PASS for both ranges. A6: collision at once, `13` versus `31` (equal restrictions to {1,2} and {2,3}, equal evaluation, distinct tableaux). The structure record's open question on joint separation is therefore answered negatively, by this trivial counterexample. Output in `addendum2-output.txt`.

## 2026-12-05 21:05 UTC: records written

`library/constructions/schensted-insertion.md`, `library/laws/knuth-equivalence-cross-section.md`, `library/structures/plactic-monoid.md`. Proofs are independently worded. Step 4 of the cross-section proof erases all copies of the maximum letter, a variant of the source's single-occurrence erasure that handles repeated maxima explicitly. The l'_k exchange is written out case by case; the source does not spell it out. Source-only items, with computational evidence and no proof here: Theorem 5.3.3, Corollary 5.3.11, Problems 5.2.1 and 5.2.4.
