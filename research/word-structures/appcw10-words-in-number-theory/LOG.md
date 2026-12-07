# Words in number theory (Lothaire III, ch. 10)

Investigation `word-structures--appcw10-words-in-number-theory`, mechanism `appcw10-words-in-number-theory`. Opened 2026-12-07 under the 7 December campaign leads (docs/campaigns/2026-12-07.md, lead 3). Surface row `appcw-10`: copy pinned, end page not in sources/navigation.tsv, 0 cited pages before this investigation.

## Frozen before reading (2026-12-07T21:20Z)

**Question.** Which constructions, main theorems with their hypotheses, and transferable arguments of chapter 10 of `appcw` can be recorded as locally intelligible library records with standing, which finite or computable statements admit executable witnesses, and where does the chapter end in the pinned manuscript?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, fetched from the registered URL and re-verified locally 2026-12-07 before use). Converted locally with Ghostscript `ps2pdf` and `pdftotext -layout`; neither the conversion nor extracted text is committed. Printed (2005) locators are unknown throughout.

**End page (observed before the read, from running heads).** Manuscript p. 481 is PostScript ordinal 493 (sources/navigation.tsv). The chapter's table of contents (p. 481-482) lists Problems at p. 525 and Notes at p. 531; running heads read "Notes" on pp. 531 and 533 and "Words in Number Theory" on pp. 532 and 534; p. 535 (ordinal 547) is headed "References" and begins the book's bibliography. So chapter 10 is manuscript pp. 481-534, ordinals 493-546, 54 pages.

**Range and completeness rule.** Read every page 481-534 (introduction, secs. 10.1-10.9, Problems, Notes). A numbered item (definition, proposition, theorem, lemma, corollary, example labelled in the manuscript) counts as covered when a record cites it with its manuscript page and either paraphrases it with hypotheses or states explicitly why it is only pointed at. The item census is taken from the text during the read and recorded below before records are written.

**Accuracy rule.** Paraphrase only; no transcription. Every assertion carries one standing: source-stated (with page and item), independently-proved (argument written here), computational-evidence (script and output committed), or unknown. A finite check never upgrades a general statement beyond computational-evidence.

**Executable witnesses.** For statements with finite or computable content (fixed points and automata for the example sequences, kernel finiteness up to a bound, algebraic equations of Christol's theorem checked as power-series identities to a fixed precision over F_p, Tribonacci numeration and letter frequencies, the exchange of pieces and tiling statements as exact or floating checks to stated precision), a script independent of the source's argument compared against the statement up to a bound fixed in the script before running. Failed runs are kept unchanged.

**Budget.** About four hours of wall time and no single computation over 10 minutes. Stop on budget with an exact handoff of the uncovered items.
