```toml
id = "seven-block-es-words"
kind = "law"
notation = "W(x,y,z) = a^x b a^y b a^x b a^z b a^x b a^y b a^x (x, y, z ≥ 0); τ(w) the length of a longest unbordered factor; π(w) the least period; E_2(τ) = max{|w| : w binary, τ(w) = τ < π(w)}"
standing = "independently-proved here (Lemma P, Lemma T, the Theorem and the Corollary; written proofs, no second reader); computational-evidence (the converse 'τ < π only if x < y < z' on the box 0 ≤ x, y, z ≤ 20)"
statement = "(1) If x ≠ y and y ≠ z then π(W) = 2x + y + z + 4. (2) If x < y < z then τ(W) = x + y + z + 3, witnessed by b a^y b a^x b a^z, so π(W) − τ(W) = x + 1 > 0. (3) For every n ≥ 0, W(n,n+1,n+2), W(n,n+1,n+3), W(n,n+2,n+3) have (|W|, τ, π) = (7n+10, 3n+6, 4n+7), (7n+11, 3n+7, 4n+8), (7n+13, 3n+8, 4n+9). (4) These are the unique longest W(x,y,z) with x < y < z for their τ, so E_2(τ) ≥ (7τ − 12)/3, (7τ − 16)/3, (7τ − 17)/3 for τ ≡ 0, 1, 2 (mod 3), τ ≥ 6, 7, 8."
hypotheses = ["binary words; a single letter is unbordered", "clause (4)'s uniqueness ranges over seven-block words with x < y < z only; that no other seven-block word has τ < π is checked on a finite box, not proved"]
sources = ["no external source is read by this record; the Assous-Pouzet family and the Holub-Nowotka bound are as located in library/laws/ehrenfeucht-silberger-extremal-lengths.md (hn-es-2009 pp. 1-2)"]
dependencies = ["library/laws/ehrenfeucht-silberger-extremal-lengths.md", "research/factorisation-and-periodicity/seven-block-es-proofs/LOG.md", "research/factorisation-and-periodicity/seven-block-es-proofs/box.py", "research/factorisation-and-periodicity/seven-block-es-proofs/check.py"]
```

# The seven-block Ehrenfeucht-Silberger words, proved

[ehrenfeucht-silberger-extremal-lengths.md](ehrenfeucht-silberger-extremal-lengths.md) found that, from τ = 12 through the exhaustively computed range τ ≤ 25, the longest binary words whose period exceeds their longest unbordered factor are the palindromes W(x,y,z) in three arithmetic families, and checked the families' τ and π for n ≤ 40. This record proves those values for every n and identifies the whole region of seven-block words that the families optimise.

## What is proved

Number the b's of W as b_1, …, b_6. The a-runs after them have lengths (y, x, z, x, y, x), and the run before b_1 has length x.

**Period.** A proper border of W that contains three or more b's would force the gaps between consecutive b's read from the start, (y+1, x+1, z+1, …), to agree with those read towards the end, (…, z+1, x+1, y+1). That happens only if x = y or y = z. With two b's the border is a^x b a^y b a^x, of length 2x + y + 2. So π(W) = |W| − (2x + y + 2) = 2x + y + z + 4 whenever x ≠ y and y ≠ z.

**Longest unbordered factor.** An unbordered factor of length at least 2 starts with one letter and ends with the other. Since W is a palindrome, it suffices to look at factors b_i … b_j a^s. If j > i, the suffix b a^s is a border unless s exceeds the run R_i after b_i. So such a factor needs R_i < s ≤ R_j. When x < y < z, that leaves four pairs (i, j). Three of them give lengths x + z + 2, x + y + 2 and x + y + z + 3. The fourth, b a^x b a^z b a^x b a^s, has the border b a^x b a^s. So τ(W) = x + y + z + 3, and b a^y b a^x b a^z attains it.

**Consequences.** τ < π with a margin of exactly x + 1. Substituting the three triples gives the family formulas for every n ≥ 0. Among seven-block words with x < y < z and fixed τ, the length is τ + 3 + 3x + y. Maximising that is a small integer programme, minimising 5d + 4e under a congruence, where y = x + 1 + d and z = y + 1 + e. Its unique solution, by τ mod 3, is the corresponding family.

Full proofs, with every case, are in the [LOG](../../research/factorisation-and-periodicity/seven-block-es-proofs/LOG.md).

## Standing of the Ehrenfeucht-Silberger closed form after this record

- **Proved for all τ:** the lower bound E_2(τ) ≥ (7τ − 12)/3, (7τ − 16)/3, (7τ − 17)/3, which is a constant 5/3, 3 or 10/3 below the Holub-Nowotka bound 7(τ − 1)/3.
- **Computational evidence, τ ≤ 25:** equality, from the earlier exhaustive search.
- **Conjecture, τ > 25:** equality. Proving it would need the matching upper bound, which this record does not touch.

## Confirmation

On every (x, y, z) in 0..20 (9 261 words), τ and π were computed from the definitions. Clauses (1) to (3) have no failures. τ < π holds for exactly the 1 330 triples with x < y < z. Clause (4)'s optimum is unique and as predicted for every τ = 6..25 ([check20.out](../../research/factorisation-and-periodicity/seven-block-es-proofs/check20.out)). The formulas were read off a smaller exploratory box before being proved, and the LOG records that order.

## What is not shown

- The converse of (2): that τ(W) = π(W) whenever x < y < z fails. It is checked on the box only.
- Any upper bound on E_2 beyond the source-stated 7(τ − 1)/3.
- No second reader.
