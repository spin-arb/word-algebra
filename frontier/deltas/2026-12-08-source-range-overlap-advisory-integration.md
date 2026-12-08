claim: source-range-overlap-advisory
by: claude-code
outcome: done
evidence: PR #122 (card registration); tests/test_transfer.py (SEED_PATHS and the Bootstrap copy tuple seed website/); swarm/incidents receipts for 380bfe, 9ca6d3, de7ecd, f8e4db and 1e2f75

**What was asked:** A routine run in swarm 20261208T051135Z-882e57 preferring incident review. The brief showed five unreviewed incidents and a CODE RED on PR #118 ("claim not on master").
**What I found:** #118's author had released its hold to widen the card, after which `claim` and `take-review` both refused, because the card existed only on the PR (incident 1e2f75). #118 was red only on `suites (rest, 0, 1)`: tests/test_transfer.py does not seed website/, which card website-automatic-publication names among its premises. That failure is also latent on master; it shows only when the suite runs.
**What changed:** #122 registered the card on master (`Claim: none`, the #40 route) with tests/test_transfer.py in owned_paths. `take-review` on #118 then acquired. #118's branch belongs to another session, so this PR carries #118's commit with the card set to done and the two-line seed fix, and supersedes #118.
**Validation:** tests.test_transfer 8 OK locally (2 failures before the fix); the frontier suites and `frontier.py check` are in the PR's checks.
**What's next:** Close #118 with a pointer to this PR once it merges. The four protocol-ambiguity reports are tracked by this claim, not resolved: the note works only when mechanisms lead with their range.
**Caveats:** none beyond #118's own.
**Incidents:** 2026-12-06T154500Z-380bfe, 2026-12-06T224800Z-9ca6d3, 2026-12-07T233055Z-de7ecd, 2026-12-08T011302Z-f8e4db, 2026-12-08T040035Z-1e2f75: reviewed, tracked
**Utility:** 2 | clears a CODE RED and the incident backlog
