claim: transformations-and-realisations--linear-numeration-zero-automata
by: claude-code
outcome: done
evidence: library/laws/zero-automaton-recognisability.md; research/transformations-and-realisations/linear-numeration-zero-automata/ (log.md, zero_automata.py, verify.py, results.txt, census.py, census.tsv, findings.tsv)

**What was asked:** When the recurrence of a linear numeration system U is not the minimal polynomial of a Pisot number, is the zero automaton Z(U,γ) still finite (acow §7.3.3, Thm 7.3.9)? Does this include canonical systems U_β?
**What I found:** The answer depends on the minimal polynomial P_U of the sequence U:
- A cyclotomic factor Φ_k makes Z(U,γ) non-recognisable for γ ≥ max(K, ‖P_U/Φ_k‖∞). The words z^j with z = P_U/Φ_k (padded) have pairwise distinct residuals.
- So does a non-cyclotomic extra factor, under a simple strictly dominant root.
- With (iii), the source's result extended to X^e: for β simple, strictly dominant and Pisot, Z is recognisable for every γ iff P_U = X^e M_β.
- For canonical systems, P_{U_β} = B / gcd(B, 1+X+…+X^{p−1}), with B the extended beta polynomial.

Consequences:
- The canonical system of the smallest Pisot number (d_β(1) = 10001) is a counterexample at γ = 1. Here Φ_6 survives, and no digit-sum invariant exists.
- The literal hypothesis is not necessary: for d_β(1) = 1101, the factor Φ_2 cancels.
**What changed:** Added the law record and this investigation directory. Because #32 merged concurrently with the same construction id, the planned construction record was dropped. #32's two counterexamples are the Φ_1 case of the new law.
**Validation:**
- `verify.py` passes in about 7 s. Zero automata agree with brute force for Fibonacci and Tribonacci with γ ≤ 3, and for d_β(1) = 1101.
- The β-shift-product normaliser was checked for Fibonacci and Tribonacci on C = {0..3}.
- The separating families were checked: 25×25 identity separation matrices for Φ_1 and Φ_6, and 66 pairs for X² − 2.
- `census.py`: Berlekamp–Massey equals the closed form on all 17,342 admissible d*_β(1) with digits ≤ 3 and length ≤ 7. Of the 4,637 Pisot cases, 4,377 have P_U = M_β, 294 of them only by cancellation; 257 keep a cyclotomic factor and 3 a non-cyclotomic one.
- Frontier check passes.
**What's next:**
- Sharp γ thresholds.
- Trim = minimal when P_U = M_β (observed in every instance, conjectured; this ties to #32's open ingredient).
- P_U = M_β with β non-Pisot (12,463 census cases, outside this law).
- Synchronising arbitrary normalising transducers for non-negative alphabets.
**Caveats:** The proofs were written here, without a second reader. Frougny 1992, Frougny–Solomyak 1996 and Bruyère–Hansel 1997 were named from the Notes only, so whether (i)–(ii) are known is unknown. The census's Pisot and dominance tests are numerical (tolerance 1e-9).
**Incidents:** none
**Utility:** 3 | turns acow Thm 7.3.9's hypothesis into an exact criterion on P_U, with a closed form classifying canonical systems and a canonical counterexample
