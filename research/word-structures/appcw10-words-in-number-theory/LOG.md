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

## Item census (taken during the read, 2026-12-07, before any record was written)

All of pp. 481-534 read. Numbered items, with manuscript page:

- Sec. 10.1 (6): Remark 10.1.1 distance on A^omega and on A* u A^omega (483); Remark 10.1.2 morphisms, iterates, d-uniform (483); Proposition 10.1.3 convergence to h^omega(a) (483-484); Remark 10.1.4 fixed point convention (484); Proposition 10.1.5 fixed points of d-morphisms as u_{dn+r} = h_r(u_n) (484-485); definitions of morphic and automatic sequences (485, unnumbered); Remark 10.1.6 (485); unnumbered examples 10.1.4.1-10.1.4.5 Fibonacci, Tribonacci, Thue-Morse, Rudin-Shapiro, paperfolding with the perturbed-symmetry characterisation (proof left to the reader) (485-487).
- Sec. 10.2 (15): d-kernel definition (487); Remark 10.2.1 (488); Proposition 10.2.2 (488-489); Remark 10.2.3 (489); unnumbered kernels of Thue-Morse, Rudin-Shapiro, paperfolding (489-490); Propositions 10.2.4, 10.2.5, 10.2.6 (490-491), 10.2.7 (491-492); Remark 10.2.8 (492); Proposition 10.2.9 (492); Corollaries 10.2.10 (492-493), 10.2.11 (493); Proposition 10.2.12 (493-495); density and frequency definitions (495); Lemma 10.2.13 (495); incidence matrix and Remark 10.2.14 (495); Proposition 10.2.15 (496).
- Sec. 10.3 (4): K[[X]], K((X)), algebraicity (496-497); Remark 10.3.1 (497); unnumbered Thue-Morse quadratic equation (497); lambda_r (498); Lemma 10.3.2 (498, proof left to the reader); Proposition 10.3.3 (498-499); Theorem 10.3.4 Christol (499-501).
- Sec. 10.4 (2): Carlitz series Pi_q (502); Remark 10.4.1; Theorem 10.4.2 (502-503).
- Sec. 10.5 (2): Proposition 10.5.1 (503-504); Remark 10.5.2 (504).
- Sec. 10.6 (3): Theorem 10.6.1 Ridout, without proof (504); Corollary 10.6.2 (505); overlap definition; Theorem 10.6.3 (505-506).
- Sec. 10.7 (5): incidence matrix M_sigma, Pisot root beta, eigenvectors, abelianisation f, broken line (506-507); Tribonacci numbers (507); Lemma 10.7.1 normal T-representation (508); Lemma 10.7.2 normal Tribonacci representation of prefixes (508-509); Remark 10.7.3 (509); Proposition 10.7.4 bounded discrepancy (510-511); Remark 10.7.5 (511).
- Sec. 10.8 (19): pi_0, (10.8.1), R, L_0 (511); Proposition 10.8.1 (512); Lemma 10.8.2 (512); Theorem 10.8.3 Kronecker, without proof (512); Remark 10.8.4 (513); delta, B, (10.8.3) (513); Proposition 10.8.5 (513); Remark 10.8.6 (513-514); R_i (514); Lemma 10.8.7 (514-515); Lemma 10.8.8 exchange of pieces (515-516); Remark 10.8.9 (516); Rauzy norm (516); Lemma 10.8.10 (517); Remark 10.8.11 (517); Proposition 10.8.12 (518); Lemma 10.8.13 (518-519); Lemma 10.8.14 (519); Remark 10.8.15 (520); Theorem 10.8.16 (520); cut and project scheme, model set, Meyer set (521); Remark 10.8.17 (521); Theorem 10.8.18 (521-522); Remark 10.8.19 (522).
- Sec. 10.9 (1): best approximations (522); Theorem 10.9.1 with four assertions (522-524).
- Problems (15): 10.4.1; 10.5.1 (parts a-h); 10.5.2; 10.7.1 (a-f), 10.7.2-10.7.5; 10.8.1-10.8.6 (525-531). Notes (531-534).

Total: 57 numbered items, 15 problems. Defects noticed during the read, to be tested or argued before they are recorded: Proposition 10.2.4 uses an undefined q (its proof needs q = d); Corollary 10.2.10's proof applies Proposition 10.2.9 with a = d' - 1 where a = d' is needed; Corollary 10.2.11's maps and indices (A -> A, h_{d'}, u for the image sequence); Lemma 10.2.13 as stated (non-negative column-stochastic matrices need not have convergent powers) and the step of Proposition 10.2.15 that relies on it; Proposition 10.2.15's proof cites itself for the lemma; Proposition 10.3.3 mixes alpha and t in q := p^t; the Rauzy-norm matrix M on p. 516 has proportional rows (singular as printed); Proposition 10.8.12 cites Lemma 10.8.13 for the constant of Lemma 10.8.10.

Records planned: automatic sequences and kernels (structure + laws), Christol's theorem with its kernel/Frobenius argument and the transcendence applications (law), the Tribonacci numeration and Rauzy fractal with the toral-translation coding and best approximations (construction).

## Results (2026-12-07)

Scripts and outputs: `automatic.py`/`automatic.out` (secs. 10.1-10.6, Problems 10.4.1, 10.5.1), `tribonacci.py`/`tribonacci.out` (secs. 10.7-10.9, Problem 10.7.1). Both final runs exit 0; `automatic.py` exits 0 while reporting the expected FAIL line for Problem 10.4.1 as printed. Failed runs are kept unchanged:
- `automatic.run1.out`: a Cauchy-product kernel bound too small (k <= 6) and a wrong expectation that Thue-Morse has an overlap.
- `tribonacci.run1.out`: the printed Euclidean reading of the Rauzy norm, which puts every constant off by sqrt(2).
- `tribonacci.run2.out`: an assertion of conjugacy where the printed M gives minus the conjugate, and an absent scipy.
- `tribonacci.run3.out`: right-special factors looked up among length-n factors.
Findings are in `findings.tsv`.

Records: library/structures/automatic-sequences-and-kernels.md (secs. 10.0-10.2), library/laws/christol-algebraic-automatic.md (secs. 10.3-10.6, Problems 10.4.1, 10.5.1, 10.5.2), library/constructions/tribonacci-numeration-and-rauzy-fractal.md (secs. 10.7-10.9, Problems 10.7.1-10.8.6).

Coverage against the census: all 54 pages (481-534) are cited by the three records, and all 57 numbered items are cited with their page. All 15 problems are cited as exercise statements. Problems 10.4.1, 10.5.1 (f-h), 10.7.1 (c, e) and 10.7.2 also carry a check or an argument.

Not done within budget, an exact handoff:
- Theorem 10.9.1(2).
- Problems 10.5.2, 10.7.3-10.7.5, 10.8.1-10.8.6 beyond citation.
- An exact (non-proxy) check of the toral coding of Theorem 10.8.16.
- Lemma 10.3.2 for q = p^t with t > 1.
- A second reader for the repaired proof of Proposition 10.2.15 and for the Rauzy-norm normalisation.
- Whether the 2005 printing corrects Problem 10.4.1, Lemma 10.2.13 and the Rauzy norm.
