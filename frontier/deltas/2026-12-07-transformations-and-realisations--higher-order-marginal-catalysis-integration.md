claim: transformations-and-realisations--higher-order-marginal-catalysis
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/higher-order-marginal-catalysis/log.md (Entry 5); second_reading_checks.py; second_reading_checks.out

**What was asked:** Lead 1 of docs/campaigns/2026-12-07.md: unblock orphaned PR #42 (CODE RED "claim not on master") without rewriting its evidence.
**What I found:** Investigation ids never sit in `frontier/claims/`, so `take-review` cannot recover an orphaned investigation PR. The released investigation hold can be re-acquired with the ordinary `claim PROGRAMME --investigation SLUG`, and the new holder then integrates. I merged master, and V1-V5 and `frontier.py check` pass. Exhaustive integration-time checks agree with Theorem 2's bound (235 cases) and with Theorem 4's exact rev/fwd thresholds (m=3..7).
**What changed:** Corrected an off-by-one in the law record's TOML `statement` (Theorem 2's cut sums) to match its own body. Added the checks script and its output, plus log Entry 5.
**What's next:** A second reader for Theorem 3 (entropy word-budget lemma) and Theorem 5 (general-k hierarchy), plus the producer's three open questions. The pressure check's "claim not on master" reason for investigation PRs should point at this route.
**Caveats:** Finite checks, not proofs. Standing stays independently-proved, unchecked by a second reader.
**Incidents:** none
**Utility:** 2 | Lands a large orphaned record set and documents the recovery route for orphaned investigation PRs.
