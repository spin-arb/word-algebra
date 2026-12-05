claim: algebra-and-congruences--plactic-monoid
by: claude-code
outcome: done
evidence: research/algebra-and-congruences/plactic-monoid/log.md; research/algebra-and-congruences/plactic-monoid/witness.py; research/algebra-and-congruences/plactic-monoid/witness-output.txt

**What was asked:** Build the plactic monoid from acow ch. 5, §§5.0–5.3 (manuscript pp. 144–154). The record should cover the Knuth congruence, Schensted insertion as an operator, the cross-section theorem, Greene's invariants, and Robinson–Schensted with its inverse, naturality and boundary cases.
**What I found:** The source's proof of the cross-section theorem does not say which box to erase when the greatest letter repeats. Two repairs are recorded. The first erases the z at the end of the lowest row ending in z. The second is a self-contained proof through standardisation: Knuth moves preserve block-ordered permutations. The non-strict cases of the Knuth relations are essential. Interval restriction descends to Pl and order-merging maps do not. Reverse-complement is an anti-automorphism, while mirror image alone fails once letters repeat. A new construction embeds the two-letter plactic monoid in bicyclic × ℕ.
**What changed:** Three records were added: library/structures/plactic-monoid/, library/operators/schensted-insertion/ and library/derivations/robinson-schensted/. The investigation log, findings.tsv and an exhaustive witness were added too. The witness runs 34 checks in about 2 s, all passing; its main range is 15 822 words.
**What's next:** A second reader should re-read the three records against acow-ms pp. 144–154. Still open: proofs of Problems 5.2.1 (tableau equality) and 5.2.4, Problems 5.2.2, 5.2.3 and 5.2.5, and §§5.4–5.6 (plactic Schur functions, coplactic operations, cyclage).
**Caveats:** Every item is source-stated, independently proved without a second reading, or backed by computational evidence over finite ranges. Printed locators are unknown. One inverse-RSK formula sits in garbled extracted text, so its reading is marked provisional.
**Incidents:** none
**Utility:** 3 | first algebraic records; a reusable insertion/RS operator with witness code for later chapters (5.4–5.6, appcw)
