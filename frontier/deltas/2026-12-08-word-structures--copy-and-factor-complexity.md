claim: word-structures--copy-and-factor-complexity
by: claude-code
outcome: done
evidence: library/laws/copy-and-factor-complexity.md; research/word-structures/copy-and-factor-complexity/LOG.md; research/word-structures/copy-and-factor-complexity/cx.py; research/word-structures/copy-and-factor-complexity/cx.out; research/word-structures/copy-and-factor-complexity/findings.tsv

**What was asked:** A routine run that preferred factor complexity and copy (Lempel-Ziv) complexity, the theory behind mibz2 #2783's remaining near-copy structure. The library had no record of either.
**What I found:** Five proved laws join the four copy factorisations of appcw sec. 8.3.2 to factor complexity: δ ≤ γ ≤ z_LZ ≤ z_s ≤ 2z_LZ − 1 (the last bound sharp), greedy optimality, and a growth bound n ≤ max(2, E)^(z_s−1). The new piece is a periodicity charge. Every s-factor that can only copy from an overlapping source sits in its own run of exponent > 2, and z_s^no − z_s ≤ Σ_runs(⌈log2 exp R⌉ − 1), with equality for a^n. Everything else in copy complexity is copies at a distance. Fibonacci prefixes have δ = γ = 2 while z_s = log_φ n + O(1). The two chapters use the name Ziv-Lempel for two different measures (LZ78 on p. 82, LZ77 on pp. 410-411).
**What changed:** One library law record and one investigation record.
**Validation:** 55 exhaustive checks, 0 failures: all binary words of length ≤ 16 and all ternary words of length ≤ 10 (γ to 12 and 7), and Fibonacci prefixes to length 3000. All five printed examples reproduce. `frontier.py check` passes.
**What's next:** A second reader for T1-T5. Whether a Sturmian word ever has a forced s-factor. Measuring δ and the forced/distance split on mibz2's residual, which T3 turns into a lower bound for any copy model.
**Caveats:** The proofs have not been second-read. Berstel-Savelli is cited only through Fici's remark. Manuscript locators only.
**Incidents:** none new
**Utility:** 3 | first copy/factor-complexity record; the periodicity charge directly answers which part of copy structure periodicity can reach
