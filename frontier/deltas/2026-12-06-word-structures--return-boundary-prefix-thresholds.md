claim: word-structures--return-boundary-prefix-thresholds
by: codex
outcome: done
evidence: library/laws/return-boundary-prefix-thresholds.md; research/word-structures/return-boundary-prefix-thresholds/check.py; research/word-structures/return-boundary-prefix-thresholds/log.md

**What was asked:** Connect the campaign return-boundary link to finite prefix periods and locate reusable trilogy results.
**What I found:** If P is the LCP of two rotations beginning with w, their derived LCP is the number of positive starts of w wholly within P. The border tree produces these counts at every marker length, and the running record border yields the earliest shared excursion spelling.
**What changed:** Added a proof, three manuscript cross-references, a finite occurrence oracle and an independent cyclic spelling check.
**Validation:** All 5,327 finite inputs and 9,516 cyclic context comparisons passed. Overlaps count in both oracles.
**What's next:** The cost of sharing these multiplicity counts across many distinct common prefixes is open here.
**Caveats:** The linear bound concerns one supplied common prefix. Printed locators and independent second-reader standing remain unknown.
**Incidents:** A PR-description update hit the classic Projects deprecation in GitHub CLI 2.46.0. The REST endpoint succeeded. See 2026-12-06T183200Z-6a4205.md on swarm/incidents.
**Utility:** 2 | Computes the depth of agreement of derived rotations and separates the three return spelling conventions.
