claim: transformations-and-realisations--acow11-shape-type-statistics
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/acow11-shape-type-statistics/log.md; results.txt; results_problems.txt; stats.py; check.py; check_problems.py; library/constructions/gessel-normalisation.md; library/laws/shape-determinant-equidistribution.md

**What was asked:** A first pass on acow-11 (Statistics on permutations and words, manuscript pp. 323-341), a chapter no record cited. Are its constructions and results correct as stated on exhaustive small families, and how does it relate to the eBWT records?
**What I found:** Every stated construction and result checks out, and all 12 worked-example items reproduce. Ranges: the shape determinant (271 cases), standard normalisation and Gessel normalisation as bijections (all words of length ≤ 6 over 2 or 3 letters), the imaj determinant (127 compositions, exact), Lehmer encoding (n ≤ 7), Foata–Schützenberger (all 255 shape classes with n ≤ 8), Cor 11.6.4 (n ≤ 6), and the q-Euler and q-Eulerian problems (n ≤ 9 and n ≤ 8).
Gessel normalisation is exactly the eBWT FL-map of the word's Lyndon factors, under the reversed letter order. This is argued, and it agrees with the existing eBWT code on all 3,533 words of length ≤ 7 over 2 or 3 letters. So Theorem 11.6.1 is the Gessel–Reutenauer bijection refined by cycle type.
Inversions do not transfer to types. For n ≤ 7 they are equidistributed with maj only on (1ⁿ), (2) and (2,2); the smallest failure is the 3-cycles.
Problem 11.6.2's gloss "shape starts with an odd number of 1's" misclassifies the decreasing permutation for every n, so the stated derangement/desarrangement equality fails under it. It holds for the verbal definition with σ(n+1) = +∞.
Four label slips were found, for example Problem 11.4.1 cites "Theorem 11.4.3" for Theorem 11.4.4.
**What changed:** A new investigation record and two library records: the construction `gessel-normalisation` and the law `shape-determinant-equidistribution`. surface.tsv was not edited, because it is outside the declared paths. The records cite about 30 numbered acow ch. 11 items in the locator form the counter detects, across 17 of 19 pages (all but pp. 323-324).
**What's next:** Whether any type other than (1ⁿ), (2), (2,2) equidistributes inv and maj for n ≥ 8 is open and cheap to probe. A second reader can check L9, the boundary discrepancy. Problems 11.2.2, 11.2.3 and 11.6.3 (alternating-word and involution series) are unchecked.
**Caveats:** These are finite exhaustive checks, not proofs. Source proofs were read but not re-proved, except L5 and G3-G5. Printed 2002 locators and the author's errata were not consulted.
**Incidents:** none
**Utility:** 2 | A zero-cited chapter now has located, checked records and a stated bridge from Lothaire ch. 11 to the eBWT/GR records.
