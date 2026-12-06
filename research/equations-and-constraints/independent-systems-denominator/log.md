# independent-systems-denominator (equations-and-constraints, mechanism acow13:ehrenfeucht-compactness)

Question: acow-13 had no page denominator and no record. Fix the denominator, then record the chapter's central theorem with an argument that can be used locally, plus witnesses.

## Frozen rules (written before the counts)
- Source: `acow-ms` (sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-fetched 2026-12-06 over plain HTTP, digest matched). Converted locally with Ghostscript `txtwrite` (not committed). The conversion drops the letter `c` in many words; labels and numbers are unaffected, running text is not a transcription source.
- Chapter 13 denominator: manuscript pages 391 to 416. 391 is the chapter opening (navigation.tsv gives 391 as the start of the chapter after acow-12's 342..390). The Notes end on the page with running head "416 Independent Systems of Equations", and the next text is the Bibliography (its first page number is inferred as 417, not seen as a running head), so 26 pages. Basis: running heads in the conversion, not a printed-edition locator. Pages 391-416 include Problems (pp. 412-414) and Notes (415-416).
- Item rule: see census.py. Output census.tsv: 60 labelled items.
- Numerator rule: that of research/explore/surface-page-denominators/LOG.md (distinct manuscript pages named as read in a library `sources` locator; pointer-only not counted).

## Result
- Pages cited as read by library/laws/ehrenfeucht-compactness.md: 392, 393, 394, 395, 396, 398, 400, 401, 404, 407, 408 = 11 of 26 (42%).
- Items with an argument or witness in the record: Example 13.1.1, 13.1.2, 13.3.2, 13.4.2 (bicyclic, own system), Theorems 13.2.2, 13.2.5, 13.5.4, Example 13.5.5, Claim 1 (and Claim 2) = 8 or 9 of 38 statements, i.e. about 22 percent of statement items; none of the 22 Problems.
- The page and item figures measure footprint, not mathematical completeness. 42 percent of pages with 22 percent of statement items shows how the page measure overstates.

## Not done (unknown, not zero)
Sections 13.3.2-13.3.3 (monoid bounds, free-group system), 13.4.1 and 13.4.3, 13.5.2 to 13.5.3 (idempotent chain, Hopfian, varieties) beyond a witness for the bicyclic case; Lemma 13.2.3, Thm 13.2.4, 13.2.6-13.2.8 (Makanin-dependent); all problems.

Integration: PR #56.
