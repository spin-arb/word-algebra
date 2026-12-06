# Adaptive queries of exact prefix-period sets

## Frozen scope and decision rule

Campaign lead 14 asks what missing prefix observations force. At word-algebra
a42465b23380ff37c78b80634dc62f80ab0897be, the construction
`library/constructions/period-history-observation-bases.md` leaves the
unrestricted adaptive query cost open. Its second reading
(`research/factorisation-and-periodicity/period-history-second-reading/log.md`)
establishes the single-flip forced-core criterion and reports a full-core
count of one through lengths 5–12. This investigation uses these local
results and independent arguments, with no attribution to the trilogy.

For known length n, binary alphabet up to exchange, and complete positive
period sets on queried prefixes, seek a single normalized target with a rival
at every one-coordinate erasure. Prove both decision-tree bounds, including
n=0,1. Attempt to classify all targets with that witness property by prefix
restriction and extension. Accept each universal statement only with a proof.
One elementary proof pass and one bounded computational check: enumerate all
normalized words through n=12 by direct period comparisons, group histories with
one observation erased, and compare the resulting full cores with the proposed
classification. Verify the explicit single-flip rivals through n=32. A failure
limits the claim to established parts and is recorded here.

## Outcome

The word beginning in 00 and continuing with ones supplies a single
adversary for every nontrivial query. The lower bound applies to an
adaptive decision tree because the entire transcript on the centre is
shared with the rival for any omitted length. All these rivals have at
most four runs. Prefix heredity, finite initial cases and one excluded
extension classify all full-core words. The [law](../../../library/laws/adaptive-period-history-queries.md)
contains the proofs. Standing is independently proved.

Run `python3 research/factorisation-and-periodicity/adaptive-period-history-star/check.py`
from the repository root. The frozen erasure-fibre census agreed on all
4,096 normalized words through length 12, including the empty word.
All 496 explicit rivals through length 32 differed on their designated
coordinate only and had at most four runs. The direct census computes
proper periods via shifted substring equality without using the forced-core
criterion to identify the surviving words.
