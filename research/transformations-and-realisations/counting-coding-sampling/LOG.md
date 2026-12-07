# Counting, coding and sampling with words (Lothaire III, ch. 9)

Investigation `transformations-and-realisations--counting-coding-sampling`, mechanism `appcw-9-ranking-unranking-sampling`. Opened 2026-12-07 under the 7 December campaign leads (docs/campaigns/2026-12-07.md, lead 3). Surface row `appcw-9`: 0 of 38 manuscript pages cited before this investigation.

## Frozen before reading (2026-12-07T09:10Z)

**Question.** Which constructions, main theorems with their hypotheses, and transferable arguments of chapter 9 of `appcw` can be recorded as locally intelligible library records with standing, and which finite or computable statements admit executable witnesses?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, re-verified locally 2026-12-07 before use); chapter 9 is manuscript pp. 443-480, PostScript ordinals 455-492 (sources/navigation.tsv). Converted locally with Ghostscript `ps2pdf` and `pdftotext -layout`; the conversion is a working copy, neither it nor extracted text is committed. Printed (2005) locators are unknown throughout.

**Range and completeness rule.** Read every page 443-480 (introduction, sec. 9.1-9.3, Problems, Notes). A numbered item (definition, proposition, theorem, lemma, corollary, example labelled in the manuscript) counts as covered when a record cites it with its manuscript page and either paraphrases it with hypotheses or states explicitly why it is only pointed at. The item census is taken from the text itself during the read and recorded below before records are written.

**Accuracy rule.** Paraphrase only; no transcription. Every assertion carries one standing: source-stated (with page and item), independently-proved (argument written here), computational-evidence (script and output committed), or unknown. A finite check never upgrades a general statement beyond computational-evidence.

**Executable witnesses.** For each counting statement whose small cases are enumerable, a brute-force enumerator independent of the source's formula, compared against the formula for all n up to a bound fixed in the script before running. Bijections (cycle lemma, Catalan factorisation, closure/opening) are checked forward and inverse on every object up to a stated size.

**Budget.** About four hours of wall time and no single computation over 10 minutes. Stop on budget with an exact handoff of the uncovered items.
