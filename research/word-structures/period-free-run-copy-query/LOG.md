# Period-free run-copy query

## Frozen investigation, 2026-12-10

Question: can text `T` and a query interval `(j,L)` alone find all earlier
occurrences when the query has an internal primitive-square-and-break witness?
No supplied period, cut, earlier start, slope, or phrase parse is allowed.

Source pin: `627d00f69f22e2adeeb2b7918bae509f80f9b3fc`,
`library/constructions/fibonacci-run-boundary-copy-localisation.md`, especially
Theorem 2 and its 107-letter example. This is a new elementary query reduction,
not a review of the live PRs #167, #169, #170 or #171. Their claims were already
held; #55 is excluded. No primary-source assertion is added.

Budget: 45 minutes; at most all binary texts of length 9 and their nonempty
query intervals, plus the existing 107-letter example and negative cases.
Frozen obligations: prove soundness and completeness conditional on an intrinsic
witness, prove its equivalence to the protected run-boundary predicate, derive
an explicit finite cost, distinguish `uncertified` from `no earlier copy`, and
compare every certified bounded query with independent literal occurrence search.
Enumerations are regression evidence, never a proof of the universal theorem.

## Result

Proved a generic query reduction: selecting any intrinsic witness and testing
the ambient run endpoints at that period finds all earlier equal occurrences.
The supplied data are only explicit text and query interval. A witness may be
absent despite an earlier occurrence; this produces `uncertified`, not a false
negative. Least-period square testing, maximal-run equivalence, overlapping
occurrences, terminal boundaries and naive construction cost are stated in
the library record. The larger-period heuristic has no optimality claim.

`check.py` passed: 12,968 independent maximal-run predicate comparisons and
37,886 binary queries through N=9, of which 13,730 were certified; no mismatch
with literal occurrence search. The 107-letter predecessor example discovers
period 13 and query offset 30 from the query alone, tries starts 2 and 24, and
returns exactly start 2. The overlapping example returns start 0. Constant and
square-free witnesses preserve the negative boundary.

The original family-specific theorem was not independently reviewed here;
its implication W(Q) nonempty is explicitly conditional on that existing
standing. No live PR claim was entered or modified. The reference algorithm
has higher naive cost than literal search; it is a complete input contract and
reduction, not a performance improvement.

