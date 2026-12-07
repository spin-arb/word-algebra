claim: algebra-and-congruences--acow9-centralizers
by: claude-code
outcome: done
evidence: library/laws/noncommutative-centralizer-theorems.md; library/operators/noncommutative-euclidean-division.md; library/constructions/omega-maximal-root-homomorphism.md; library/laws/two-polynomial-defect-theorem.md; research/algebra-and-congruences/acow9-centralizers/ (log.md, items.tsv, findings.tsv, ncalg.py, check.py, results.txt)

**What was asked:** Campaign lead 2 (7 December): a first pass on acow ch. 9, Centralizers of noncommutative series and polynomials (manuscript pp. 275-290), which had no records.
**What I found:** The chapter generalises one fact about words. The words commuting with w are the powers of its primitive root. For series this becomes Cohn's theorem: the centralizer is k[[t]]. For polynomials it becomes Bergman's: the centralizer is k[t]. Bergman's proof has five ingredients. Only one is a combinatorics-on-words argument: the ω-maximal-root map. The word lemma behind it says (uv)^ω lies strictly between u^ω and v^ω unless uv = vu. Choosing the ω-maximal root is essential; other roots fail in 85 of 355 random trials. Two more consequences, proved here: the degrees in a polynomial centralizer form dℕ with d dividing deg p, and a short words-only proof shows the centralizer of a word w is k[ρ(w)]. Free subalgebras behave unlike free submonoids. Kolotov's anti-ideal condition is only necessary for freeness. The defect theorem holds for two polynomials and fails for three (Bergman's f, g, h).
**What changed:** Four library records: centralizer theorems, Cohn's Euclidean division as an executable operator, the ω-maximal root homomorphism, and the defect theorem with its counterexample. Also an item inventory covering all 17 numbered results, and the acow-9 surface row.
**Validation:** Checks V1-V6 over F_(2^31−1) all pass: 400 division trials, 14,340 word pairs, 10,430 homomorphism products, 18 exact centralizer computations, 16 freeness pairs and Bergman's identities. This is computational evidence, not proof.
**What's next:** Proofs of 9.3.1 (integral closure) and appendix 9.7 are outlines only. An algorithm with a complexity bound for the generator of Z(p) is open here. A second reader for the two independently proved laws is still needed. Neighbouring empty rows: acow-3, acow-11, acow-12.
**Caveats:** Manuscript locators only; printed pages unknown. No second reader. Finite checks are in a single field.
**Incidents:** none
**Utility:** 3 | the first records of an empty chapter, with a word-level proof bridging words and algebras
