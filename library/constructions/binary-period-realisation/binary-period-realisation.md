```toml
id = "binary-period-realisation"
kind = "construction"
notation = "realise(Π) ∈ {a, b}^n with Per(realise(Π)) = Π"
standing = "independently-proved; computational-evidence for n ≤ 18 (rule E2) and for the filler lemma (rule E3)"
statement = "For every Π satisfying condition 4 of the period-set characterisation, an explicit deterministic recursion over the tail sets Π_s, …, Π_0 yields a binary word with period set exactly Π. The only non-trivial step uses the filler lemma: for nonempty w and distinct letters a ≠ b, one of w a^m w and w b^m w has least period |w| + m."
hypotheses = ["Π = {0 = p_0 < … < p_s = n} satisfies condition 4 of library/structures/period-set/period-set.md", "a ≠ b letters"]
sources = ["acow, acow-ms, manuscript pp. 243–245, proof of Theorem 8.1.11 (4 ⇒ 1), whose recursion over the sets Π_h and Case 2 step this follows; the filler lemma and the constant-filler Case 1 are not in the source"]
dependencies = ["period-set (library/structures/period-set/period-set.md)", "Fine–Wilf (acow Theorem 8.1.4)", "acow Lemma 8.1.1, Problem 8.1.1"]
evidence = ["research/factorisation-and-periodicity/period-sets/witness.py (rules E2, E3; function realise)", "research/factorisation-and-periodicity/period-sets/audit.md"]
```

# Realising a period set over two letters

## Domain and output

The input is a set Π = {0 = p_0 < ⋯ < p_s = n} that satisfies condition 4 of [period-set](../../structures/period-set/period-set.md), together with two distinct letters a and b. The output is a word over {a, b} of length n whose period set is exactly Π. Notation follows the structure record: δ_h = p_h − p_{h−1}, tail sets Π_h, and h is short when δ_h ≤ n − p_h.

## Construction

Set w_s = ε. For h = s, s−1, …, 1, write w = w_h and ℓ = |w| = n − p_h, and define w_{h−1} as follows.

- **Case 1, h not short (δ_h > ℓ).** Let m = δ_h − ℓ ≥ 1.
  - If w = ε, set w_{h−1} = a b^{m−1}. This word is unbordered.
  - Otherwise set w_{h−1} = w a^m w if that word has least period δ_h, and w_{h−1} = w b^m w if it does not.
- **Case 2, h short (δ_h ≤ ℓ).** Set w_{h−1} = (prefix of w of length δ_h) · w.

Output w_0. Each w_h is a suffix of w_{h−1}, and |w_{h−1}| = |w_h| + δ_h.

*Cost.* There are s steps. A Case 1 step computes one least period in time linear in the length, using the border (failure) function, so the total time is O(ns). *Standing: independently-proved (direct count); not optimised.*

*Worked example.* For Π = {0, 11, 14, 17, 18}, the source's example set, the construction gives w_3 = a, then w_2 = a b b a, then w_1 = abb · abba, and finally w_0 = abbabba · aaaa · abbabba = abbabbaaaaaabbabba. This is the same word the source exhibits, although the source chooses the filler letters differently. Per(w_0) = {0, 11, 14, 17, 18} was checked by computer. *Standing: computational-evidence.*

## Correctness

**Invariant.** Per(w_h) = Π_h for h = s, …, 0. Base: Per(ε) = {0} = Π_s.

**Extension lemma.** Let w′ have period d ≥ 1, and let w be its suffix of length |w′| − d. Then for every q ≥ 0, d + q ∈ Per(w′) if and only if q ∈ Per(w).
- (⇐) is (F2).
- (⇒), for q > 0, is (F1) applied to the periods d < d + q.

Hence Per(w′) ∩ [d, |w′|] = d + Per(w).

Apply this with d = δ_h, w′ = w_{h−1} and w = w_h. Since Π_{h−1} = {0} ∪ (δ_h + Π_h), it remains, in each case, to show two things: that δ_h is a period of w_{h−1}, and that w_{h−1} has no period t with 0 < t < δ_h.

**Case 1.** w_h is a border of w_{h−1}, so δ_h = |w_{h−1}| − |w_h| is a period.
- If w_h = ε, then w_{h−1} is unbordered of length δ_h, so it has no smaller period.
- Otherwise, the filler lemma below guarantees that the chosen word has least period δ_h.

Condition 4 is not used in Case 1.

**Case 2.** Condition (4a) says p_h + δ_h ∈ Π, so δ_h ∈ Π_h = Per(w_h). A word whose suffix w_h has period δ_h, extended on the left by the prefix of w_h of length δ_h, has period δ_h.

Now suppose 0 < t < δ_h and t ∈ Per(w_{h−1}).
- t ≤ ℓ, so t is a period of the suffix w_h.
- By (F1) applied to t < δ_h, the suffix of w_{h−1} of length |w_{h−1}| − t has period δ_h − t. That suffix contains w_h as a suffix, so δ_h − t ∈ Per(w_h).

