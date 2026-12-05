# Audit of acow-ms Section 8.1.3 (Theorem 8.1.11 and its proof)

Representation `acow-ms` (pins in `sources/representations.tsv`), manuscript pages 242–245. Correspondence to printed pages, and whether these points survive in the 2002 printing, is unknown. The author's errata file (`acow-errata`, which uses printed locators) was not consulted in this investigation.

| item | locator | finding | standing |
|---|---|---|---|
| A1 | ms p. 245, worked example after Theorem 8.1.11, step from w_2 to w_1 | The example states that δ_2 = 3 ≤ 18 − p_2 = 4 places it "in the first case". By the proof's own case split, that inequality is the second case. The step it performs, prefixing the length-3 prefix of w_2, is the second-case step. This is a label slip. The resulting word is correct. | observation (read from the manuscript; the word was recomputed by `witness.py`) |
| A2 | ms pp. 243–244, proof of 4 ⇒ 1, Case 1, the claim and its inductive step | The claim is that letters can be chosen so that w_h a_1 ⋯ a_m w_h has no period below δ_h. Its inductive step reuses the symbol n, already the word length, for the filler length. It then asserts without justification that the two candidate words both have a period at most \|w_h\| + ⌈n/2⌉ + 1. The induction hypothesis about the shorter filler is never visibly applied to the new words. The step as written does not establish the claim. The base step, via Problem 8.1.4, is sound. | observation (reading); the claim itself is true, by the independent filler lemma in `library/constructions/binary-period-realisation/` |
| A3 | ms p. 242, condition 4(b) | δ_{h+1} is referenced for every h satisfying δ_h ≤ n − p_h. It exists because such h has p_h < n, so h < s. The statement leaves this implicit. | observation; not an error |
| A4 | ms pp. 242–243, proofs of 2 ⇒ 3 and 3 ⇒ 4 | Checked step by step against Lemma 8.1.1, Lemma 8.1.3, Theorem 8.1.4 and Problem 8.1.1. No gap found. | observation |
| A5 | ms p. 244, Case 2 | Checked. Fine–Wilf applies because δ_{h+1} + t ≤ δ_h ≤ \|w_h\|. No gap found. | observation |

Nothing here asserts an error in the printed edition.
