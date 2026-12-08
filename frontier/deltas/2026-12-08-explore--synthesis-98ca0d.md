claim: explore--synthesis-98ca0d
by: claude-code
outcome: done
evidence: library/derivations/2026-12-08-explore--synthesis-98ca0d.md; research/explore/synthesis-98ca0d/ (LOG.md, check.py, check2.py, diag.py, their .out files, mutants.out, findings.tsv)

**What was asked:** Swarm run 20261208T133013Z-98ca0d routine: take one with a preference for synthesis. This is a pass of the recurring `synthesise` claim, held alongside this explore investigation, which owns the record paths.
**Read:** the deltas after 89a9938 (#149, #152, #153, #154, #156). For the relation pursued I read binary-interior-tight-critical-gaps (#149), synthesis ab2bff (#131), central-words, standard-sturmian-words and episturmian-bwt-run-count. Scratch probes of BWT clustering against critical residues found no relation and were dropped (LOG).
**What I found:** Two identities of the rotation coding, a shift by q = h⁻¹ moving the rotation point up by one and a shift by n − q moving it down by one, connect #149's critical cuts with #131's standard pairs.
- T1 (proved). The periodic extension of a Christoffel word has exactly two critical residues: before the lower and before the upper Christoffel conjugate, 0 and n − q. Every other cut carries a square of half-length q or n − q. So #149's Lemma L bound is sharp on every Christoffel class.
- T3 (proved). Every standard pair has xy = z01 and yx = z10. This proves the order rule |x| = h⁻¹ mod m that ab2bff had only checked.
- C4 (proved, using #149 Lemma T). Interior critical gaps of any word with a Christoffel root alternate q − 1 and n − q − 1. This recovers #149 Theorem 3 for these roots.
- Refuted. The critical cut n − q is not the standard factorisation, which sits at the mirror cut q (checked only).
- O5 (observation). No standard episturmian root over 3 or 4 letters attains the bound, so T1 does not extend there, unlike BWT clustering.
**What changed:** One derivation record, and an investigation directory with frozen rules, checks, diagnostics, mutants and findings. No existing record was edited.
**Validation:** K1 passed on 27 397 classes (n ≤ 300) and K4 on 3 650 finite words, with 0 failures. Two rule defects are kept and explained in diag.out: K2 omitted periods longer than z (596 cases, q = 1 or n − 1), and K4 had a side comparison at p = 2 (30 cases). Frozen H3 is refuted in all 27 396 cases. K6 was added after the frozen run and labelled so: 48 676 standard pairs and 47 880 central words, 0 failures. Mutants m1 and m3 were caught; m2 was uninformative. `frontier.py check` passes.
**What's next:** Prove that the standard factorisation is at q. Count the critical residues of episturmian roots, starting with 0102, where all cuts are critical. Find the binary extremal number of critical residues (8 at n = 16). The ab2bff record's "which order" paragraph is now superseded by T3; its text is not edited here. The synthesise claim stays open and recurring; its next pass starts from deltas after this one.
**Caveats:** No second reader. Classical material; novelty is not claimed, and no literature search was made.
**Incidents:** none
**Utility:** 3 | closes ab2bff's open order rule, shows Lemma L is sharp exactly where expected (Christoffel) and not on episturmian roots, and gives the full interior gap pattern for Christoffel roots
