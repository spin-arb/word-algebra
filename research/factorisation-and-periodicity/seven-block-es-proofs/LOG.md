# Investigation log: τ and π of the seven-block Ehrenfeucht-Silberger words

Investigation `factorisation-and-periodicity--seven-block-es-proofs` (mechanism `es-seven-block-tau-pi`). Append-only. Opened 2026-12-08 by a scheduled take-one preferring factorisation and periodicity (run 20261208T105833Z-4d8db8). Draws on research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal at 3df2f1bf (provenance only), whose delta named "prove the τ and π formulas of the seven-block families" as the next step.

## Question (frozen at claim time)

For which (x, y, z) does W(x,y,z) = a^x b a^y b a^x b a^z b a^x b a^y b a^x satisfy τ < π, and what are τ and π in closed form? Prove the three subfamily formulas, and hence E_2(τ) ≥ (7τ − 12)/3, (7τ − 16)/3, (7τ − 17)/3 for every τ in the respective residue class, with exhaustive confirmation over a finite box.

Definitions are those frozen in the draws-on LOG: τ(w) the length of a longest unbordered factor, π(w) the least period, E_2(τ) the maximum length of a binary w with τ(w) = τ < π(w). No Lothaire page and no new external source is read; nothing here is source-stated.

## Order of work (honest provenance)

1. box.py was written and run on the box 0 ≤ x, y, z ≤ 14 (box14.out, 3 375 words) **before** any formula was written down. The formulas below were read off that output; that run is exploratory and carries no verdict.
2. The formulas were then proved by hand (below).
3. Confirmation, rule frozen after step 1 and before step 3's run: on the box 0 ≤ x, y, z ≤ 20 (box20.out, 9 261 words), check.py must report zero failures of (a) π = 2x + y + z + 4 whenever x ≠ y and y ≠ z, (b) τ = x + y + z + 3 and π = 2x + y + z + 4 whenever x < y < z, (c) τ < π exactly when x < y < z, and (d) for each τ in 6..25 the longest seven-block word with τ < π is unique and is the predicted family member. Any failure refutes the proof and stops reporting. Budget: 10 CPU minutes.

## Proof

Write W = W(x,y,z), |W| = 4x + 2y + z + 6, with b's b_1, …, b_6 from left to right. The a-run after b_k has length R_k: (R_1, …, R_6) = (y, x, z, x, y, x); the run before b_1 has length x. The distance from b_k to b_{k+1} is g_k = R_k + 1. W is a palindrome.

**Lemma P (period).** If x ≠ y and y ≠ z, the longest proper border of W has length 2x + y + 2, so π(W) = 2x + y + z + 4.

A proper border β contains some number m of b's, 0 ≤ m ≤ 5 (with all six b's, the suffix would start inside the leading run a^x and, to match the prefix a^x b, would be all of W).
- m ≤ 1: |β| ≤ 2x + 1 (a suffix with at most one b lies inside b_6 a^x preceded by part of the a^y run, and must agree with the prefix a^x b a^y…, which forces its leading run to be at most x).
- m = 2: as a suffix, β = a^k b a^y b a^x with k ≤ x (it starts inside the run of length x before b_5). As a prefix it begins a^x b, so k = x, and the prefix a^x b a^y b a^x of W (R_2 = x) matches. |β| = 2x + y + 2.
- m ≥ 3: the gaps between the b's of β are g_{7−m}, …, g_5 as a suffix and g_1, …, g_{m−1} as a prefix. m = 3 needs (x+1, y+1) = (y+1, x+1); m = 4 needs (z+1, x+1, y+1) = (y+1, x+1, z+1); m = 5 needs (x+1, z+1, x+1, y+1) = (y+1, x+1, z+1, x+1). Each forces x = y or y = z.
So the longest border is 2x + y + 2 and π = |W| − (2x + y + 2). ∎

**Lemma T (unbordered factors).** If x < y < z, then τ(W) = x + y + z + 3.

