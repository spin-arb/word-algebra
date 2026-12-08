# The recurrence function of the Fibonacci word: R(n) = n + G_{i+2} − 1

```toml
id = "law:fibonacci-recurrence-function"
kind = "law"
notation = "φ: a ↦ ab, b ↦ a; f = φ^ω(a) = abaababaabaab… (acow writes 0, 1 for a, b); f_k = φ^k(a), f_{-1} = b, so f_{k+1} = f_k f_{k-1}; G_k = |f_k| (G_0 = 1, G_1 = 2, G_{k+1} = G_k + G_{k-1}); p_ℓ the prefix of f of length ℓ; R(n) the least m such that every factor of f of length m contains every factor of length n (acow ms p. 272); λ_k the last letter of f_k"
standing = "independently-proved here (no second reader), using source-stated facts on Sturmian words (acow ch. 2) as dependencies; every lemma of the proof checked by computation on a 400 000-letter prefix (D_k for k <= 26, S_k for k <= 22, Ret(ℓ) for ℓ <= 46 366, W_k and f_k f_k for k <= 20, A(n) and R(n) for n <= 200, window-scan R and occurrence transfer for small n), zero failures. The closed form agrees with the earlier independent computation in research/factorisation-and-periodicity/acow8-chapter-problems (n <= 300 and around G_i up to 988). The classical general formula for Sturmian words is attributed to Morse and Hedlund (1940); that paper was not read here (pointer only)."
statement = "For every n >= 1, with i the index such that G_i <= n < G_{i+1}: R(n) = n + G_{i+2} − 1. Equivalently, the longest return word to a factor of length n has length G_{i+2}. Consequently R(n)/n < 2 + φ_gold for every n, with R(G_i)/G_i increasing to 2 + φ_gold, so the Fibonacci word refutes acow Problem 8.3.9 as printed."
hypotheses = ["f the Fibonacci word as defined (a characteristic Sturmian word of slope 1/φ_gold²); the intermediate lemmas use only φ and the ch. 2 facts listed under dependencies", "n >= 1"]
sources = [
  "acow / acow-ms (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), ch. 8, Problem 8.3.9 with the definition of the recurrence function R(n), manuscript p. 272",
  "acow / acow-ms, ch. 2, Example 2.1.1, manuscript pp. 41-42: f = φ^ω(0) with φ: 0 ↦ 01, 1 ↦ 0 is Sturmian (exactly n + 1 factors of each length n)",
  "acow / acow-ms, ch. 2, Proposition 2.1.23 and Example 2.1.24, manuscript pp. 55-56: every prefix of f is left special, F(f) = F(0f) = F(1f), and a Sturmian word has exactly one left special factor of each length (reversal of the unique right special factor)",
  "Printed (2002) page numbers unknown"
]
dependencies = ["law.acow8-chapter-problems (library/laws/acow8-chapter-problems.md): the 8.3.9 refutation that this closed form completes", "acow Example 2.1.1, Proposition 2.1.23, Example 2.1.24 (source-stated, as located above)", "primitivity of f_k: its letter counts (G_{k-1}, G_{k-2}) are consecutive Fibonacci numbers, hence coprime"]
evidence = ["research/factorisation-and-periodicity/open-proofs-amb-and-recurrence/LOG.md", "research/factorisation-and-periodicity/open-proofs-amb-and-recurrence/fibrec.py", "research/factorisation-and-periodicity/open-proofs-amb-and-recurrence/fibrec_small.out"]
```

## Why this matters

The recurrence function measures how long a window must be before it is guaranteed to contain all factors of a given length. A small R(n) is a strong form of uniform recurrence. Problem 8.3.9 of acow asks the reader to show that R(n)/n < 2 + φ_gold (the golden ratio) for almost all n forces periodicity. The [chapter-problems record](acow8-chapter-problems.md) found that the Fibonacci word violates this. Its recurrence quotients stay strictly below 2 + φ_gold and tend to it. That conclusion rested on a closed form for R(n) that had only been computed. This record proves the closed form, so the counterexample is now a theorem.

The proof splits into two parts. The first is a general reduction: R(n) − n + 1 is the largest gap between consecutive occurrences of a length-n factor. For a characteristic Sturmian word, that gap equals the gap of the prefix ending at the factor's first occurrence. The second part is Fibonacci-specific: the occurrences of the prefixes are block boundaries of the factorisation f = φ^k(f).

## Proof (independently-proved)

Throughout, an *occurrence* of w is a position q ≥ 0 with f[q .. q+|w|−1] = w. For a factor w let gap(w) be the largest difference between consecutive occurrences of w. Let ℓ(w) be the end of the first occurrence of w, that is, the least ℓ such that w is a suffix of p_ℓ. Write Ret(ℓ) = gap(p_ℓ).

