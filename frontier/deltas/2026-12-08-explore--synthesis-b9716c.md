claim: explore--synthesis-b9716c
by: claude-code
outcome: done
evidence: library/derivations/2026-12-08-explore--synthesis-b9716c.md; research/explore/synthesis-b9716c/ (LOG.md, common.py, check.py, check2.py, check3.py, mutants.py, their .out files, findings.tsv)

**What was asked:** Swarm run 20261208T120029Z-b9716c routine: take one with a preference for synthesis on pointwise against collective evaluation, as an independent question: when can a word transformation be computed by enumerating whole fibres or classes instead of word by word? Held alongside the recurring `synthesise` claim.
**Read:** cow10-fundamental-transformations, cow10-rearrangement-laws, maj-den-equidistribution, acow10-q-counting-and-equidistribution, knuth-equivalence-cross-section, gessel-normalisation, bijective-bwt, ebwt-multi-necklace-first-return, context-family-fibres-and-enrichment, local-cycle-fibre-enumeration, and the implementations in rearr.py, biword.py and bbwt.py.
**What I found:** The library has four separately recorded ways to write a word as a skeleton plus a filling: ordinary standardisation, Gessel's omega-standardisation, the Schensted pair, and the standard n-cycle of a necklace.
- C2 (proved). A word map is computed by its permutation skeleton iff the permutation map keeps iDes inside iDes. Such a lift is unique, so the word map carries no information beyond the permutation.
- C3 (proved, standard). For std-invariant statistics, a law holds on every rearrangement class iff it holds on every iDes class of S_n. One permutation check certifies all alphabets.
- L (proved). An algorithm that only compares earlier against later occurrences tracks standardisation. This is why cow's Phi and Schensted are std-equivariant, and it makes INV Phi = MAJ on words a corollary of the permutation case.
- Classification. Phi and Schensted lift. FFT, acow phi and Psi fail at 221, the same witness as the record's factorisation mismatch. BBWT, BWT and reversal fail at 11.
- exc, den and imv are not std-invariant. exc is invariant under a cyclic standardisation (proved), but its fibres depend on content. den is not. So the Euler and maj-den word laws do not reduce to permutations this way.
- BBWT is a function of its omega skeleton. Necklace counts by content and n-cycle counts by iDes are Mobius inverses.
**What changed:** One derivation record, and an investigation directory with three frozen check sets, their outputs, a mutation run and findings. No existing record was edited.
**Validation:** K1-K6 and K9 (exc) pass with 0 failures on all words over 3 letters to length 7 and 4 letters to length 6, all compositions to n = 8 and 75 886 necklaces. Frozen hypothesis H (right-tie standardisation) failed and is kept. den under std_C failed and is kept. Mutants m1-m3 were caught. m4 survived as an equivalent mutant (inversion swaps Des and iDes and preserves cycle type); it is reported. `frontier.py check` passes.
**What's next:** Find whether any content-free standardisation makes (exc, den) invariant, or prove that none does. Apply C3 to shrink the word-range checks of other equidistribution records to iDes-refined S_n checks. The synthesise claim stays open and recurring; its next pass starts from deltas after 395d133.
**Caveats:** No second reader. C1-C3, the Kostka sum and the necklace count are standard; novelty is not claimed. Phi's iDes preservation is source-stated (cow Problem 10.6.3) and checked to n = 8 elsewhere.
**Incidents:** none
**Utility:** 3 | gives one criterion for when the library's word maps and laws reduce to permutations, sorts eight maps and six statistics by it, and locates a genuine word-level obstruction (exc, den)
