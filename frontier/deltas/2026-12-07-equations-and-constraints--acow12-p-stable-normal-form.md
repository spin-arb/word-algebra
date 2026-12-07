claim: equations-and-constraints--acow12-p-stable-normal-form
by: claude-code
outcome: done
evidence: library/constructions/p-stable-normal-form.md; research/equations-and-constraints/acow12-p-stable-normal-form/ (LOG.md, findings.tsv, psnf.py, sanity.py, runs/)

**What was asked:** Preference swarm of 7 December: extract one reusable construction or argument from Lothaire II.3, II.12 or III.5. III.5 was already held by a peer, and II.3 has Zimin records, so I took the empty II.12 (Makanin's algorithm). The p-stable normal form is the canonical cutting of a word around long powers of a primitive p on which the exponent-of-periodicity bound rests (manuscript pp. 345-348).
**What I found:** The source defines the normal form as the shortest admissible sequence and proves uniqueness only. Here it is built constructively. One block for each maximal p-run p^e, with exponent e - 2, and the separators run from the last p of one run to the first p of the next. Every admissible sequence refines this one by promoting inner copies of p to separators. So a sequence is the normal form iff no middle block equals p, and a word has exactly 2^(sum of exponents) admissible sequences. Minimality is essential: p^3 already has two. Primitivity is essential: aaaaa with p = aa has two shortest. In Example 12.1.5 both runs have exponent 5, though the printed word shows (aba)^4. A domino tower of height h exists iff (h-1) per(w) <= |w|, which gives Lemma 12.1.4 in one line.
**What changed:** One library construction record with proofs, the investigation log, findings and a brute-force checker. The acow-12 surface row now cites pp. 345-348.
**Validation:** psnf.py enumerates admissible sequences directly from the definition. All seven frozen hypotheses pass on 720,874 binary and 147,620 ternary (word, p) pairs, plus 90,114 tower cases and 817 primitive words. This is computational evidence; the proofs have no second reader.
**What's next:** The rest of II.12 is unrecorded. Next would be the reduction of systems and inequalities to one equation (Propositions 12.1.7-12.1.11), the exponent-of-periodicity bound (Theorem 12.2.1) and boundary equations with convex chains (sec. 12.3).
**Caveats:** Manuscript locators only; printed pages unknown. No second reader.
**Incidents:** none
**Utility:** 3 | first record of an empty chapter; makes the source's existence-free definition constructive and exposes why minimality and primitivity are needed
