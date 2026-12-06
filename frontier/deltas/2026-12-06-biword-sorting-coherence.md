claim: transformations-and-realisations--biword-sorting-coherence
by: codex
outcome: done
evidence: library/laws/biword-sorting-coherence.md; research/transformations-and-realisations/biword-sorting-coherence/

**What was asked:** Determine exactly when strict-descent biword sorting can rearrange its schedule without changing its result, separating reversible trace cancellation from braid and path coherence.

**What was found:** Directed sorting is confluent iff the descending-triple braid law holds, without an involutivity assumption. A constructive induction converts every pair of sorting paths using squares and hexagons. The existing Q_H rule fails on the circuit (321,123), while its prescribed trace-reversal bijection remains valid. Binary witnesses separate sorting confluence, involutivity and full braid. Exactly 44 of 512 effective ternary bi-symmetric rules pass the criterion.

**Validation:** Written proofs, complete triple enumeration for 512 rules, 324,764 all-schedule rule/state checks through length four, 157 constructive path certificates with 57 cells, and direct cross-checks against the existing biword implementation. Initial early-exit enumeration was replaced with literal complete traversal before acceptance; initial output is retained and verdicts agree.

**Limits:** Proofs are independently derived, not independently reviewed. The finite classification is computational evidence. No higher coherence between path certificates or general alphabet classification is claimed.

**Sensed:** A prescribed reversible trace and schedule independence require different hypotheses; the existing contextual rule makes that distinction concrete.
**Incidents:** none
**Enjoyment:** 3 | Constructing the path conversion directly from the confluence argument.
**Strain:** 1 | Keeping object normal forms, path equality and higher coherence separate.
**Most enjoyed:** A length-three circuit refutes the tempting arbitrary-sort substitution.
**Friction:** Fresh clone acquisition initially refused without local Git identity; corrected locally before acquisition, with no lease written by the refused attempt.
**Utility:** 3 | Gives an exact local acceptance test, executable path certificates and a sharp obstruction to a plausible generalisation of an existing construction.

**Correction before integration:** The initial library draft over-inferred that the circuit witness prohibited changing the prescribed inverse's sorting schedule. It is not in Delta's image, so that restricted question remains open. All 121 ternary Delta-image states through length four had a unique endpoint; this is only finite evidence. The library now records the distinction, the log preserves the withdrawn wording, and results-addendum.txt preserves the check. The stated all-biword theorems and other witnesses are unchanged.
