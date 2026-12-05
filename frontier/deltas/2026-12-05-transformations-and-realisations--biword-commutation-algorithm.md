claim: transformations-and-realisations--biword-commutation-algorithm
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/biword-commutation-algorithm/ (README.md log, results.txt, results_family.txt); library/constructions/biword-commutation-algorithm.md; library/laws/maj-den-equidistribution.md; checkpoint 570b0d7

**What was asked:** Construct the biword-commutation bijections of acow ch. 10 (§§10.5–10.11), φ and Ψ, with inverses, statistic transport, boundary cases and exhaustive checks.
**What I found:** Every claim checked holds on all 51,737 words over ≤5 letters within the frozen bounds and on all permutations of length ≤ 7. Proofs written here (the source omits several):
- (a) Com_Q is involutive iff Q is bi-symmetric off z = t, so the source's sufficient condition is also necessary.
- (b) T is a bijection, with inverse T⁻¹, for every such Q. The proof is a trace-reversal lemma: SORTB undoes T's commutations exactly, in reverse order.
- (c) T depends only on Q where x ≠ y and z ≠ t, so φ = T(·, swap-whole-biletters) and T(·, true) = id.
- (d) A short proof, via the identity [a∈]u,v]] = [a≤v] − [a≤u] + [u>v], that (exc, den) is invariant under Com_H. This is the proof the source omits as "lengthy".
- (e) A direct telescoping proof of Thm 10.11.1.
- (f) New: exc is Com_Q-invariant iff Q ⇒ Q_H, and den is invariant iff Q = Q_H. So every rule below Q_H gives an exc→des bijection (4096 rules for r = 3), and Q_H is the only rule that carries den.
**What changed:** One investigation record plus two library records (a construction and a law); no surface rows or claims beyond this investigation's own.
**What's next:** Open questions:
- An independent proof of Thm 10.11.2, the closed form of den. A partial reduction is in the log.
- Do the 4096 rules give pairwise distinct maps?
- Does any rule other than Q_H (off the diagonal) still transport den to maj? All 12 single flips fail.
**Caveats:**
- Manuscript locators only; printed 2002 correspondence is unknown.
- Example 10.10.2 in the manuscript states exc α = 4, but its own listed excedances (2, 5, 8) give 3. It is not in the errata, and the printed text is unknown.
- Thm 10.11.2 stands on finite evidence only.
- My first guess at the involutivity criterion was wrong. The log records it and how it was corrected.
**Incidents:** none
**Utility:** 2 | Gives explicit bijections with proofs, plus the exact involutivity criterion and an exact characterisation of which commutation rules carry exc and den.
