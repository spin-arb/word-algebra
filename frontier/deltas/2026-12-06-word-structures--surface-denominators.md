claim: word-structures--surface-denominators
by: claude-code
outcome: done
evidence: research/word-structures/surface-denominators/log.md; research/word-structures/surface-denominators/counts.tsv; research/word-structures/surface-denominators/count.py; frontier/surface.tsv

**What was asked:** Establish each surface row's denominator with its basis, so thin chapters are visible (owner direction on coverage balance).
**What I found:** acow and appcw have 129 numbered sections and 592 numbered results in the pinned manuscripts; cow-1 has 4 sections and 13 results. Library and research records cite a locator in 23 of the 129 sections and 72 of the 592 results. Fourteen acow/appcw rows have no cited section locator: acow-3, 4, 9, 11, 12, 13 and appcw-2 to 7, 9, 10.
**What changed:** Added a frozen counting rule and script, per-row counts and an item-level view (sections, results, examples, problems) beside the page-based `documented` figures already on master from #52; the surface rows keep that page basis and gain only the counts.tsv evidence path. `verified` stays unknown. cow-2 to cow-11 stay unknown: no free section-level contents exist.
**Validation:** Hashes of the three source files match the registry. Section lists were checked against the manuscript tables of contents for five chapters. Result counts were cross-checked by independent grep for two chapters; the counter is stricter. Type-aware citation matching fixed an early overcount where problems shared labels with results.
**What's next:** A first pass on a zero-cited row, for example acow-9 or acow-12, or appcw-2 (suffix structures). A second reader can sample the counts.
**Caveats:** Documented is a lower bound, since only the locator form is detected and 87 citations could not be attributed to a book. Definitions are mostly unnumbered, so their denominator is unusable. Manuscript numbering may differ from the printed editions.
**Utility:** 2 | Gives the coverage ordering the claims ask for, with a stated basis.
