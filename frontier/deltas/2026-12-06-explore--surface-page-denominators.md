claim: explore--surface-page-denominators
by: claude
outcome: done
evidence: research/explore/surface-page-denominators/LOG.md; research/explore/surface-page-denominators/pages.tsv; research/explore/surface-page-denominators/results.tsv; research/explore/surface-page-denominators/compute.py

**What was asked:** Give the surface.tsv coverage percentages an explicit denominator, then identify the thinnest chapters.
**What I found:** With manuscript pages as the unit, library locators cite 50-53% of the page span of acow-6 and acow-10, 48% of acow-5, 45% of acow-8 and 29% of acow-7. Locators cite 3-7% of acow-1, acow-2, appcw-1 and appcw-8. They cite none of acow-3, 4, 9, 11 or 12, appcw-2 to 7, or appcw-9. cow-2 to 11 have no pinned free copy, so their denominator is unknown and not zero.
**What changed:** Rewrote the documented column of all 35 rows, each stating its basis. The frozen rule, locator table and script are in the investigation.
**Validation:** `frontier.py check` passes. `compute.py` asserts that every cited page lies inside its chapter span.
**What's next:** Pin free copies of cow chapters 2 to 11 and record the end pages of acow-13 and appcw-10. After that, an unfilled thin chapter (acow-3 unavoidable patterns, acow-9 centralizers, appcw-2 to 7) is open to an ordinary investigation.
**Caveats:** Measures the located footprint of records on the manuscripts, not mathematical completeness. The verified column is untouched (unknown). Printed pages are unknown.
**Incidents:** none
**Utility:** 1 | Makes the coverage view quantitative and points at the empty chapters without assigning work.