**Step 0 (the k-blocks).** φ^k(a) = f_k and φ^k(b) = φ^{k−1}(a) = f_{k−1}, and f = φ^k(f). So f is the concatenation, in the order of the letters of f, of *k-blocks*: f_k for each a and f_{k−1} for each b. Call these blocks of type a and type b. Since φ^{k+1}(f) = φ^k(φ(f)) and φ(f) = f is a product of the words φ(a) = ab and φ(b) = a, each of which starts with a, while every a of φ(f) starts such a word, the (k+1)-block starts are exactly the starts of the type-a k-blocks. In f, b is always followed by a, so a type-b block is always followed by f_k.

**Lemma D (Fibonacci near-commutation).** For k ≥ 1, f_k f_{k−1} and f_{k−1} f_k agree except in their last two letters, which are ab in one and ba in the other. *Proof.* For k = 1 the words are aba and aab. Then f_{k+1} f_k = f_k (f_{k−1} f_k) and f_k f_{k+1} = f_k (f_k f_{k−1}), and induction applies. ∎ Consequently f_{k+1} and f_{k−1} f_k share their first G_{k+1} − 2 letters and differ at position G_{k+1} − 2 (0-indexed).

**Lemma S (synchronisation).** For k ≥ 1, the occurrences of p_{G_k − 1} are exactly the starts of the k-blocks. *Proof* by induction. For k = 1, p_1 = a, and the 1-blocks ab and a start exactly at the a's. Assume S_k. Since G_{k+1} − 1 ≥ G_k − 1, every occurrence of p_{G_{k+1}−1} is an occurrence of p_{G_k−1}, hence a k-block start. A type-a k-block followed by any block begins with f_k f_{k−1} = f_{k+1} (f_k f_k does too, because f_{k−1} is a prefix of f_k), so it is an occurrence. A type-b k-block is followed by f_k, so it begins with f_{k−1} f_k. By Lemma D, this differs from f_{k+1} at position G_{k+1} − 2 < G_{k+1} − 1, so it is not an occurrence. The type-a k-block starts are the (k+1)-block starts (Step 0). ∎

**Lemma P (returns to prefixes).** For k ≥ 1 and G_k − 1 ≤ ℓ ≤ G_{k+1} − 2, the occurrences of p_ℓ are exactly the k-block starts, so Ret(ℓ) = G_k. *Proof.* By S_k, the occurrences lie among the k-block starts. Conversely, every k-block start begins with f_{k+1} or with f_{k−1} f_k, and both have p_{G_{k+1}−2} as a prefix (Lemma D). Consecutive block starts differ by G_k or G_{k−1}. The value G_k occurs, because type-a blocks occur. ∎ The intervals [G_k − 1, G_{k+1} − 2] for k ≥ 1 cover all ℓ ≥ 1, so Ret is nondecreasing.

**Lemma E (occurrence transfer; uses acow ch. 2).** For every factor w of length n, write p_{ℓ(w)} = u w. Then the occurrences of w are exactly the occurrences of p_{ℓ(w)} shifted by |u|. Hence gap(w) = Ret(ℓ(w)). *Proof.* Every occurrence of p_{ℓ(w)} yields one of w. Conversely, let w occur at q, and let v be the longest suffix of u such that v w ends at q + n. Suppose v ≠ u. If q − |v| = 0, then v w is a prefix of f shorter than p_{ℓ(w)} that ends with w, which contradicts the minimality of ℓ(w). Otherwise the letter c before v w at q − |v| differs from the letter d that precedes v in u. Then c v w and d v w are both factors, so v w is left special. By acow Prop. 2.1.23 and Ex. 2.1.24 (ms pp. 55-56), the left special factors of f are exactly its prefixes, so v w is again a prefix of f shorter than p_{ℓ(w)} ending with w, the same contradiction. ∎

