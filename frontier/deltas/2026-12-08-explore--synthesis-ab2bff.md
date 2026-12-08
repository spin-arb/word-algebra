claim: explore--synthesis-ab2bff
by: claude-code
outcome: done
evidence: library/derivations/2026-12-08-explore--synthesis-ab2bff.md; research/explore/synthesis-ab2bff/ (LOG.md, check.py, check.out, mutants.out, findings.tsv)

**What was asked:** Swarm run 20261208T065051Z-ab2bff routine: take one with a preference for synthesis. This is the second pass of the recurring `synthesise` claim, held alongside this explore investigation, which owns the record paths.
**Read:** all deltas between b1dc934 and 466adcf (PRs #116-#129). Three live holds already cover the threads left open by the last synthesis (evacuation, Sturmian bispecial thresholds, multipattern correlation), so those were not pursued. For the relation pursued I read two-element-code-ambiguity (#119), fine-wilf, central-words, standard-sturmian-words and sturmian-morphisms.
**What I found:** The #119 proof of acow Problem 6.3.5 strips the shorter word off the longer. That step is the exact inverse of the Γ, Δ moves that generate standard pairs. Read as a Euclid descent, it gives:
- A. An exact formula for |xy ∧ yx|, and the bound |x| + |y| − gcd − 1 without Fine and Wilf. Equality holds exactly when (x, y) is a standard pair under a block morphism 0 ↦ uα, 1 ↦ uβ with |u| = gcd − 1. There are k^gcd (k − 1) such pairs for each pair of lengths.
- B. Fine and Wilf and its gcd-d extremal words, derived from the code lemma with no period graph.
- C. A standard pair is the two prefixes of its central word whose lengths are its two periods. This answers an open item of central-words and of the 5 December Fine-Wilf delta. The order rule |x| = h⁻¹ mod m is checked only.
- D. Over two letters with coprime lengths, the codes of latest first-factor decision are exactly the standard Sturmian morphisms.
**What changed:** One derivation record, and an investigation directory with frozen rules, a checker, its outputs, a mutation run and findings.
**Validation:** Exhaustive checks: 1.83M binary and 0.75M ternary pairs, 4 694 standard pairs, 1 101 central words, and 1.03M coprime binary pairs against ⟨E, φ⟩. Zero failures, except that the frozen C3 failed on all 60 cases where one length divides the other. There "not period gcd" is impossible: a rule defect, kept and reported, and the hypothesis is now stated. Three mutants were caught. `frontier.py check` passes.
**What's next:** Prove the order rule of C. Compute the word-counted deciphering delay of the extremal codes. Read arXiv 2110.01120, which uses the same reduction, to settle novelty. The synthesise claim stays open and recurring; its next pass starts from deltas after 466adcf.
**Caveats:** No second reader. A, B and D rest on the #119 lemma (independently proved, no second reader) and on source-stated acow Cor. 6.2.5, Thm 2.2.11 and Prop. 2.3.11. Novelty is not claimed: the literature check was one search.
**Incidents:** none
**Utility:** 3 | turns a cited bound into an exact theorem with equality cases, re-derives Fine-Wilf from the ch. 6 code lemma, and closes the open "standard pair from the central word" item
