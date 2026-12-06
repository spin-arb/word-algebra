# Coverage denominators for surface.tsv

## Frozen entry, 6 December 2026

Question: for each row of `frontier/surface.tsv`, what are the items a complete record set would contain, taken from a freely available contents or the pinned manuscripts, and how many does the library currently cite? Budget: one session, no mathematics records. Pins: `acow-ms`, `appcw-ms`, `cow-ch1-ms` of `sources/representations.tsv` (each SHA-256 re-checked equal after download on 6 December 2026); the Cambridge Core contents listing of the 1997 Cambridge edition (DOI 10.1017/CBO9780511566097) gives the printed page span of each cow chapter.

Rules frozen before counting. Unit: numbered sections n.m with m at least 1 (n.0 introductions excluded), read from the manuscript contents and checked against running heads and wrapped lines. Secondary unit: statements labelled Theorem, Proposition, Lemma or Corollary n.m.k at the start of a line of the extracted text (deduplicated). For cow chapters 2 to 11 no free text exists, so the unit is printed pages, and the section count is unknown. A cited section is one named by `section`, `§`, a statement kind or `Notes to` followed by n.m in `library/` or `research/`, attributed to the nearest preceding registry token (cow, acow, appcw) within 400 characters. 161 citations had no such token and are unattributed, so the cited counts are a lower bound. Citation is not depth, correctness or verification; the verified column stays unknown.

## Observations

Text came from Ghostscript pdfwrite then pdftotext of the pinned PostScript. The conversion drops the letter c in some fonts, wraps long contents lines, and the manuscript pages differ from print. Manuscript section counts were read from the contents and the wrapped entries added by hand (appcw 3.x, 5.x and 10.x). The statement counts use a start-of-line pattern, so appcw chapters 1, 3 and 5 count zero because their items are algorithms and figures, not numbered statements; zero there means this rule does not apply. The rule can also miss indented labels. The tables are in `denominators.tsv`; `cite.py` reproduces the citation counts from the repository.

Result: cited sections are acow 21 of 67, appcw 3 of 62, cow chapter 1 2 of 4; Parts II chapters 3, 4, 9, 11, 12, 13 and Part III chapters 2 to 7, 9 and 10 have no attributable citation. cow chapters 2 to 11 have none.