Because ℓ ≥ δ_h > 0, h < s and the least positive period of w_h is δ_{h+1}. So δ_{h+1} ≤ t and δ_{h+1} ≤ δ_h − t.
- Then δ_{h+1} + t ≤ δ_h ≤ ℓ, so Fine–Wilf (F3) makes gcd(δ_{h+1}, t) a period of w_h. Minimality of δ_{h+1} gives δ_{h+1} | t.
- In the same way, δ_{h+1} | δ_h − t.

Hence δ_{h+1} | δ_h with quotient δ_h/δ_{h+1} ≥ 2, because δ_{h+1} ≤ t < δ_h. This contradicts (4b).

Therefore Per(w_0) = Π_0 = Π. *Standing: independently-proved.* The Case 2 argument follows the same lines as the source's Case 2. The Case 1 step replaces the source's.

## The filler lemma

**Lemma.** Let w be a nonempty word of length k over any alphabet, let a ≠ b be letters and let m ≥ 1. Then at least one of s_a = w a^m w and s_b = w b^m w has least period K = k + m. Equivalently, it has no border longer than k.

*Standing: independently-proved here. Exhaustively checked for binary w with |w| ≤ 14 and m ≤ |w| + 3, and for ternary w with |w| ≤ 8, m ≤ |w| + 2 and all ordered letter pairs (rule E3, 1 609 520 cases, no failure). Relation to the published literature: unknown; not found in acow Section 8.1.*

*Proof.* Both words have length N = 2k + m, and K is a period of each, because w is a border. Suppose s_c fails for c ∈ {a, b}, and let p be its least period, so p < K. Three cases arise.

- **(i) k ≤ p < K.** Then the border of length L = N − p satisfies k < L ≤ K. Comparing that prefix and suffix gives w c^j = c^j w with j = L − k ≥ 1. A word that commutes with c^j is a power of c, so w = c^k.
- **(ii) p ≤ m.** The factor c^m is at least one period long, so every residue class modulo p contains a c, and s_c = c^N. Again w = c^k.
- **(iii) m < p < k.**

If w = a^k, then s_b = a^k b^m a^k has no border longer than k. Take a border of length L with k < L < N.
- If L ≤ K, the prefix begins with a and the suffix begins with b.
- If L > K, look at position L − K + 1 ≤ k: the prefix has a there and the suffix has b.

So if s_a fails in case (i) or (ii), then s_b succeeds, and symmetrically. Hence if both fail, both fail in case (iii), with least periods p and q in (m, k). In particular k > m, so K > 2m.

**Step 1: p divides K.** s_a has periods p and K, and N = K + k > K + p ≥ p + K − gcd(p, K). By Fine–Wilf, gcd(p, K) is a period of s_a. Minimality of p forces gcd(p, K) = p. Likewise q | K. Both are proper divisors of K, so p, q ≤ K/2.

**Step 2: circular words.** s_a is the prefix of length N ≥ K + p of the K-periodic word (w a^m)^ω and has period p. So the circular word c_a = w a^m, indexed by Z_K, is invariant under the rotation i ↦ i + p. Likewise c_b = w b^m is invariant under i ↦ i + q. The two words agree except on the block B = {k+1, …, k+m}.

**Step 3: contradiction.** Let j = k + 1 ∈ B.
- Since m < p ≤ K/2 < K − m, the position j + p lies outside B. Likewise j + q lies outside B.
- If p = q, then a = c_a(j) = c_a(j+p) = c_b(j+p) = c_b(j) = b.
- If p ≠ q, then 2m < p + q < K, so j + p + q also lies outside B. Then

  a = c_a(j) = c_a(j+p) = c_b(j+p) = c_b(j+p+q) = c_a(j+p+q) = c_a(j+q) = c_b(j+q) = c_b(j) = b.

  The steps alternate between rotation invariance and the agreement of c_a and c_b outside B.

Either way a = b, a contradiction. ∎

**Boundaries.**
- The lemma is false for w = ε and m ≥ 2, since c^m has period 1. Hence the separate unbordered filler.
- A single constant filler does not suffice. For w = aba and m = 1, the word w b w = abababa has period 2 (log entry 2). Both letters are genuinely needed.
- Which of the two letters works is decided here by computing a least period. A closed-form rule for the choice is unknown.

## Comparison with the source's Case 1

The source chooses the m filler letters one at a time, in a centre-first order. Each choice ensures that the partial word has no period below the current length bound, and the source argues inductively that a choice always exists (acow-ms pp. 243–245). The written inductive step is incomplete: see [audit.md](../../../research/factorisation-and-periodicity/period-sets/audit.md), item A2. The greedy procedure itself never got stuck in an exploratory exhaustive check, for binary |w| ≤ 11 and m ≤ |w| + 3, under two readings of the order. The constant filler above removes the need for that procedure. *Standing of the exploratory check: computational-evidence, not a frozen rule.*

## Further uses (not developed here)

The lemma says that any nonempty w can be completed to an unbordered-beyond-|w| "w-sandwich" with a constant middle. It may serve other autocorrelation constructions, such as realising prescribed border sets of factors or periods of partial words. Untested.
