```toml
id = "period-set"
kind = "structure"
notation = "Per(w) ⊆ {0, …, |w|}"
standing = "source-stated characterisation; necessity and sufficiency independently-proved here; computational-evidence for n ≤ 18"
statement = "A set Π with 0 = p_0 < p_1 < … < p_s = n is the period set of some word of length n iff, for every h with δ_h = p_h − p_{h−1} ≤ n − p_h, (a) p_h + δ_h ∈ Π and (b) δ_{h+1} does not divide δ_h with quotient at least 2. Such a Π is then realised over every two-letter alphabet."
hypotheses = ["words over an arbitrary alphabet; n ≥ 0; periods counted with 0 included"]
sources = ["acow, representation acow-ms, manuscript pp. 242–245, Section 8.1.3, Theorem 8.1.11 and the worked example after it; printed locator unknown", "acow, acow-ms, chapter 8 notes, attribution to Guibas and Odlyzko 1981 (equivalence of conditions 1–3) and others for condition 4"]
dependencies = ["binary-period-realisation (library/constructions/binary-period-realisation/)", "acow Lemma 8.1.1, Lemma 8.1.3, Theorem 8.1.4 (Fine–Wilf), Problem 8.1.1 as used below"]
evidence = ["research/factorisation-and-periodicity/period-sets/witness.py (rule E1)", "research/factorisation-and-periodicity/period-sets/log.md"]
```

# The period set of a finite word

## Formation

Let w = w_1 ⋯ w_n be a word of length n over any alphabet. An integer p with 1 ≤ p ≤ n is a **period** of w when w_i = w_{i+p} for every 1 ≤ i ≤ n − p. Following the source convention, the **period set** is

  Per(w) = {0} ∪ {p : 1 ≤ p ≤ n, p a period of w}.

**Border description.** p ∈ Per(w) exactly when w has a border of length n − p: a word that is both a prefix and a suffix of w, the empty word and w itself included. So Per(w) = {n − |b| : b a border of w}. It always contains 0, from the border w, and n, from the empty border. *Standing: elementary, independently-proved (the definitions coincide index by index).*

**Boundary cases.** Per(ε) = {0}. For a letter a, Per(a) = {0, 1}. Per(w) = {0, …, n} iff w is a power of a single letter. w is unbordered iff Per(w) = {0, n}.

**Transport.** Per is invariant under any injective renaming of letters, since equality of letters is all it reads. Under reversal, Per(w̃) = Per(w), because borders reverse to borders. A non-injective letter map can only enlarge Per. *Standing: independently-proved (immediate from the definition).*

**What it forgets.** Per(w) records only the autocorrelation of w with itself. Many words share one period set: for n = 18 there are 2^18 binary words but only 87 period sets (computed, rule E1).

## Notation for the characterisation

Write Π = {0 = p_0 < p_1 < ⋯ < p_s = n} and δ_h = p_h − p_{h−1} for 1 ≤ h ≤ s. The **tail sets** are

  Π_h = {p − p_h : p ∈ Π, p ≥ p_h},  0 ≤ h ≤ s,

so that Π_0 = Π and Π_s = {0}. The set Π_h lies in {0, …, n − p_h}, contains both ends, and its consecutive differences are δ_{h+1}, …, δ_s. Call index h **short** when δ_h ≤ n − p_h. A short index has p_h < n, so h < s and δ_{h+1} exists.

## Law: characterisation of period sets

**Theorem.** For a set Π as above, the following are equivalent.

1. Π = Per(w) for some word w over a two-letter alphabet.
2. Π = Per(w) for some word w over some alphabet.
3. For every short h: (a) p_h + kδ_h ∈ Π for 1 ≤ k ≤ ⌊(n − p_h)/δ_h⌋; and (b) if δ_{h+1} < δ_h then δ_h + δ_{h+1} > n − p_h + gcd(δ_h, δ_{h+1}).
4. For every short h: (a) p_h + δ_h ∈ Π; and (b) if δ_h = kδ_{h+1} for an integer k, then k = 1.

*Standing:* the statement is source-stated (acow-ms p. 242, Theorem 8.1.11). The proofs below are written independently. The equivalence of 1–4 was checked exhaustively for n ≤ 18 over binary words, and for n ≤ 11 over every alphabet, by enumerating restricted-growth strings (rule E1, all pass). The count of period sets for n = 1, …, 18 agrees with OEIS A005434 (b-file retrieved 2026-12-05).

