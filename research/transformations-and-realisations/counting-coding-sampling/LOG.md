# Counting, coding and sampling with words (Lothaire III, ch. 9)

Investigation `transformations-and-realisations--counting-coding-sampling`, mechanism `appcw-9-ranking-unranking-sampling`. Opened 2026-12-07 under the 7 December campaign leads (docs/campaigns/2026-12-07.md, lead 3). Surface row `appcw-9`: 0 of 38 manuscript pages cited before this investigation.

## Frozen before reading (2026-12-07T09:10Z)

**Question.** Which constructions, main theorems with their hypotheses, and transferable arguments of chapter 9 of `appcw` can be recorded as locally intelligible library records with standing, and which finite or computable statements admit executable witnesses?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, re-verified locally 2026-12-07 before use); chapter 9 is manuscript pp. 443-480, PostScript ordinals 455-492 (sources/navigation.tsv). Converted locally with Ghostscript `ps2pdf` and `pdftotext -layout`; the conversion is a working copy, neither it nor extracted text is committed. Printed (2005) locators are unknown throughout.

**Range and completeness rule.** Read every page 443-480 (introduction, sec. 9.1-9.3, Problems, Notes). A numbered item (definition, proposition, theorem, lemma, corollary, example labelled in the manuscript) counts as covered when a record cites it with its manuscript page and either paraphrases it with hypotheses or states explicitly why it is only pointed at. The item census is taken from the text itself during the read and recorded below before records are written.

**Accuracy rule.** Paraphrase only; no transcription. Every assertion carries one standing: source-stated (with page and item), independently-proved (argument written here), computational-evidence (script and output committed), or unknown. A finite check never upgrades a general statement beyond computational-evidence.

**Executable witnesses.** For each counting statement whose small cases are enumerable, a brute-force enumerator independent of the source's formula, compared against the formula for all n up to a bound fixed in the script before running. Bijections (cycle lemma, Catalan factorisation, closure/opening) are checked forward and inverse on every object up to a stated size.

**Budget.** About four hours of wall time and no single computation over 10 minutes. Stop on budget with an exact handoff of the uncovered items.

## Item census (taken during the read, 2026-12-07, before any record was written)

All of pp. 443-480 read. Manuscript pp. 480 is blank after the Notes. Numbered items, with manuscript page:

- Sec. 9.1 (13): Lemma 9.1.1 Catalan's factorisation (447); Propositions 9.1.2 (448), 9.1.3 (448-449, two proofs), 9.1.4 (449); unnumbered half-plane loop sum (449); equation (9.1.2)-(9.1.3) and Proposition 9.1.5 (450); Corollary 9.1.6 (451); Propositions 9.1.7 (451), 9.1.8 and 9.1.9 (452); unnumbered non-algebraicity of quadrant walks (452); Lemma 9.1.10 cycle lemma (453); Corollaries 9.1.11 (453-454) and 9.1.12 (454); Proposition 9.1.13 (455, two proofs; bijection phi/psi 455-456).
- Sec. 9.2 (10): Lemma 9.2.1 RandPerm (458); Proposition 9.2.2 Staircase (459); Lemma 9.2.3 (460, proof left to the reader); Proposition 9.2.4 Unimodal (461) with the unnumbered count of unimodal polygons; Lemma 9.2.5 with CheckSimple (462); Propositions 9.2.6 and 9.2.7 Convex rejection (463); Lemma 9.2.8 directed animals as strict pyramids (464) and the unnumbered bijection strict pyramids of n bricks with Motzkin prefixes of length n-1 (464); Corollary 9.2.9 (465); Lemma 9.2.10 Florentine rejection (466); unnumbered open problem on sampling S(w) with O(log Card S(w)) random bits (466).
- Sec. 9.3 (15): Lemmas 9.3.1 Dyck code and 9.3.2 prefix code (468); unnumbered optimal-coding remarks (469); Lemma 9.3.3 (469); Lemma 9.3.4 (470, two proofs); Lemma 9.3.5 (471) and Closure (472); Remark 9.3.6 (472); Theorem 9.3.7 (472); Corollary 9.3.8 RandMap (473); Lemma 9.3.9 (473, proof left to the reader); Lemma 9.3.10 (473-474); Proposition 9.3.11 (474); Lemmas 9.3.12 and 9.3.13 (475); Opening (476); Proposition 9.3.14 edge-map (476); Theorem 9.3.15 EncodeMap (477).
- Problems (15): 9.1.1-9.1.6, 9.2.1-9.2.5, 9.3.1-9.3.4 (477-478). Notes (478-479).

Total: 38 numbered items, 15 problems. Records planned: the cycle lemma and its generalisation (law), Catalan's factorisation (construction), walk counts in sectors (law), cycle-lemma and rejection samplers for polygons and animals (construction), blossoming-tree closure and opening for 4-valent and planar maps (construction).

## Results (2026-12-07)

Scripts and outputs: `walks.py`/`walks.out` (sec. 9.1), `cyclelemma.py`/`cyclelemma.out` (Lemma 9.1.10 and its k-fold form), `polyominoes.py`/`polyominoes.out` (sec. 9.2), `maps.py`/`maps.out` (sec. 9.3). Runs that failed under a frozen check are kept unchanged as `walks.run1.out` and `polyominoes.run1.out`; their reruns report the same disagreements as counterexamples and check the repairs. Every run exits 0 except the two kept first runs. Findings are in `findings.tsv`.

- Sec. 9.1: all counts and both bijective proofs check. The closed form printed in Prop 9.1.9 is false; a corrected form is proved.
- Sec. 9.2: Staircase, Unimodal and Convex (with an exact simplicity test) are exactly uniform bijections onto brute-force polyominoes. The printed CheckSimple accepts non-simple walks; a repair agrees on all codes tested. Prop 9.2.7 fails for p = 0; choosing the orientation so that q <= p repairs it empirically.
- Sec. 9.3: blossoming-tree counts, balance, printed Closure, Theorem 9.3.7 (full bijection n <= 4, injective n <= 6), RandMap uniformity, Lemma 9.3.12 (both directions), the breadth-first part of Prop 9.3.11, and the edge-map (n <= 4) all check.
- Coverage against the census: all 38 numbered items are cited by page in the five records. 9 of the 15 problems are cited with a check or an explicit not-attempted note (9.1.3, 9.2.1, 9.2.2 checked); the rest are cited as exercise statements only.

Not done within budget, an exact handoff: the Opening algorithm with its leftmost tie-break (Prop 9.3.11 is checked only for its breadth-first part); EncodeMap's output; the bijection strict pyramids <-> Motzkin prefixes (counts only); Problems 9.1.5, 9.1.6, 9.2.3-9.2.5, 9.3.1-9.3.4; a proof that the sum in Prop 9.1.9 equals C_n C_{n+1}; and whether the 2005 printing corrects Prop 9.1.9 and CheckSimple.

Items with finite executable checks (30 of 38): 9.1.1-9.1.13 (all 13); 9.2.1-9.2.7 and 9.2.10 (8; 9.2.8 and 9.2.9 only through the count of directed animals); 9.3.3-9.3.9, 9.3.12, 9.3.14 (9; 9.3.9 as an instance on closures). Not executed: 9.2.8, 9.2.9 (bijection), 9.3.1, 9.3.2 (used to generate trees, not tested as a bijection), 9.3.10, 9.3.11 (breadth-first part only), 9.3.13, 9.3.15 (arithmetic only). This list is the basis of the `verified` entry written on surface row appcw-9.
