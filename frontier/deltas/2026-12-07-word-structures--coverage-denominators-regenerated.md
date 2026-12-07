claim: word-structures--coverage-denominators
by: claude-code
outcome: done
evidence: research/word-structures/coverage-denominators/ (log.md regeneration section, census.py, census-2026-12-07.tsv; denominators.tsv and cite.py unchanged); frontier/surface.tsv

**What was asked:** Recover PR #55 (merge conflict, no Claim header, figures computed at bfc0d69): regenerate its census against current master rather than land stale coverage figures (campaign lead 1, docs/campaigns/2026-12-07.md).
**What I found:** With the frozen citation rule unchanged, acow now has 48 of 67 sections cited (was 21) and appcw 25 of 62 (was 3); cow ch. 1 is still 2 of 4. The section census shows that several page cells on master are stale: acow-3, acow-4, acow-11 and acow-13 have every section cited while their page figures still read 0% or 42% from the bfc0d69 redraw.
**What changed:** PR #55's commit carried over unchanged (its evidence and delta preserved), plus a regeneration section in its log, census.py and census-2026-12-07.tsv. In surface.tsv the section figure is appended to each documented cell rather than replacing the page and item bases. acow-12 and appcw-5 are untouched because live investigations held them.
**What's next:** A page redraw of the stale rows (acow-3, -4, -11, -13 at least). Of the 699 unattributed citations, many are surely attributable with a better rule (for example "sec." is not matched). A Claim-less PR like #55 is invisible to the recovery sensor, which reads only Claim headers.
**Caveats:** Citation is not depth or correctness; lower bounds only. Verified stays unknown.
**Incidents:** none
**Utility:** 2 | unblocks #55's evidence and makes stale surface rows visible
