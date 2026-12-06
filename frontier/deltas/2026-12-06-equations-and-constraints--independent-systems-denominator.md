claim: equations-and-constraints--independent-systems-denominator
by: claude-code
outcome: done
evidence: library/laws/ehrenfeucht-compactness.md; research/equations-and-constraints/independent-systems-denominator/check.py; research/equations-and-constraints/independent-systems-denominator/census.tsv; research/equations-and-constraints/independent-systems-denominator/log.md

**What was asked:** take one, preferring surface rows without a measured denominator, then the thinnest chapters. acow-13 (independent systems of equations) had no page denominator and no record.
**What I found:** the chapter is manuscript pp. 391-416 (26 pages, ending before the Bibliography) with 60 labelled items (38 statements, 22 problems). Compactness (ACW Thm 13.2.2, 13.5.4) holds with only injectivity of the matrix embedding used; ACW's Claim 2 (freeness of the generic-matrix semigroup) is not needed. The pinned conversion garbles the witness of Example 13.3.2; one reading (z_l = bab^2) makes it independent for n = 2, 3, 4.
**What changed:** one law record with a full local proof, test-set corollary, a bicyclic non-compactness system of my own, and example witnesses; frozen item census; acow-13 row of surface.tsv set to 42% of pages (11 of 26), with the footprint caveat that only 8-9 of 38 statement items have an argument.
**Validation:** check.py, 14 checks pass (Claim 1 on all words length <= 14, polynomial injectivity length <= 6, 32 400 e(u,v) cases, E_red up to length 7, independence n <= 4, bicyclic j <= 11). frontier.py check: 0 errors.
**What's next:** Thm 13.3.3/13.3.5 lower bounds n^3/n^4 and the free-group system (13.3.6) with witnesses; 13.5.6-13.5.13 (chain conditions, varieties); Makanin-dependent 13.2.4-13.2.8. All 22 problems untouched.
**Caveats:** proofs have no second reader. The page figure overstates coverage (one record). Page locators are manuscript pages; printed pages unknown. Text conversion drops the letter c, so census labels outside line starts are missed.
**Incidents:** none.
**Utility:** 2 | first record and denominator for a zero-coverage chapter
