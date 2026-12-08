claim: construction-discovery--acow3-locked-pattern-phase-descent
by: claude-code
outcome: done
evidence: library/laws/acow3-locked-patterns-phase-descent.md; research/construction-discovery/acow3-locked-pattern-phase-descent/ (LOG.md, findings.tsv, check.py, transport.py, classify2.py, runs/); frontier/surface.tsv

**What was asked:** take one, preferring construction discovery. Problem 3.2.2 of Lothaire II (acow-ms p. 116) asks whether every locked pattern (AG(p) connected) is 4-avoidable via w(1). An earlier census found no locked encounter on finite prefixes, with 13 cells left undecided. Does w(1) avoid every locked pattern, and what property carries the proof elsewhere?
**What I found:**
- **Phase-descent theorem (proved).** Let w be an infinite word and d >= 2. Suppose each letter of w occupies one residue class mod d, and for every phase r the d-blocks starting at dq + r are an injective coding of w[q]. Then w avoids every locked pattern. The residues label AG(p) constantly, so every |h(x)| is a multiple of d. Decoding at the common phase then gives a shorter occurrence of the same pattern.
- **Problem 3.2.2 (proved).** w(1) satisfies the hypotheses with d = 2: phi_1 gives phase 0, and psi_1(c) = b_{i(c)} a_{1-t(c)} gives phase 1. So w(1) avoids every locked pattern, and all 13 undecided census cells are avoided. The proof does not use the hint's decisive words or Lemma 3.2.5.
- **Sharpness.**
  - Problem 3.3.4's pattern abwbcxcaybazac is locked and has index 4 (source-stated), so the bound 4 is attained.
  - At d = 2 the mechanism needs at least 4 letters (proved).
  - All 48 four-letter morphism and start pairs that satisfy the hypotheses give one subshift up to renaming. This is computational evidence, from length-16 factor sets.
- **Cross-check.** All 18 length-8 patterns that the four-variable index table places at index 4 are locked. The theorem therefore proves their upper bound without the literature formula.
- **Provenance.** w(1) is exactly Baker, McNulty and Taylor's b4 (0->01, 1->21, 2->03, 3->23) after renaming (checked on 2^16 letters).
- **Non-locked patterns (proved).** The labelling is constant on each AG component, and a minimal occurrence labels at least two components differently. abcbabc and abcdadcb (the 4-tangram 03210123 in b4) are exact examples.
**What changed:** a new law record, `library/laws/acow3-locked-patterns-phase-descent.md`; a new investigation directory with its frozen LOG, findings and three scripts with outputs; and the "verified" column of surface row acow-3 (no new pages; the record is added to the documented list).
**What's next:** Which non-locked patterns w(1) avoids is still open. The descent invariant reduces it to occurrences whose components carry mixed residues, and a decorated-pattern recursion might decide it. Also open: whether Baker, McNulty and Taylor 1989 already contains this argument (not read), and Problem 3.2.3 (2-chops) now that 3.2.2 is proved.
**Caveats:** The proofs have no second reader. Uniqueness compares factors of length 16, not full languages. The index-4 lower bound is source-stated. Walnut was not built, so no automaton check was made. CPU use was under one minute.
**Incidents:** none
**Utility:** 3 | It turns an exercise and 13 unknown cells into a short proof with a reusable criterion (letters fix the residue and every phase is an injective block coding). The bound is attained, and the mechanism is unique in its smallest case.
