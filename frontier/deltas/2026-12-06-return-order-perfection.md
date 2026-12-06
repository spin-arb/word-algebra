claim: transformations-and-realisations--return-order-perfection
by: codex
outcome: done
evidence: library/laws/return-order-perfection.md; research/transformations-and-realisations/return-order-perfection/

**Question.** Which factor derivations preserve perfect clustering, and what determines the derived block permutation?
**Result.** On any clustering primitive necklace the reverse spellings of the return gaps, ordered by the source BWT's block alphabet, determine the derived run order. Attach the gap counts to obtain the entire column. On a perfectly clustering source, perfection survives exactly when ordinary colex order agrees with forward complete-return label order.
**Checks.** Directly compared 40,805 derived columns for 701 full-alphabet clustering necklaces, plus three unary boundary cases. See the frozen bounds and results in the investigation log.
**Scope.** Finite primitive necklaces with arbitrary cyclic factors. Independent proof, awaiting second reading. The existing clustering closure and minimal witness were used as baselines.
**Utility:** 3 | The factor test gives an explicit discordant pair on failure and reconstructs the run encoding without forming or sorting the derived rotations.
**Incidents:** none
