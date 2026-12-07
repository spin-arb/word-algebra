# Section-level census, regenerated (recovery of PR #55)

Investigation `word-structures--section-census-regenerated`. This is a recovery of open PR #55 (claim `word-structures--coverage-denominators`, head 781c1ae8b2312efc0139aafeaaa52e4ab1cf7bb4, opened 6 December 2026). That PR has no Claim header, its hold was released, and its branch conflicts with master. Its claim id is not on master. Its coverage figures were measured at base bfc0d69 and are stale: master has merged about a dozen record PRs since.

## Why not rebase #55 as it stands

#55 rewrites the `documented` column of every row in `frontier/surface.tsv` with a cited-section share. Since then master has filled that column with the page denominators of `research/explore/surface-page-denominators/` and with per-chapter hand counts from later record PRs. Rebasing #55 would overwrite that newer evidence with older figures. This recovery keeps the section-level census as research data and leaves `frontier/surface.tsv` unchanged.

## Frozen rule (inherited unchanged from #55)

The rule is stated in #55's `research/word-structures/coverage-denominators/log.md` at 781c1ae. Denominators are numbered sections n.m with m >= 1, read from the pinned manuscripts' contents (acow-ms, appcw-ms, cow-ch1-ms). cow chapters 2 to 11 have only printed page counts. A cited section is a section label (section, §, statement kind, Example, Remark, Problem, Exercise or Notes to, followed by n.m) in `library/` or `research/` attributed to the nearest preceding registry token within 400 characters. `denominators-pr55.tsv` and `cite.py` are byte-identical copies of #55's files at 781c1ae. The only addition, in `census.py`, applies #55's stated unit explicitly: it drops n.0 and any m beyond the chapter's denominator, which the raw `cite.py` output can contain. Citation is not depth, correctness or verification.

## Result at master f8f6163fc3d7d5a5a24228af4d12bd0efd6ea5f3

`census.tsv` is produced by `python3 research/word-structures/section-census-regenerated/census.py` from the repository root.

- Cited sections: acow 49 of 67 (#55: 21), appcw 22 of 62 (#55: 3), cow chapter 1: 2 of 4 (unchanged).
- Rows still at zero: appcw-3, appcw-4, appcw-5 and appcw-10. appcw-5 is under a live investigation, `transformations-and-realisations--appcw5-network-expressions`.
- acow-12 now shows 12.1 and 12.2. The second comes from a context-only citation in `library/constructions/p-stable-normal-form.md`, which illustrates that the rule counts citations, not coverage.
- Unattributed section citations: 729 (#55: 161). The library has grown, and many research files cite sections without a nearby registry token. Cited counts therefore remain lower bounds.

## Disposition of #55

The census content of #55 is superseded by this regeneration. Its `surface.tsv` edit is superseded by the master evidence described above. #55 can be closed without merging. This investigation does not close it, because the PR was opened by another session.
