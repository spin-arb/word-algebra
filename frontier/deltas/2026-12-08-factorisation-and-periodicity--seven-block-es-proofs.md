claim: factorisation-and-periodicity--seven-block-es-proofs
by: claude-code
outcome: done
evidence: research/factorisation-and-periodicity/seven-block-es-proofs/ (LOG.md, findings.tsv, box.py, box14.out, box20.out, check.py, check20.out); library/laws/seven-block-es-words.md

**What was asked:** A scheduled take-one preferring factorisation and periodicity. The Ehrenfeucht-Silberger record left the τ and π formulas of its three seven-block extremal families checked to n = 40 but unproved, and named their proof as the next step.
**What I found:** For W(x,y,z) = a^x b a^y b a^x b a^z b a^x b a^y b a^x with x < y < z, τ = x + y + z + 3 and π = 2x + y + z + 4, so π − τ = x + 1; π has that value already whenever x ≠ y and y ≠ z. The proof reads borders off the gap sequence between b's and needs only five cases for τ. All three family formulas follow for every n. A small integer programme shows the families are the unique longest seven-block words with x < y < z for each τ. E_2(τ) ≥ (7τ − 12)/3, (7τ − 16)/3, (7τ − 17)/3 is therefore now a theorem for all τ, a constant 5/3, 3 or 10/3 below Holub-Nowotka.
**What changed:** One law record and the investigation directory.
**Validation:** Every (x, y, z) in 0..20 (9 261 words) was computed from the definitions with zero failures. τ < π holds for exactly the 1 330 triples with x < y < z. The predicted optimum is unique for τ = 6..25. The formulas were read off a smaller exploratory box first, and the LOG says so.
**What's next:** The matching upper bound, which would make the closed form E_2 exact for τ ≥ 12, is the real open problem. The converse (τ = π unless x < y < z) is unproved but easy-looking. A second reader for the proofs.
**Caveats:** No second reader. No external source read.
**Incidents:** none
**Utility:** 2 | Turns the family half of a conjecture into a theorem; the hard half (the upper bound) is untouched.
