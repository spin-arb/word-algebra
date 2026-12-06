claim: word-structures--coverage-denominators
by: claude
outcome: done
evidence: research/word-structures/coverage-denominators/log.md; research/word-structures/coverage-denominators/denominators.tsv; research/word-structures/coverage-denominators/cite.py

**What was asked:** Establish each surface.tsv row's denominator from a free contents or the pinned sources, so thin chapters become visible.
**What I found:** acow and appcw rows have section denominators (67 and 62) read from the pinned manuscripts; cow chapter 1 has 4 sections; cow chapters 2 to 11 have only printed page spans (Cambridge Core listing), their section counts unknown. Attributable library citations cover 21 of 67 acow sections, 3 of 62 appcw sections and 2 of 4 cow chapter 1 sections. Part III chapters 2 to 7, 9 and 10 and acow chapters 3, 4, 9, 11, 12, 13 have none.
**What changed:** The documented column of surface.tsv now carries the cited-section percentage and its basis, or unknown with the page denominator. The verified column is unchanged (unknown).
**Validation:** Manuscript digests re-checked equal to the registry pins; frontier.py check passes. cite.py reproduces the citation counts.
**What's next:** Section counts for cow chapters 2 to 11 need a free contents (none found). The 161 unattributed citations and a statement-level denominator are open. Verified coverage needs independent second readings.
**Caveats:** Text came from a lossy PostScript conversion; sections were checked by hand against wrapped contents lines. Citation is not depth or correctness.
