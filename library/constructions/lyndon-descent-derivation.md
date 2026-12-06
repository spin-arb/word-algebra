+++
id = "construction.lyndon-descent-derivation"
kind = "construction"
notation = "x_i: level-i word over the totally ordered alphabet Sigma_i; b_i = min Sigma_i; X_i = b_i^+ (Sigma_i - b_i)^+; delta_{i+1}: Sigma_{i+1} -> Sigma_i^+ the block morphism; w_0, w_1, ..., w_n: output words over Sigma_1; s_n = w_1 ... w_n"
standing = "source-stated (the construction and its properties, proof of Theorem 4.4.4 with Lemmas 4.4.2, 4.4.3); computational-evidence (the construction implemented and its output re-checked on prefixes of length 2 000 000 of three words; the observed directive sequences); conjecture (Sturmian levels)"
statement = "Starting from a uniformly recurrent omega-power-free word x over a totally ordered finite alphabet, repeatedly cut the current level word before each occurrence of its least letter that follows a different letter. The distinct blocks are the letters of the next level, ordered lexicographically by their spelling. Expanding the least letter of each level back down to the first alphabet gives Lyndon words w_n = b_1, w_{n-1}, ..., w_1, each a proper prefix of the next. (w_1, ..., w_n) is an n-sequence and an n-division with w_1 > ... > w_n, and s_n = w_1...w_n is a factor of x. On the Fibonacci, Thue-Morse and slope sqrt(2)-1 Sturmian words the block morphisms settle into constant or period-2 directive sequences, which fix the block lengths in closed form."
hypotheses = ["source: x is a uniformly recurrent, omega-power-free (one- or two-sided) infinite word over a finite totally ordered alphabet; the proof passes to a two-sided word with the same or fewer factors (Proposition 1.5.12)", "computations: finite prefixes, boundary blocks discarded at every level; every reported property is checked on the finite data itself"]
sources = [
  "acow; acow-ms; manuscript p. 127; ch. 4, sec. 4.4; Proposition 4.4.1 (Lyndon words as words smaller than all their proper suffixes), the code Y = a^+(A - a)^+, the induced order (4.4.1), Lemma 4.4.2 (the extended morphism preserves strict lexicographic order)",
  "acow; acow-ms; manuscript p. 128; ch. 4, sec. 4.4; Lemma 4.4.3 (it preserves Lyndon words), Theorem 4.4.4 statement and start of proof",
  "acow; acow-ms; manuscript pp. 129-130; ch. 4, sec. 4.4; the level construction, synchronisation delay 1, recurrence bound r_{x_{i+1}}(n) <= r_{x_i}((n+2) l_M), Eq. (4.4.3), and the conclusion via Problem 4.4.1",
]
dependencies = ["library/constructions/bi-ideal-sequences.md", "library/laws/sesquipower-unavoidability.md"]
evidence = ["research/factorisation-and-periodicity/bi-ideal-sesquipowers/descent.py", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/descent.out", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/LOG.md"]
+++

# The Lyndon descent derivation (proof of acow Theorem 4.4.4)

Printed-edition locators are unknown; manuscript pages are `acow-ms` running heads. This is the engine behind the strengthened Shirshov theorem (Theorem 4.4.5, library/laws/sesquipower-unavoidability.md). It is a derivation of the kind used for return words, cutting at the least letter, and it outputs a bi-ideal sequence whose canonical factorisation is a decreasing chain of Lyndon words.

## The construction (source-stated, pp. 127-130)

Level 1: x_1 = x over Σ_1 = alph(x), with the given order. Given x_i over a totally ordered Σ_i:

1. b_i := min Σ_i and X_i := b_i⁺ (Σ_i ∖ b_i)⁺. Every element of X_i is a run of b_i followed by a run of other letters.
2. Δ_{i+1} := F(x_i) ∩ X_i. Because x_i is uniformly recurrent and ω-power-free, long runs of b_i and long b_i-free factors do not occur, so Δ_{i+1} is finite. It is a code with synchronisation delay 1, so x_i factorises uniquely over it: cut before every b_i that follows a non-b_i letter.
3. Σ_{i+1} is a copy of Δ_{i+1}, δ_{i+1}: Σ_{i+1}* → Σ_i* the injective morphism spelling each letter out, and x_{i+1} is the word with δ_{i+1}(x_{i+1}) = x_i. The source shows x_{i+1} is again uniformly recurrent and ω-power-free.
4. Order Σ_{i+1} by y <_{i+1} y' ⇔ δ_{i+1}(y) <_i δ_{i+1}(y'). Lemma 4.4.2: the extension of δ to words preserves strict lexicographic order. The argument uses that the images lie in X_i, so a proper prefix relation between two images is followed by a letter larger than b_i. Lemma 4.4.3: δ maps Lyndon words to Lyndon words.

