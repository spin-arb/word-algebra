# appcw labelled-item census (denominator for surface.tsv appcw rows)

Question: how many numbered statement-like items does each chapter of the appcw manuscript carry, so that coverage percentages for appcw-1..10 have an explicit denominator?

## Frozen rule (written before the counts were inspected beyond the first probe)
- Source: `appcw-ms` (sources/representations.tsv), gzip sha256 `a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825`, verified after retrieval. Extracted with Ghostscript 10.02 `txtwrite` (`gs -q -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=appcw.txt appcw.ps`); extraction sha256 `a4c4af4c09bfa38f8389279dcfd2bfe16c97351c9356e41e856283b70259aad5` (extraction is tool-version dependent).
- An item is a distinct label `N.M` or `N.M.K` appearing at the start of a line as `<Head> N.M(.K). `, Head in Theorem, Lemma, Proposition, Corollary, Definition, Example, Algorithm, Problem, Conjecture, Exercise, Remark, Fact, Claim, Property (or ligature-truncated forms, counted as `truncated`). Figures, tables and sections are excluded. Script: `census.py`; output: `census-output.tsv`.
- Locators are manuscript labels, not printed-edition locators (printed correspondence unknown, see sources/README.md).

## Result (observed)
| ch | items | note |
|---|---|---|
| 1 | 44 | 43 Examples, 1 truncated; no labelled Theorems (algorithmic chapter) |
| 2 | 45 | |
| 3 | 0 | no `3.M` labelled items under this rule; chapter uses other presentation. Denominator **unknown**, not zero |
| 4 | 6 | few labelled items; most content unlabelled |
| 5 | 0 | as chapter 3: **unknown**, not zero |
| 6 | 32 | |
| 7 | 44 | |
| 8 | 33 | |
| 9 | 35 | |
| 10 | 56 | |

## Limits (standing: observed, unverified by a second reader)
- Undercount is likely where Ghostscript broke ligatures or wrapped the label (`orem`, `tion` heads); only 2 truncated hits were seen. Items labelled `Definition` appear not to occur in this manuscript under this pattern; unnumbered definitions are not counted.
- The rule measures labelled items, not mathematical content; chapters 1, 3, 4, 5 are poorly measured by it. A better denominator for those would need a different unit (sections or algorithms); that is open.
- Numerators (records located at items) are unknown: library records cite appcw by chapter prose, not item labels. surface.tsv `documented`/`verified` therefore stay `unknown`.
