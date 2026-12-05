# Investigation log: period sets of finite words

Lease: `hold/factorisation-and-periodicity--period-sets`, mechanism `acow:ch8:period-sets`.
Append-only. Earlier entries are never edited; corrections are new entries.

## Entry 1, 2026-12-05: frozen question, sources, rules and budget

**Question.** Which sets Π ⊆ {0,…,n} are the sets of periods (0 included) of a word of length n? Source statement: acow, Theorem 8.1.11 (characterisation of Guibas and Odlyzko, condition 4 attributed by the chapter notes to Breslauer and others). Deliverables: a located audit of the manuscript argument; an explicit, deterministic binary realisation with an independently written proof; an exhaustive computational witness for small lengths; library records with standing on every assertion.

**Source pins.** Registry `acow`; representation `acow-ms` (gzip sha256 `24d07369…abd8e`, decompressed `livre.ps` sha256 `8b0beed1…20218`, both re-verified locally on 2026-12-05 against `sources/representations.tsv`). Navigation: chapter 8 starts at manuscript page 237 (`sources/navigation.tsv`). Read range: manuscript pp. 237–245 (Section 8.1.1–8.1.3: Lemmas 8.1.1–8.1.3, Theorem 8.1.4, Theorem 8.1.11 with proof and worked example), p. 269–270 (Problems 8.1.1, 8.1.4, 8.1.9) and the chapter notes naming Guibas and Odlyzko 1981. Printed-edition page numbers: unknown. Working copy produced locally with Ghostscript `ps2pdf` and `pdftotext`; neither is committed.

**Accuracy and proof obligations.**
1. Each audit item names the manuscript page and numbered item and says precisely what is wrong or missing; nothing is reported as an error of the printed edition (unknown).
2. Every proof in the library records is written independently, states its hypotheses, and handles the empty word, n = 0 and n = 1, and the last index h = s.
3. Finite enumeration is reported as computational evidence only; the general statements rest on the written proofs.

**Frozen computational rules** (fixed before any measured run; the script is `witness.py` in this directory):
- E1 (characterisation). For every n = 0,…,18: the family of period sets of binary words of length n equals the family of sets Π with 0, n ∈ Π satisfying condition 3, and equals the family satisfying condition 4. For every n = 0,…,11: the family of period sets of all words of length n over any alphabet (enumerated as restricted-growth strings, one per letter-renaming class) equals the binary family.
- E2 (construction). For every n ≤ 18 and every Π satisfying condition 4, the explicit construction (see the construction record) returns a binary word whose period set is exactly Π.
- E3 (filler lemma). For every nonempty binary word w with |w| ≤ 14 and every 1 ≤ m ≤ |w|+3, and for every nonempty ternary w with |w| ≤ 8 and 1 ≤ m ≤ |w|+2 and all ordered pairs of distinct letters: at least one of w aᵐ w, w bᵐ w has least period |w|+m.
- A single failure of any rule is reported as a failure, not repaired by changing the rule.

**Budget.** One session, at most about four hours of work, one pull request. Stop with a recorded handoff if the proof of the filler lemma or of the construction cannot be completed.

## Entry 2, 2026-12-05: exploration before freezing (recorded for provenance)

Tried deterministic fillers for the manuscript's Case 1 on binary w with |w| ≤ 10 and m ≤ 8 (scratch script, not kept): the constant word on the complement of the first letter, on the complement of the last letter, and four mixed patterns. All six fail (the constant ones first fail at w = aba, m = 1: abababa has period 2). Then checked whether *one of the two constant fillers* aᵐ, bᵐ always works for nonempty binary w, |w| ≤ 13, m ≤ |w|+3: no failure. This suggested the filler lemma, whose proof is in the construction record. The choice rule actually used is "aᵐ if it works, otherwise bᵐ", checked by computing the least period, not a closed-form choice.

## Entry 3, 2026-12-05: results

- **E1** pass for every n ≤ 18. The binary period sets, condition 3 and condition 4 give identical families. For n ≤ 11, the all-alphabet family, enumerated over restricted-growth strings, equals the binary family. The counts for n = 0, …, 18 are 1, 1, 2, 3, 4, 6, 8, 10, 13, 17, 21, 27, 30, 37, 47, 57, 62, 75, 87. These agree for n = 1, …, 18 with the OEIS A005434 b-file, retrieved 2026-12-05 as an external cross-check after the run.
- **E2** pass for every set satisfying condition 4 with n ≤ 18. For the source's example {0, 11, 14, 17, 18}, the construction returns abbabbaaaaaabbabba, the source's word.
- **E3** pass: 1 048 568 binary and 560 952 ternary cases, no failure.
- Full run: `python3 -I witness.py`, 7.1 s, output `ALL PASS`.
- **Proofs.** The filler lemma, the realisation and the necessity direction are written in the two library records.
- **Audit.** Recorded in `audit.md`, items A1–A5.
- **Exploratory, not frozen.** `manuscript_procedure_check.py` covers the source's letter-by-letter Case 1 procedure, under two readings of its insertion order, for binary |w| ≤ 11 and m ≤ |w| + 3: 53 244 cases, never stuck.
- **Not done; next levers.** No independent second reading of the proofs yet; the records are provisional until one exists. There is no closed-form rule for which constant filler works. Asymptotics of the count were not attempted. The errata file was not consulted for A1 and A2.
