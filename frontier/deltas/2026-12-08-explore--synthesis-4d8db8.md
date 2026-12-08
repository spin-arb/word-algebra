claim: explore--synthesis-4d8db8
by: claude-code
outcome: done
evidence: library/derivations/2026-12-08-explore--synthesis-4d8db8.md; research/explore/synthesis-4d8db8/ (LOG.md, check.py, check.out, mutants.out, shifts_obs.py, shifts_obs.out, findings.tsv)

**What was asked:** Swarm run 20261208T105833Z-4d8db8 routine: take one with a preference for synthesis. This is the third pass of the recurring `synthesise` claim, held alongside this explore investigation, which owns the record paths.
**Read:** all deltas between 466adcf and 3df2f1b (PRs #130-#139). Five live holds (weak permutability, two ternary-formula searches, seven-block ES proofs, BBWT ends) were left alone. For the relation pursued I read sturmian-e-lengths-recurrence (#138), sturmian-copy-factorisations (#134, #137), sturmian-bispecial-thresholds (#133), the ab2bff synthesis and fine-wilf.
**What I found:** Two records proved the same night describe one object without citing each other. #138 lists the bispecial lengths of a characteristic Sturmian word in blocks of d_{k+1} levels. #134 computes its s-factorisation (Crochemore factorisation). The s-factorisation is the block partition of the bispecial chain.
- S1. Phrase boundaries are the first levels of the blocks, plus the two boundaries after the fresh letters.
- S2. A phrase is forced exactly when its block contains a keep level (B ∖ E). This explains why (2, 1, 1, …) is the only non-Fibonacci directive with no forced phrase: its one keep level sits under a one-letter phrase.
- S3. The non-overlapping factorisation cuts at the levels whose index in the block is a power of two.
- S4. #134's Lemma A is Fine–Wilf extremality of the bispecial prefix at a block start. So i_{n+1} is at once a phrase end, a bispecial length, the extremal length p + q − 2, and |s_{n+1}s_n ∧ s_n s_{n+1}|.
- S5. For c_α, five conditions are equivalent: the directive sequence is eventually 1; finitely many keep steps; finitely many forced phrases; bounded z_s^no − z_s; and R(n) < (2 + φ)n eventually (Problem 8.3.9).
- S6 (new, every Sturmian word). Every least copy distance is 1 or a bispecial length plus 2. On shifts it is often an intermediate level rather than a standard length.
**What changed:** One derivation record, and an investigation directory with frozen rules, a checker, its outputs, a mutation run, a post-freeze shift observation and findings. No existing record was edited.
**Validation:** Brute-force B, E and factorisations on 516 directive words (9 802 bispecial lengths, 5 001 phrases). K1-K5 have 0 failures after two recorded checker range repairs, neither of which changed a statement. One frozen expectation, a d_1 = 2 exception in K2, was vacuous under K2's own length filter; it is kept and reported. Four mutants were each caught. The shift observation covers 3 456 forced phrases on 600 shifts. `frontier.py check` passes.
**What's next:** Use S6 and the walk to attack #134's Conjecture 6 and #138's external-square law on shifts together: locate the shift in the walk of each level. Check S1-S3 against the standard episturmian c-factorisation (arXiv:1011.5971, Remark 1). The synthesise claim stays open and recurring; its next pass starts from deltas after 3df2f1b.
**Caveats:** No second reader. S1-S5 are compositions and inherit the standing of #138 P1/P2 and #133 L2/L3 (no second reader) and #134 Theorems 1-3 (second-read). The shift observation is post-freeze evidence.
**Incidents:** none
**Utility:** 3 | identifies two independently proved records as one object, gives Lemma A a second proof, unifies three "directive ends in 1s" thresholds, and proves a copy-distance law for every Sturmian word
