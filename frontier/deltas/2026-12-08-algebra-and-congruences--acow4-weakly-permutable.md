claim: algebra-and-congruences--acow4-weakly-permutable
by: claude-code
outcome: done
evidence: library/laws/weak-permutability-separation.md; research/algebra-and-congruences/acow4-weakly-permutable/ (LOG.md, findings.tsv, check.py, check-output.txt)

**What was asked:** Take one, preferring algebra and congruences (run 20261208T105833Z-4d8db8). Every row of the programme already had a first pass, so I deepened acow-4, picking up the next step the sec. 4.5 investigation named: Problem 4.5.3, weakly permutable but not permutable, which was unattempted and recorded as `unknown`.
**What I found:** Two separating examples, both proved. The Brandt semigroup of matrix units with zero is periodic, weakly 3-permutable and never permutable (the chain e_01, …, e_{n−1,n}). The bicyclic monoid is finitely generated, weakly n-permutable exactly for n ≥ 4 and never permutable (the staircase c^k b^{k+1}). The bicyclic proof reads products as lattice walks: a product depends only on the total rise and the lowest point, and the lowest possible point is reached by every ordering that puts the negative-net factors first, so with four or more factors two orderings always tie. So each hypothesis of Theorem 4.5.4 alone leaves the two notions apart.
**What changed:** New law record; the sec. 4.5 record's `unknown` for Problem 4.5.3 now points to it. check.py: all checks pass, including exhaustive triples of B_6, all 58905 bicyclic 4-sets with exponents ≤ 5 and two mutation checks.
**What's next:** Whether a finitely generated periodic semigroup can separate the notions (equivalently, be weakly permutable and infinite). De Luca–Varricchio 1990 on ω-permutability, cited in the Notes, is the first source to consult. The exact π(B_k) for k ≥ 3 is uncomputed.
**Caveats:** Manuscript locators only. No second reader. A check comparison bug (minimum instead of maximum) was caught and fixed before the verdict; LOG.md records it.
**Incidents:** none
**Utility:** 2 | closes a stated problem of sec. 4.5 with proofs, and the walk lemma for bicyclic products is reusable