**Reduction.** Every factor occurs infinitely often, by Lemma P, because each factor lies in some prefix p_ℓ. Let M(n) = max_{|w| = n} gap(w). Then R(n) = n − 1 + M(n). *Proof.* (≥) Take w and consecutive occurrences q < q' with q' − q = M(n). The factor f[q+1 .. q'+n−2] has length M(n) + n − 2 and contains no occurrence of w. (≤) Let v be a factor of length m = M(n) + n − 1 and w a factor of length n. Choose an occurrence j of v after the first occurrence of w; one exists because v occurs infinitely often. Let r ≤ j be the last occurrence of w at or before j. If r < j, the next occurrence r' satisfies j < r' ≤ r + M(n) ≤ j − 1 + M(n) = j + m − n. In both cases w lies inside v. ∎ By Lemma E and the monotonicity of Ret, M(n) = Ret(A(n)), where A(n) = max_{|w|=n} ℓ(w) is the length of the shortest prefix containing every factor of length n. A is nondecreasing, because every factor of length n extends to the right.

**Lemma W (singular words: lower bound on A).** For k ≥ 1, let w_k = λ_{k−1} p_{G_k − 1}, a word of length G_k. Then ℓ(w_k) = G_{k+2} − 1, so A(G_k) ≥ G_{k+2} − 1. *Proof.* By S_k, w_k occurs exactly where p_{G_k−1} starts a k-block and the preceding block ends with λ_{k−1}. Blocks f_k end with λ_k, blocks f_{k−1} end with λ_{k−1}, and λ_k ≠ λ_{k−1}, since the last letters of f_0, f_1, f_2, … alternate a, b, a, …. So w_k occurs exactly at the k-block starts that follow a type-b block. The first b of f is its second letter, so the first such start is G_k + G_{k−1} = G_{k+1}. Hence ℓ(w_k) = G_{k+1} − 1 + G_k = G_{k+2} − 1. For k = 0, w_0 = b, with ℓ = 2 = G_2 − 1. ∎ (These w_k are b, aa, bab, aabaa, …, the singular words of Wen and Wen, 1994. That attribution is a pointer and was not read.)

**Lemma F (upper bound on A).** For k ≥ 2, f_k f_k is a prefix of f, and A(G_k − 1) ≤ 2G_k − 2. *Proof.* f_{k+2} = f_k (f_{k−1} f_k). By Lemma D, f_{k−1} f_k agrees with f_k f_{k−1} on G_{k+1} − 2 ≥ G_k letters (k ≥ 2), so it begins with f_k. Now f_k is primitive, because its letter counts are coprime, so its G_k conjugates are distinct. Their prefixes of length G_k − 1 are distinct too, because all conjugates have the same letter counts, so the missing last letter is determined. These G_k words all occur in p_{2G_k − 2}, the prefix f_k f_k minus its last letter. By Example 2.1.1 (ms pp. 41-42), f has exactly G_k factors of length G_k − 1, so all of them occur in p_{2G_k − 2}. ∎

**Theorem.** For G_i ≤ n < G_{i+1}: R(n) = n + G_{i+2} − 1. *Proof.* By monotonicity and Lemmas W and F, G_{i+2} − 1 ≤ A(G_i) ≤ A(n) ≤ A(G_{i+1} − 1) ≤ 2G_{i+1} − 2 ≤ G_{i+3} − 2 for i ≥ 1. For i = 0 (n = 1), directly A(1) = 2 ∈ [G_2 − 1, G_3 − 2] = [2, 3]. So A(n) ∈ [G_{i+2} − 1, G_{i+3} − 2], and Lemma P gives M(n) = Ret(A(n)) = G_{i+2}. The Reduction gives R(n) = n − 1 + G_{i+2}. ∎

**Corollary (Problem 8.3.9).** The inequality R(n)/n < 2 + φ_gold for every n, and the limit R(G_i)/G_i → 2 + φ_gold, follow from the theorem by the Binet argument already written in [acow8-chapter-problems](acow8-chapter-problems.md) (section on Problem 8.3.9). The Fibonacci word is aperiodic, so Problem 8.3.9 is false as printed. This is now proved, not only checked. Whether Problem 8.3.9 was meant with a lim sup, and what the extremal constant is for all aperiodic words, remains unknown here. The Notes' references were not read.

## Checks (computational-evidence)

`fibrec.py` checks each lemma separately on a 400 000-letter prefix (`fibrec_small.out`, 3 min 20 s, zero failures):

| lemma | range |
|---|---|
| D | k = 1..26 |
| S (occurrences of p_{G_k−1} = block starts; block contents) | k = 1..22 |
| P (Ret(ℓ) = G_k) | ℓ = 1..46 366 |
| W, F (first end of w_k; f_k f_k prefix) | k = 1..20 |
| count of length-n factors = n + 1; A(n) in [G_{i+2} − 1, G_{i+3} − 2] | n = 1..200 |
| E (occurrence transfer, every factor) | n = 1..120 |
| R(n) from max gaps equals the closed form | n = 1..200 |
| R(n) by direct window scan (R works, R − 1 fails) | n = 1..60 |

The prefix-window computations look only at positions far from the end of the prefix, at least G_{i+4} away. No second reader.
