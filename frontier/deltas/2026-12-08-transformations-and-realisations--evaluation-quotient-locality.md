claim: transformations-and-realisations--evaluation-quotient-locality
by: claude-code
outcome: done
evidence: library/derivations/2026-12-08-transformations-and-realisations--evaluation-quotient-locality.md; research/transformations-and-realisations/evaluation-quotient-locality/ (LOG.md, check.py, check.out, check_growth.py, check_growth.out)

**What was asked:** Swarm run 20261208T133013Z-98ca0d routine: take one with preference for the locality conjecture for evaluation quotients offered to word-algebra in lmmx/mibz2 docs/journal/2026-12-08-routing-and-spelling §13:19Z (mibz2 #2886): do the classes of a monoid evaluation on a BWT floor stay unions of adjacent equal-past intervals when the finite part depends on a bounded text-forward prefix?
**Read:** the mibz2 journal section and the cut-cocycle README (RLE1 normal form, #2774); the synthesis record 51c970 (Thm 4); bibliographic and secondary records for regular-language densities and slender languages.
**What I found:** Locality is governed by one regular language, and the conjecture holds only in corrected form.
- Lemma 1 (proved). A floor is its realised pasts in lex order, each an interval; a separator construction realises every past set. So worst-case floor fragmentation is exactly R_phi(k), the runs of phi along A^k in lex order, = 1 + the density of the change language Delta_phi.
- Thm 3 (proved, with cited dichotomy). Delta_phi is regular, so R_phi is bounded, polynomial or exponential; bounded iff Delta_phi is slender (finite union of x y* z). Bounded m-prefix gives R <= |A|^m (attained), not contiguity (witness #a#b#c with f(a)=f(c)); bounded prefix is not necessary (a* has R = 2).
- RLE1 (proved). The head tag (b, m mod 5) is not bounded-prefix: R = 2k + (q-2)(2k-1), linear in depth. The full tag's exit states depend on the oldest letters: R >= 2^(k-2). The conjecture's prediction that RLE1 tag classes are contiguous fails.
**What changed:** One derivation record, one investigation directory. No existing record was edited.
**Validation:** check.py 176,398 cases, 714,483 floors: 0 failures on Lemma 1, realisability (784 sets) and the prefix bound; every predicted non-contiguity witnessed. check_growth.py: R_phi(k) for eight evaluations to k = 16 (binary) and 9 (ternary), 0 recount disagreements, all values match the propositions.
**What's next:** mibz2 can measure realised floor fragmentation of the RLE1 tag on real blocks, which decides whether merging payloads by tag is worth its grouping cost. Open here: an algebraic description of the finite monoids with slender change language.
**Caveats:** No second reader. Literature (Szilard-Yu-Zhang-Shallit 1992; slender = union of single loops) from bibliographic and secondary sources only. The RLE1 tag is transcribed from the mibz2 README, not its code. Adjacency is within the floor; floors are not intervals of all rows.
**Incidents:** none
**Utility:** 3 | settles the offered conjecture with a sharp criterion and corrects its RLE1 prediction, giving mibz2 a decision rule for which evaluation quotients are free to merge
