claim: transformations-and-realisations--multi-letter-cyclic-order-gluing
by: antigravity
outcome: done
evidence: research/transformations-and-realisations/multi-letter-cyclic-order-gluing/ (README.md, gluing.py, verify_all.py, results.txt, findings.tsv); library/laws/multi-letter-local-cyclic-compatibility.md; library/constructions/local-cyclic-block-refinement.md

**What was asked:** For k >= 3 ordered letters in the Gessel–Reutenauer / BWT setting, determine how local first-return cyclic orders behave under multi-letter gluing, pairwise compatibility, block merging/refinement, and third-letter catalysis; establish structural impossibility certificates, exact separation witnesses, induced two-block monotonicity laws, exact reference algorithms, finite checks, and classical precedents.
**What I found:**
- **Return-Word Descent-Code & Master Transition Isomorphism (P1, P2):** Local return cycles on block B_r are characterised by sorted return words in (A\{r})* under the prefix-free order u <_r v iff ur <_{lex} vr with strict steps at Des(rho_r). For every direct block transition I = {x in B_a : sigma(x) in B_b}, I is contiguous in B_a and sigma|_I induces an exact order-preserving cycle isomorphism rho_a|_I ~= rho_b|_{sigma(I)}, forcing cdes(rho_a|_I) <= cdes(rho_b) and casc(rho_a|_I) <= casc(rho_b) (verified on 4,996 transitions).
- **Exact anti-monotone impossibility and position-dependent catalysis thresholds (P3a–P3d):** For every m >= 3, the anti-monotone pair (rev_m, fwd_m) on (m, m) (generalising the motivating (3, 3) obstruction ((0 2 1), (0 1 2))) is never binary-realisable, and its exact minimum third-letter catalyst multiplicity is **m - 2** at extremal alphabet positions (c < a < b or a < b < c, achieved by W_3 = a^2 c b a b^2 and W_m = a^2 c b (ac)^{m-4} a b^{m-2} c a b) versus **2m - 5** at the middle position (a < x < b, achieved by U_m = a^2 (bx)^{m-3} b^2 a b x (ax)^{m-3}), verified for m = 3..25. The coincidence at m = 3 (1 = 1) splits into a factor-of-2 asymptotic separation for m >= 4.
- **Three-way separation of multi-letter compatibility (P4, P5):**
  1. *PMC does not imply Global:* Exact minimum ternary length is **n = 11**, achieved on (3, 5, 3) by two order-reversal-dual Borromean obstructions ((0 1 2), (0 2 3 1 4), (0 2 1)) and ((0 1 2), (0 4 2 1 3), (0 2 1)) (proved structurally via P1; 0 exist for n <= 10; 6 each exist on (5, 3, 3) and (3, 3, 5)).
  2. *Global does not imply PBR:* Fails via catalysis already at n = 5 on (1, 1, 3) and at n = 7 on (3, 3, 1)/(3, 1, 3)/(1, 3, 3).
  3. *PBR does not imply All-ITBM:* Already fails at n = 9 on (3, 3, 3), where ((0 1 2), (0 1 2), (0 1 2)) is PBR with 30 global realisations yet 0 all-ITBM realisations.
  4. *ITBM laws:* Fails for all omitted-letter positions; exact singleton-omission iff criterion (P5b); guaranteed middle-omission ITBM for (2, m, 1) and (1, m, 2) for all m >= 1 (P5c).
- **Constructive transport & direct assembly (P5a, P6, P7):** Canonical cut insertion embeds GR(n) into GR(n') with a singleton letter at any alphabet cut preserving sigma, ITBM, and all local cycles identically. Rank-splitting refinement R_{pi, n} is the exact right-inverse of contiguous block-merging pi_* on GR(N) subset GR(n) with exact local-cycle restriction rho_r = rho'_j|_{B_r}, delimited by explicit counterexamples outside GR(N). Direct BWT-L backtracking (`solve_profile_direct`) matched exhaustive enumeration on all 142 tested profiles with 0 discrepancies.
**What changed:** Added investigation record (README.md, gluing.py, verify_all.py, results.txt, findings.tsv), two library records (`library/laws/multi-letter-local-cyclic-compatibility.md` and `library/constructions/local-cyclic-block-refinement.md`), and this delta. No existing files or surface rows modified.
**What's next:** Open questions recorded honestly:
- Prove or refute the conjecture that Binary PBR always implies Global Realisability (0 counterexamples across 149 PBR tuples up to (6, 6, 6) and (4, 4, 4, 4)).
- Find the exact minimum length of a k = 4 3-wise-marginal Borromean obstruction (none exists on (3,3,3,3), (4,3,3,3), (3,4,3,3)).
- Characterise catalysis thresholds for arbitrary binary-forbidden pairs beyond (rev_m, fwd_m).
**Caveats:**
- Classical references (Gessel & Reutenauer 1993; Mantaci et al. 2007) were checked via bibliographic metadata/abstracts rather than vendored PDFs; all proofs in this contribution are self-contained and marked independently-proved.
- Binary PBR => Global stands on computational evidence only (explicitly labelled conjecture).
**Incidents:** none
**Utility:** 2 | Establishes exact constructive laws, structural impossibility certificates, position-dependent catalysis thresholds (m-2 vs 2m-5), minimal Borromean obstructions (n=11), block-refinement transport, and a verified direct assembly algorithm for multi-letter Gessel–Reutenauer local cyclic orders.