Witness: f* = b a^y b a^x b a^z (from b_1 to the end of the run after b_3), length x + y + z + 3. Its only nonempty borders would start with b and end with a; the suffixes starting with b are b a^z and b a^x b a^z, and the prefixes of the same lengths are b a^y b… (contains a second b, since z > y) and b a^y b a^{…} (needs x = y). So f* is unbordered.

Upper bound. Let f be an unbordered factor of length at least 2. If f starts and ends with a, "a" is a border; if it starts and ends with b, "b" is a border. Reversal maps factors of the palindrome W to factors of W and preserves borderedness, so it suffices to bound unbordered factors f = b_i … b_j a^s that start with b and end with a, where 1 ≤ s ≤ R_j.
- j = i: f = b a^s, |f| ≤ z + 1.
- j > i: the suffix b a^s is a border unless the prefix b a^{min(s,R_i)} … differs, i.e. unless s > R_i. So R_i < s ≤ R_j, and with x < y < z the only pairs i < j with R_i < R_j are (1,3), (2,3), (2,5), (4,5).
  - (2,3): |f| ≤ g_2 + 1 + z = x + z + 2.
  - (4,5): |f| ≤ g_4 + 1 + y = x + y + 2.
  - (1,3): |f| ≤ g_1 + g_2 + 1 + z = x + y + z + 3.
  - (2,5): f = b a^x b a^z b a^x b a^s with x < s ≤ y. Its suffix b a^x b a^s equals its prefix b a^x b a^s because s ≤ y < z. Bordered.
Every bound is at most x + y + z + 3. ∎

**Theorem.** If x < y < z then |W| = 4x + 2y + z + 6, τ(W) = x + y + z + 3 and π(W) = 2x + y + z + 4, so τ < π (indeed π − τ = x + 1). In particular, for every n ≥ 0,
- W(n, n+1, n+2): |W| = 7n + 10, τ = 3n + 6, π = 4n + 7 (the Assous-Pouzet words);
- W(n, n+1, n+3): 7n + 11, 3n + 7, 4n + 8;
- W(n, n+2, n+3): 7n + 13, 3n + 8, 4n + 9.

**Corollary (best seven-block word).** Among seven-block words with x < y < z and τ = t, |W| = t + 3 + (3x + y). Put y = x + 1 + d, z = y + 1 + e with d, e ≥ 0; then 3x = t − 6 − 2d − e and 3x + y = (4/3)(t − 6) + 1 − (5d + 4e)/3. Maximising means minimising 5d + 4e subject to 2d + e ≡ t − 6 (mod 3): the unique minimiser is (d, e) = (0, 0), (0, 1), (1, 0) for t − 6 ≡ 0, 1, 2. So the three families are exactly the unique longest seven-block words with x < y < z, and E_2(τ) ≥ (7τ − 12)/3, (7τ − 16)/3, (7τ − 17)/3 for τ ≡ 0, 1, 2 (mod 3), τ ≥ 6, 7, 8 respectively. This is now proved for all τ; that E_2 equals these values for τ ≥ 12 remains computational evidence through τ = 25 and conjecture beyond.

Not proved: that τ < π fails whenever x < y < z fails (the converse of the theorem's first clause). It is computational evidence on the box only, so the corollary's restriction "with x < y < z" is necessary as written; the box check (d) covers all seven-block words with τ ≤ 23 (every (x,y,z) with x + y + z ≤ 20 lies in the box).

## Results (appended after the confirmation run; the rule above is unchanged)

- check.py on box20.out: 9 261 words; τ < π for exactly the 1 330 triples with x < y < z and for no other; 0 failures of (a), (b) or (c); (d) holds for every τ = 6..25 (unique optimum, the predicted triple). box20 ran in 1.7 s. PASS.
- Agreement with the draws-on families.out (n = 0..40) is consistent; no number there is changed.
