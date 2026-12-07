# appcw ch. 4: statistical natural language processing (weighted transducers)

Investigation `transformations-and-realisations--appcw4-weighted-transducers`, mechanism `appcw4-statistical-language-processing`. Append-only.

## Frozen before any code ran (2026-12-07)

**Question.** Which constructions, hypotheses and transferable arguments of Lothaire III ch. 4 (semirings; weighted transducers; composition and its epsilon filter; weighted determinization and the twins property; weight pushing; weighted minimization; the transducer cascade of speech recognition) can be recorded as locally intelligible records with standing, and which finite statements admit executable witnesses checked against brute force taken directly from the definitions (equation 4.1.1 and 4.2.1)?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, re-verified locally 2026-12-07; decompressed mainappcow.ps sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34). Chapter 4 is manuscript pp. 199-226, PostScript ordinals 211-238 (sources/navigation.tsv). The chapter is by M. Mohri (manuscript dated "Version June 23, 2004" in its running feet). Converted locally with Ghostscript `pdfwrite` and `pdftotext -layout`; figures were read from 260 dpi renders. Neither the conversion nor any extracted text is committed. Printed (2005) locators are unknown throughout.

**Range and completeness rule.** Read every page 199-226 (done before this rule was written down; no record or code existed then). The chapter's units are the numbered propositions and theorems (4.2.1-4.2.6), the numbered equations, the pseudo-code blocks, Figures 4.1-4.12 and the named definitions. A unit counts as covered when a record or findings row cites it with its manuscript page and either paraphrases it with hypotheses, checks it, or says why it is only pointed at (e.g. the source omits the argument).

**Accuracy rule.** Paraphrase only, no transcription. Every assertion carries one standing: source-stated (page and unit), independently-proved (argument written here), computational-evidence (script and output committed), or unknown. A finite check never upgrades a general statement beyond computational-evidence. Where the printed text or a figure and a computation disagree, both are recorded with the page, and the rendered page is re-read before the discrepancy is asserted.

**Executable witnesses.** One script, `wfst.py`, standard library only, exact arithmetic (integers, `fractions.Fraction`). Brute force means: enumerate accepting paths and sum their weights per (input, output) pair, straight from 4.1.1, for acyclic machines or for epsilon-free machines up to a stated string length.
(a) Epsilon-free composition (4.2.2 and the pseudo-code p. 202) against 4.2.1 on random cyclic epsilon-free transducers in the counting semiring (N, +, x), inputs up to length 5; Figure 4.1 rebuilt edge by edge.
(b) Epsilon composition: definition 4.2.1 vs (i) the naive generalisation that lets each machine move alone on epsilon and both jointly, (ii) the filter construction as printed on p. 204 (relabelling only), (iii) the filter with the usual epsilon self-loops added; random acyclic transducers with epsilon labels, counting semiring; Figure 4.2 instance.
(c) Proposition 4.2.1 by enumeration: all pairs of unital binary operations on sets of 2 and 3 elements satisfying the interchange law 4.2.4.
(d) Determinization (p. 206) over the tropical semiring: Figure 4.4(a)->(b); Figure 4.4(c) subset growth; random trim unambiguous automata, twins test (product-graph cycle potentials) against halting within a state cap; output equivalence to input on all strings up to length 6.
(e) Weight pushing (4.2.6-4.2.9) in the tropical and probability semirings: Figures 4.5(b),(c), 4.6(b),(c); Proposition 4.2.4 parts 1 and 2 on random automata.
(f) Minimization (Theorem 4.2.5): Figures 4.5(d) and 4.6; random deterministic tropical automata: equivalence and invariance of the minimal size under random redistribution of weights.
(g) Context-dependency transducer (pp. 218-219) for P = {p, q}: state and transition counts against Figure 4.9; for every phone string up to length 7, the set of inverse images.

**Budget.** About three hours of wall time; no single computation over 10 minutes. Stop on budget with an exact handoff of uncovered units.

## Census of units (from the read, before records)