Output: w_n := b_1 and w_{n−i+1} := δ_2 ∘ ⋯ ∘ δ_i(b_i) for i = 2, …, n + 1. Each b_i is a one-letter Lyndon word, so every w_j is Lyndon over Σ_1. Eq. (4.4.3), w_{n−i+1} = w_{n−i+2} ⋯ w_n u_{i−1} with u_{i−1} nonempty, says (w_1..w_n) is an n-sequence with each w_{j+1} a proper prefix of w_j. So w_1 > ⋯ > w_n, and by Problem 4.4.1 (or the general criterion in library/constructions/bi-ideal-sequences.md) it is an n-division. w_0 is a factor of x and begins with s_n = w_1 ⋯ w_n, so s_n is a factor of x and is the n-th term of the bi-ideal sequence f_i = w_{n−i+1} ⋯ w_n.

Reading notes on the manuscript (not errata claims): in the proof of Lemma 4.4.3 the line announcing what is to be shown writes the Lyndon set of B where the statement has that of A, and in the proof of Theorem 4.4.4 (p. 129) the sentence on x_{i+1} says "not ω-power-free" where the argument establishes that it *is* ω-power-free. The errata file refers to the printed edition and was not compared.

## Implementation on finite prefixes

`descent.py` runs the construction on a prefix of length N = 2·10⁶. Blocks touching either end of the prefix are discarded at each level, since they may be incomplete. Letters are re-ranked so that the order is the integer order. For each n it checks n-sequence, Lyndon, strict decrease, adjacent criterion and brute-force n-division (n ≤ 7), and that s_n and w_0 occur in the prefix and s_n is a prefix of w_0. Every check passes for n = 2..9 on all three words, so each reported s_n is an exact, located witness for Theorem 4.4.4 on that word.

| word (level-1 order a < b) | levels obtained | directive sequence δ_2, δ_3, … (rank words) | block lengths \|w_{n−j}\|, j = 0, 1, … | \|s_n\| |
|---|---|---|---|---|
| Fibonacci, fixed point of a↦ab, b↦a | 14 | constant τ = (0↦001, 1↦01) for δ_2..δ_11 | 1, 3, 8, 21, 55, 144, 377, 987, 2584 = F_{2j+2} | 4, 12, 33, 88, 232, 609, 1596, 4180 = F_{2n+1} − 1 |
| Thue–Morse | 10 | δ_2 = (0↦001, 1↦0011, 2↦01, 3↦011), then constant (0↦0312, 1↦03121, 2↦032, 3↦0321) for δ_3..δ_8 | 1, then 3·4^{j−1} | 4^{n−1} (65 536 at n = 9) |
| characteristic Sturmian word of slope √2 − 1 | 15 | alternating τ, σ with σ = (0↦01, 1↦011), δ_2 = τ, period 2 through δ_12 | 1, 3, 5, 17, 29, 99, 169, 577, 985 | 4, 9, 26, 55, 154, 323, 900, 1885 |

(F_1 = F_2 = 1.) The Fibonacci and Thue–Morse level words from level 2 on have the same factors of length ≤ 12 at consecutive levels after renaming by rank, and the Fibonacci level-2 word has exactly the factors of the Fibonacci word up to length 20. The √2 − 1 word does not repeat at consecutive levels, which is consistent with its period-2 directive sequence. All of this is finite evidence. The closed forms are read off the table for the n computed and are not proved here, except that a constant directive sequence τ forces |w_{n−j}| = |τ^j(0)|, which satisfies the recurrence of the matrix [[2,1],[1,1]] whose powers produce F_{2j+2}.

For Fibonacci the output is explicit: w_{n−j} = τ^j(a) with τ: a ↦ aab, b ↦ ab, giving s_3 = aabaabab·aab·a, s_4 = aabaababaabaababaabab·aabaabab·aab·a.

## Open question (conjecture)

For a Sturmian word over a < b, level 2 is cut from blocks a^{k+1}b, a^k b or a b^k, a b^{k+1}, depending on which letter is isolated, so δ_2 ∈ {(0↦0^{k+1}1, 1↦0^k1), (0↦01^k, 1↦01^{k+1})}. *Conjecture:* every level of a Sturmian word is again Sturmian over two letters, so every δ_i lies in these two families, with the directive sequence determined by the continued-fraction expansion of the slope. Evidence: the two Sturmian words in the table (k = 1 throughout). Not tested further.

## Boundaries and what the construction forgets

- A periodic or eventually periodic word is excluded: it is not ω-power-free, and Δ_{i+1} can be infinite or the derivation can stall at one letter.
- On a finite prefix the depth is bounded by about log(N)/log(expansion). Fibonacci gives 14 levels at N = 2·10⁶, Thue–Morse 10.
- The derivation keeps the order structure; the order of each level comes from the previous one. It forgets the positions of the discarded boundary blocks.
- Only the least letter of each level is used in the output; the other letters carry the recurrence.
