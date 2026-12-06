# Page-denominator redraw of surface.tsv (documented column)

Investigation `explore--surface-page-denominators`, mechanism `surface:page-denominator-redraw`. Library pin: origin/master bfc0d69 (71 tracked files under library/).

## Frozen rule (written before the counts)

- **Unit**: a manuscript page of the pinned representation (acow-ms, appcw-ms, cow-ch1-ms), as numbered by the manuscript, per `sources/navigation.tsv`.
- **Denominator**: pages from a chapter's start to the page before the next chapter's start (so it includes that chapter's notes and problems). Last chapters (acow-13, appcw-10) have no end page in navigation.tsv: unknown. cow-1: the file has 17 pages including its bibliography and no chapter end is recorded, so 17 is stated as an upper-bound denominator. cow-2..11: no pinned free copy, denominator unknown.
- **Numerator**: distinct manuscript pages named in a `sources` locator of a library record as a page the author read or used. A locator marked "named only", "not read" or "bibliographic pointer only" is class `pointer-only` and not counted. Locators giving only a chapter or section with no page (e.g. "acow ch. 2") contribute no pages. Printed-edition pages are unknown everywhere, so this measures the manuscripts.
- **What it is not**: not a measure of mathematical completeness. A cited page may be used for one statement only; an uncited page may have been read. It is the located footprint of integrated records on each source unit. The `verified` column is untouched (unknown): no per-page second-reader count is frozen here.
- Locators were transcribed by reading each record's `sources` field (`pages.tsv`, one row per record and locator). `compute.py` is deterministic over `pages.tsv` and `sources/navigation.tsv`; output in `results.tsv`.

## Result

Cited-as-read percent of the chapter's page span: acow-10 53.1, acow-6 50.0, acow-5 48.3, acow-8 44.7 (+1 pointer-only page), acow-7 29.4 (+2 pointer-only), acow-2 6.9, acow-1 5.1, appcw-8 4.5, appcw-1 3.0; every other chapter with a denominator 0 (acow-3, 4, 9, 11, 12; appcw-2..7, 9). cow-1 6 of 17 file pages. Denominator unknown: cow-2..11, acow-13, appcw-10.

## Thinnest chapters (observed, from this count)

Zero located pages: acow-3 (unavoidable patterns), acow-4, acow-9, acow-11, acow-12, and appcw-2..7, appcw-9. Of the cow trilogy's first volume only chapter 1 has a free copy pinned at all; the other ten chapters have none in sources/representations.tsv, so no page-level coverage can be stated for them (a source-acquisition gap, not a zero).

## Limits and unknowns

- Records citing only a chapter (acow-2 return-derivation records, multi-letter-local-cyclic-compatibility naming cow ch. 5 & 10, acow ch. 2 & 11, appcw ch. 2 & 9 as background) add nothing.
- Records citing literature outside the trilogy (Gessel-Reutenauer, Mantaci et al., Durand, Cassaigne) are not on this surface.
- Standing of cited content (source-stated vs independently-proved) is not distinguished here.