| p. | unit | kind |
|---|---|---|
| 199-200 | introduction; Table 4.1 semirings | definitions |
| 200-201 | semiring, left semiring, commutative, (weakly) left divisible, cancellative, zero-sum-free; transducer 8-tuple; paths; regulated; 4.1.1 | definitions |
| 201-203 | composition 4.2.1, rule 4.2.2, pseudo-code, complexity, Figure 4.1 | construction, worked example |
| 203-205 | redundant epsilon paths (Figure 4.2), filter (Figure 4.3), special cases, non-commutative obstruction | construction, example, argument sketched |
| 205-206 | Proposition 4.2.1 with proof | proposition |
| 206-208 | determinization pseudo-code, residual invariant, non-halting, siblings/twins 4.2.5, Theorems 4.2.2-4.2.3, Figure 4.4 | construction, theorems (no proofs) |
| 209-211 | shortest distance 4.2.6, pushing 4.2.7-4.2.9, complexity, Proposition 4.2.4 with proof, Figure 4.5 | construction, proposition |
| 211-213 | minimization: definitions, Theorem 4.2.5, Figure 4.6, semiring change, Proposition 4.2.6 with proof | theorem, proposition |
| 213-215 | statistical formulation 4.3.1-4.3.4 | formulation |
| 215-217 | n-gram 4.3.5-4.3.8, Katz back-off 4.3.9, failure transitions, Figure 4.7 | model, worked example |
| 217 | pronunciation model, Figure 4.8 | model |
| 218-219 | context-dependency transducer definition, Figure 4.9 | construction |
| 219-220 | HMM transducer (Figure 4.10), 4.3.10-4.3.11, observation automaton (Figure 4.11) | model |
| 220-222 | Viterbi approximation 4.3.12-4.3.14, cascade (Figure 4.12), beam search | formulation |
| 222-225 | optimisations, auxiliary symbols, 4.3.15-4.3.16, pushing semiring choice, dialog grammars | construction, empirical claims |
| 225-226 | notes and attributions | notes |

## Attempt 1: witnesses and records (2026-12-07)

Ran `python3 -I wfst.py > wfst.out` (3 min 19 s, seed 20261207). One fix before the committed run: the path-by-path comparison in part (e) looked up the start state through a truthiness test that misread state 0; replaced by carrying the start state (the fix precedes the committed output; no verdict depended on the faulty version, which was never run to completion). Rendered pp. 203, 204, 205, 206, 208, 210, 212, 216 re-read at 260 dpi before any discrepancy was written.

Results are in findings.tsv. Records written: library/constructions/weighted-transducer-composition.md, library/constructions/weighted-determinization.md, library/laws/weight-pushing-and-weighted-minimization.md, library/constructions/speech-recognition-transducer-cascade.md.

Coverage: every page 199-226 is cited by at least one record with a paraphrase or an explicit pointer (28 of 28). Units only pointed at: the non-commutative pumping argument (p. 205, sketched by the source), proofs of Theorems 4.2.2-4.2.3 (not given), the efficient twins test (not given), the determinizability guarantee of auxiliary symbols (asserted), Katz discount values (not given), the empirical NAB and pruning claims.

Verified (computational evidence, no second reader): Figure 4.1, 4.4(b), 4.5(b), 4.5(c), 4.6(b), 4.6(c), 4.9 counts, 4.7(b) back-off state; composition, repaired filter, determinization, pushing (part 1 and corrected part 2), minimization over the stated finite ranges. Printed defects located: filter construction (p. 204), Proposition 4.2.4(2) (pp. 210-211), Figure 4.5(d) (p. 210), Proposition 4.2.6 proof step (p. 213); labelling slips in Figure 4.2 and pp. 217-218.

Next justified steps (not taken): a second reader for the repaired filter argument and corrected Proposition 4.2.4(2); proofs of Theorems 4.2.2-4.2.3 from the cited Mohri 1997 if a free copy exists; ch. 1 sec. 1.5 (unweighted transducers) which this chapter generalises.
