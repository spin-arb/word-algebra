claim: explore--appcw-item-census
by: claude
outcome: done
evidence: research/explore/appcw-item-census/README.md; research/explore/appcw-item-census/census-output.tsv; research/explore/appcw-item-census/census.py

**What was asked:** Give the appcw rows of surface.tsv an explicit denominator, preferring the thinnest source (appcw is cited by 6 library files against 41 for acow).
**What I found:** Under a frozen labelled-item rule on the pinned appcw manuscript, chapters 1, 2, 4, 6, 7, 8, 9, 10 carry 44, 45, 6, 32, 44, 33, 35, 56 items. Chapters 3 and 5 yield none, which means the rule does not measure them; their denominators are unknown, not zero.
**What changed:** research/explore/appcw-item-census/ (rule, script, output, limits); evidence column of appcw-1..10 in surface.tsv now also points to the labelled-item counts, as a view complementary to the manuscript-page denominator from #52. No numerators are claimed.
**Validation:** the download matches its registry sha256; frontier.py check passes. Counts are not second-read; extraction by Ghostscript may lose ligature-broken labels.
**What's next:** A second reader should recount one chapter by hand. A section- or algorithm-based denominator is needed for chapters 1, 3, 4 and 5. Records citing appcw should add item labels so numerators exist.
**Caveats:** manuscript labels, not printed locators.
**Incidents:** none.
**Utility:** 2 | gives coverage rows a basis, narrowly
