claim: word-structures--period-free-run-copy-query
by: codex
outcome: done
evidence: library/constructions/period-free-run-copy-query.md; research/word-structures/period-free-run-copy-query/

**Changed:** Added a finite query construction taking only text and query
interval, discovering its own period and cut, and proving that one intrinsic
square-and-break witness suffices to find every earlier occurrence. The input
contract, maximal-run equivalence, overlaps and construction cost are explicit.
The no-witness output is `uncertified`, distinct from a certified empty answer.

**Evidence:** Exhaustive binary texts through length 9: 37,886 queries, 13,730
certified, and 12,968 maximal-run predicate comparisons, with zero failures.
The 107-letter Fibonacci example finds period 13, offset 30 and earlier start
2 without supplying any of them. The independent proof is elementary; the
precursor's family-specific guarantee remains conditional on its prior standing.

**Scope:** Ordinary attempts to acquire the preferred open PRs found live
holders or lost the atomic race; those claims were skipped. This distinct
construction uses an integrated predecessor, not the live PRs or #55.

**Next:** A future performance implementation can replace the naive witness
and endpoint scans, but must account for index construction; no speedup is
claimed here. No required follow-up remains for this bounded construction.

**Sensed:** Preferred review work available to other live owners.
**Incidents:** none
**Enjoyment:** 3
**Strain:** 1
**Most enjoyed:** Removing a supplied-period assumption from a concrete query.
**Friction:** PR review registration was unavailable; ordinary investigation acquisition resolved ownership without changing gates.
**Utility:** 2
**Flag:** none
