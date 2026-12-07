# Surface denominators (word-structures--surface-denominators)

Question: what is each `frontier/surface.tsv` row's denominator, and how much of it do library/ and research/ records currently cite by locator?

## Sources (pinned, sources/representations.tsv)
- acow-ms `livre.ps.gz` sha256 24d07369…, gunzip → livre.ps; appcw-ms `mainappcow.ps.gz` sha256 a9303114…; cow-ch1-ms `lo1.ps` sha256 8b0490eb…. Hashes re-verified on retrieval 2026-12-06 (match registry).
- Text via Ghostscript 10.02.1 `ps2pdf` then `pdftotext -layout`. The ligatures `ti`/`fi`/`ff` etc. are lost, which does not affect the label patterns used.
- Cow chapters 2-11: no freely available representation (sources/README.md), so no denominator: **unknown**, not zero.

## Frozen rule (before counting)
Denominator = items the manuscript itself numbers, by class:
sections `n.k` (k≥1) from its table of contents; results (Theorem/Proposition/Lemma/Corollary `n.k.m` at a line start in the body); definitions (`Definition n.k.m` at a line start); examples; problems (`n.k.m` at a line start followed by 2+ spaces).
Numerator = distinct (class, label) pairs cited by locator anywhere in `library/**.md`, `research/**.md|.tsv`, attributed to a book by the nearest preceding `cow|acow|appcw` token on the line, else the file's only book token (87 citations left unattributed and uncounted). A section is cited if its label or any item inside it is. Ranges `a.b.c-a.b.d` expand. This is a **lower bound of what is documented**: free-text references that do not use the locator form are missed, and a cited locator does not mean the argument is reproduced. It says nothing about verification (second reading); `verified` stays unknown.
Accuracy check: independent grep of acow ch.5 and ch.8 gives 36 and 41 results against the counter's 32 and 32 (the grep includes cross-references that begin a line, so the counter is the stricter), and sections match the TOC by eye for acow-2, acow-5, acow-9, appcw-5, appcw-10 (appcw-10 initially gave 8 of 9; fixed lowercase section titles).

## Known blind spots (denominator, not mathematics)
- Definitions are mostly unnumbered in acow/appcw: `defs` is nearly 0 and is not a denominator.
- Chapters where a class counts 0 (appcw-1, 3, 5 results; appcw-4/6/8/10 problems; acow-9 problems) may have no numbered items of that class or an unlabelled style: unknown which.
- Manuscript numbering may differ from the printed edition (sources/README.md); locators here are manuscript ones.
- cow-1: 4 sections, 13 results, 2 examples from the 17-page chapter; its problems are unlabelled in the PostScript text (unknown).

## Result
`counts.tsv`: denominators and cited counts per row. Totals over acow+appcw: 129 sections, 23 with a cited locator; 592 results, 72 cited. Rows with no cited section locator: acow-3, 4, 9, 11, 12, 13; appcw-2, 3, 4, 5, 6, 7, 9, 10 (appcw-1 and 8 have one section each).
