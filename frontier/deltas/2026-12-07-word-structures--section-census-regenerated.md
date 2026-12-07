claim: word-structures--section-census-regenerated
by: claude-code
outcome: done
evidence: research/word-structures/section-census-regenerated/ (log.md, census.tsv, census.py, cite.py, denominators-pr55.tsv)

**What was asked:** The preference-swarm routine asked for recovery of open PR #55 if it was eligible, by regenerating its census against current master rather than landing stale figures. #55's hold was released, its branch conflicted with master and it had no Claim header.
**What I found:** Re-run on current master with #55's unchanged rule, the section citations rise from acow 21 to 49 of 67 and from appcw 3 to 22 of 62. Rows still at zero are appcw-3, 4, 5 and 10, with 5 under a live investigation. Unattributed citations rose to 729, so the counts are lower bounds.
**What changed:** A research record with the regenerated census and #55's inputs copied unchanged. frontier/surface.tsv is deliberately untouched, because #55's rewrite of the documented column would overwrite newer page-denominator evidence on master.
**Validation:** census.py reproduces census.tsv from the tree; frontier.py check passes.
**What's next:** #55 can be closed unmerged as superseded. A citation heuristic is not coverage, and per-section depth would need a statement-level rule.
**Caveats:** Heuristic attribution (400-character window); citation is not depth.
**Incidents:** none
**Utility:** 2 | clears a stale open PR's obligation with current figures
