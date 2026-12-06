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

## Concurrent integration and frozen extension

PR #47 integrated the unrestricted bound and full-core classification
independently at 168808c. Preserve the preceding verdict and use its library
record as the canonical proof. The new record will address the run promise
under which the four-run witnesses fit.

Before running promised-input tests, freeze this extension. Give a decoder
for at most three runs, within two queries of the logarithmic lower bound.
Derive the terminal border formula and prove the query count, then show that
permitting four runs already gives the exact unrestricted bound. Check every
normalized word of at most three runs through n=48 against a direct shift
oracle for reconstruction and query count, and retain the frozen four-run
and unrestricted finite verification. Preserve empty and singleton cases.
Accept bounds only with a proof and report failures.

The three-run terminal border formula supplies the shorter outer run and
one prefix query identifies which exponent to search. The decoder used at
most ceil(log2 n)+2 queries on all 18,473 promised inputs through length
48 (including the empty word). The largest observed excess over the
two-run lower bound was two queries for this decoder. No claim is made for
the optimal additive constant. The four-run star proves n−1 necessary.
The frozen claim about unrestricted witnesses is preserved by the checker
and [the integrated record](../../../library/laws/adaptive-period-history-witness.md).
