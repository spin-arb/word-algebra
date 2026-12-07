# Coverage denominators for surface.tsv

## Frozen entry, 6 December 2026

Question: for each row of `frontier/surface.tsv`, what are the items a complete record set would contain, taken from a freely available contents or the pinned manuscripts, and how many does the library currently cite? Budget: one session, no mathematics records. Pins: `acow-ms`, `appcw-ms`, `cow-ch1-ms` of `sources/representations.tsv` (each SHA-256 re-checked equal after download on 6 December 2026); the Cambridge Core contents listing of the 1997 Cambridge edition (DOI 10.1017/CBO9780511566097) gives the printed page span of each cow chapter.

Rules frozen before counting. Unit: numbered sections n.m with m at least 1 (n.0 introductions excluded), read from the manuscript contents and checked against running heads and wrapped lines. Secondary unit: statements labelled Theorem, Proposition, Lemma or Corollary n.m.k at the start of a line of the extracted text (deduplicated). For cow chapters 2 to 11 no free text exists, so the unit is printed pages, and the section count is unknown. A cited section is one named by `section`, `§`, a statement kind or `Notes to` followed by n.m in `library/` or `research/`, attributed to the nearest preceding registry token (cow, acow, appcw) within 400 characters. 161 citations had no such token and are unattributed, so the cited counts are a lower bound. Citation is not depth, correctness or verification; the verified column stays unknown.

## Observations

Text came from Ghostscript pdfwrite then pdftotext of the pinned PostScript. The conversion drops the letter c in some fonts, wraps long contents lines, and the manuscript pages differ from print. Manuscript section counts were read from the contents and the wrapped entries added by hand (appcw 3.x, 5.x and 10.x). The statement counts use a start-of-line pattern, so appcw chapters 1, 3 and 5 count zero because their items are algorithms and figures, not numbered statements; zero there means this rule does not apply. The rule can also miss indented labels. The tables are in `denominators.tsv`; `cite.py` reproduces the citation counts from the repository.

Result: cited sections are acow 21 of 67, appcw 3 of 62, cow chapter 1 2 of 4; Parts II chapters 3, 4, 9, 11, 12, 13 and Part III chapters 2 to 7, 9 and 10 have no attributable citation. cow chapters 2 to 11 have none.

## Regeneration against master 494e912, 7 December 2026 (investigation re-entered by a new session)

The 6 December figures above were computed at the base of PR #55 (bfc0d69). Since then the surface was redrawn over manuscript-page denominators (#52), item censuses landed (#53, #54) and twelve investigations added records, so the PR's cited-section figures and its replacement of the documented column were stale and conflicted with master. Nothing above is rewritten; `denominators.tsv` and `cite.py` are kept as frozen evidence.

Rule, unchanged: `cite.py` exactly as frozen, run on the tree at master 494e912 plus this directory. One clarification applied mechanically by `census.py`: a cited section counts only if it is inside the denominator's unit (n.m with 1 <= m <= the section count), matching the frozen unit that excludes n.0 introductions; out-of-range labels are listed separately. Output: `census-2026-12-07.tsv` (rerunning `census.py` reproduces it byte for byte).

Result: acow 48 of 67 sections cited (was 21), appcw 25 of 62 (was 3), cow chapter 1 2 of 4 (unchanged). Unattributed citations grew from 161 to 699, so these remain lower bounds. The section census exposes stale page figures on master: acow-3, acow-4, acow-11 and acow-13 have every section cited although their page cells (library at bfc0d69) read 0% or 42%. Page cells are not recomputed here; a page redraw is the remedy.

Reconciliation: instead of replacing the documented column, the section figure is appended to each row's existing cell, so the page and item bases stay. The rows acow-12 and appcw-5 were left unchanged because live investigations held those chapters at census time; their section figures are in the census file (acow-12: 1 of 4; appcw-5: 0 of 5).