### Tools used

These are standard and source-stated in acow-ms, pp. 238–241 and problems p. 269. They are restated here so the record stands alone.

- **(F1)** If q < p ≤ |w| are periods of w, then the prefix and the suffix of w of length |w| − q have period p − q (acow Lemma 8.1.1).
- **(F2)** If p is a period of w and r ≤ |w| − p is a period of the suffix of length |w| − p, then p + r is a period of w. Every multiple of a period that does not exceed |w| is a period (acow Problem 8.1.1).
- **(F3)** Fine–Wilf: if p and q are periods of w and |w| ≥ p + q − gcd(p, q), then gcd(p, q) is a period (acow Theorem 8.1.4).
- **(F4)** If w has period q and a factor v with |v| ≥ q has period r dividing q, then w has period r (acow Lemma 8.1.3).

### 2 ⇒ 3

Let Π = Per(w) and let h be short. Let x be the suffix of w of length n − p_{h−1} and y the suffix of length n − p_h. By (F1), applied to the periods p_{h−1} < p_h, the word x has period δ_h. Since y is a suffix of x and |y| ≥ δ_h, y also has period δ_h, and so does every multiple kδ_h ≤ |y|. Then (F2), applied to the period p_h and the suffix y, gives p_h + kδ_h ∈ Π. That is (a).

For (b), suppose δ_{h+1} < δ_h and |y| = n − p_h ≥ δ_h + δ_{h+1} − g, where g = gcd(δ_h, δ_{h+1}). By (F1) again, y has period δ_{h+1}. By (F3), y has period g. Now y is a factor of x with |y| ≥ δ_h, x has period δ_h and g divides δ_h, so (F4) gives x period g. By (F2), p_{h−1} + g ∈ Π. But p_{h−1} < p_{h−1} + g ≤ p_{h−1} + δ_{h+1} < p_h, which contradicts the fact that p_{h−1} and p_h are consecutive in Π.

### 3 ⇒ 4

Condition (4a) is (3a) with k = 1. For (4b), suppose δ_h = kδ_{h+1} with k ≥ 2 at a short h. Then δ_{h+1} < δ_h and gcd(δ_h, δ_{h+1}) = δ_{h+1}. So (3b) gives δ_h > n − p_h, contradicting shortness.

### 4 ⇒ 1

This is the explicit construction in [binary-period-realisation](../../constructions/binary-period-realisation/binary-period-realisation.md). It builds binary words w_s, …, w_0 with Per(w_h) = Π_h, and each w_h is a suffix of w_0.

### 1 ⇒ 2

Trivial.

## Consequences and alternative descriptions

- **Alphabet independence.** Every period set over any alphabet is a period set over {a, b}, and over any two chosen letters (2 ⇒ 1). *Standing: source-stated (Guibas–Odlyzko, via acow), independently-proved here.*
- **Non-increasing differences.** If h is short then p_h + δ_h ∈ Π forces δ_{h+1} ≤ δ_h. If h is not short then δ_{h+1} ≤ n − p_h < δ_h. Either way δ_1 ≥ δ_2 ≥ ⋯ ≥ δ_s (acow Problem 8.1.9; this argument is independent).
- **Hereditary tails.** If Π satisfies condition 4, then so does every tail set Π_h. The short indices and the differences are shifted, but the conditions read the same. The realisation has the stronger property that the suffix of length n − p_h of the realising word has period set exactly Π_h. For an arbitrary word, the suffix of length n − p_h only has Per ⊇ Π_h, by (F1). *Standing: independently-proved; equality for the constructed word by the construction record.*
- **Counts.** The number of period sets of length n, for n = 0, …, 18, is 1, 1, 2, 3, 4, 6, 8, 10, 13, 17, 21, 27, 30, 37, 47, 57, 62, 75, 87. *Standing: computational-evidence (rule E1).*

## Open threads (not attempted here)

- Condition 4 decides membership in O(s) arithmetic steps. The source's Section 8.1.3 does not discuss enumeration or asymptotic counting of period sets. The growth rate is unknown in this library.
- Two-dimensional and circular analogues of period sets, and the relation to the critical factorisation theorem in Section 8.2, are not treated here.
