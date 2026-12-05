+++
id = "construction.central-words"
kind = "construction"
notation = "m >= 2; h a unit modulo m with 1 <= h <= m - 1; z_{h,m} = a_1 ... a_{m-2} with a_n = floor((n+1)h/m) - floor(nh/m); |w|_1 the number of letters 1 in w"
standing = "source-stated (definition, characterisation, periods, count, P10P factorisation); independently-proved (rotation description, periods, palindromicity, unique pair, count, inverse map, colouring identification, location of the P10P split); computational-evidence (2 <= m <= 60; split for 4 <= m < 200)"
statement = "Central words of length m - 2 over {0, 1} are exactly the words z_{h,m}, h a unit mod m; h -> z_{h,m} and w -> |w|_1 + 1 are mutually inverse. z_{h,m} is the 2-colouring of the Fine–Wilf period graph G(m - 2; k, m - k) with kh = 1 mod m."
hypotheses = ["binary alphabet {0, 1} (a two-letter renaming transports everything)", "m >= 2"]
sources = [
  "acow; acow-ms; manuscript p. 60; ch. 2, sec. 2.2.1; definition of central words and Corollary 2.2.9",
  "acow; acow-ms; manuscript pp. 61-62; ch. 2, sec. 2.2.1; Theorem 2.2.11",
  "acow; acow-ms; manuscript pp. 62-63; ch. 2, sec. 2.2.1; definition of z_{h,m}, Proposition 2.2.12, Examples 2.2.13-2.2.14",
  "acow; acow-ms; manuscript p. 63; ch. 2, sec. 2.2.1; Corollary 2.2.16",
]
dependencies = ["library/laws/fine-wilf.md"]
evidence = ["research/factorisation-and-periodicity/fine-wilf-extremal/LOG.md", "research/factorisation-and-periodicity/fine-wilf-extremal/check.py"]
+++

# Central words as Fine–Wilf extremal words and as rotation codings

Printed-edition locators are unknown. Manuscript pages are the manuscript's running-head numbers.

## Source content

**Source-stated.** acow-ms p. 60 defines a word w as *central* when w01 is a standard word. Standard words are generated from the pair (0, 1) by (u, v) ↦ (u, uv) and (u, v) ↦ (vu, v). Corollary 2.2.9 gives the central words as 0*, 1* and the palindromes in P10P, with a unique such factorisation. Theorem 2.2.11 (pp. 61–62) says w is central exactly when it has two periods k, ℓ with gcd(k, ℓ) = 1 and |w| = k + ℓ − 2. For a non-unary w = p10q with p, q palindromes, the pair is {|p| + 2, |q| + 2} and unique. Proposition 2.2.12 (pp. 62–63) says z_{h,m} is central with periods k and m − k, where kh ≡ 1 (mod m). Corollary 2.2.16 (p. 63) counts φ(m + 2) central words of length m.

This record adopts the period characterisation of Theorem 2.2.11 as the working definition. The arguments below use only that characterisation and [fine-wilf.md](../laws/fine-wilf.md). The equivalence with the standard-pair definition rests on the source.

## Construction: z_{h,m} as a rotation coding (independently proved)

Write r_n = nh mod m. Then a_n = ⌊(n+1)h/m⌋ − ⌊nh/m⌋ equals 1 exactly when the step from r_n to r_n + h passes a multiple of m:

> a_n = 1  ⇔  r_n ∈ [m − h, m − 1],  for 1 ≤ n ≤ m − 2.

So z_{h,m} codes the orbit of the rotation r ↦ r + h on ℤ/m, read through the window [m − h, m − 1].

**Height.** Σ a_n telescopes to ⌊(m−1)h/m⌋ − ⌊h/m⌋ = h − 1, since 1 ≤ h ≤ m − 1.

**Periods.** Let k ≡ h^{−1} (mod m) with 1 ≤ k ≤ m − 1, and set ℓ = m − k. Shifting n by k adds 1 to the residue: r_{n+k} = r_n + 1. The window indicator changes only when r_n = m − h − 1, that is n ≡ −(k + 1), or when r_n = m − 1, that is n ≡ −k. These are n = ℓ − 1 and n = ℓ, both outside the range 1 ≤ n ≤ (m − 2) − k = ℓ − 2 that the period condition tests. So a_{n+k} = a_n there, and k is a period. Symmetrically, shifting by ℓ subtracts 1. The only changes are at n ≡ −1 and n ≡ 0 mod m, outside 1 ≤ n ≤ k − 2, so ℓ is a period. gcd(k, ℓ) = gcd(k, m) = 1. This is the content of Proposition 2.2.12, proved here without the standard-pair machinery.

**Palindrome.** r_{m−1−n} ≡ −h − r_n. If r_n ∈ [m − h, m − 1], the residue is 2m − h − r_n ∈ [m − h + 1, m], and the value m (r_n = m − h, n ≡ −1) is out of range. If r_n ∈ [0, m − h − 1], it lies in [1, m − h], and the value m − h (r_n = 0, n ≡ 0) is out of range. So a_{m−1−n} = a_n.

**Boundary cases.** m = 2 gives the empty word. h = 1 gives 0^{m−2} and h = m − 1 gives 1^{m−2}, matching Example 2.2.13. z_{h,m} is non-unary exactly when 2 ≤ h ≤ m − 2.

## Classification and inverse (independently proved)

**Every word with coprime periods p < q and length p + q − 2 is a renaming of a z.** By the law record, G(m − 2; p, q) with m = p + q has 2 components when p ≥ 2 and 1 component when p = 1. If p ≥ 2, then z_{h,m} with h ≡ p^{−1} (mod m) has periods p and q. It is non-unary, because h ≠ 1, m − 1 when p ≠ 1, m − 1. So it is constant on each component and takes different values on the two. **z_{h,m} is therefore exactly the 2-colouring of the Fine–Wilf graph G(m − 2; p, q).** The words with periods p and q are the four colourings: 0^{m−2}, 1^{m−2}, z_{h,m} and its complement z_{m−h,m}. The complement is the colouring with periods q, p, since m − h ≡ q^{−1}. Over a larger alphabet, they are these four words with 0, 1 replaced by any two letters.

**Uniqueness of the pair.** Suppose a non-unary w of length m − 2 had period pairs {p, q} ≠ {p′, q′}, both coprime with sum m. Assume p < p′ ≤ m/2. Then p + p′ ≤ m − 1 and p + q′ = m + p − p′ ≤ m − 1, so Fine–Wilf gives periods g = gcd(p, p′) and g′ = gcd(p, q′). Both are at most p, and g + g′ − 1 ≤ 2p − 1 ≤ m − 2, so w has period gcd(g, g′) = gcd(p, p′, m − p′), which divides gcd(p, m) = 1. That makes w unary, a contradiction. This is the same strategy as the source's proof of Theorem 2.2.11.

**Count.** Every unit h mod m gives a distinct word, since the height h − 1 differs. The central words of length m − 2 are 0^{m−2} and 1^{m−2}, together with two non-unary words for each unordered pair {p, m − p} with 2 ≤ p < m/2 and p a unit. These sets are disjoint by uniqueness. With φ(m)/2 − 1 such pairs (m ≥ 3), the total is 2 + φ(m) − 2 = φ(m). For m = 2 there is 1 word, the empty word, and φ(2) = 1. This is Corollary 2.2.16 for central words, with m − 2 in place of its m.

**Natural bijection.** The maps

> Z: (ℤ/m)^× → {central words of length m − 2}, h ↦ z_{h,m};  H: w ↦ |w|_1 + 1

satisfy H ∘ Z = id by the height computation. Z is injective between sets of the same size φ(m), so it is a bijection and Z ∘ H = id. Under the bijection, h ↦ m − h corresponds to the exchange 0 ↔ 1. The pair is {h^{−1}, −h^{−1}} mod m, so the period pair of z_{h,m} is read off directly from h. The map w ↦ pair forgets exactly the choice between w and its complement. The height H forgets nothing.

## The palindromic split located (independently proved)

**Source-stated.** acow-ms p. 60, Corollary 2.2.9: a non-unary central word w factors uniquely as p10q with p, q palindromes. Theorem 2.2.11: {|p| + 2, |q| + 2} is its period pair.

**Located.** Let 2 ≤ h ≤ m − 2 and k ≡ h^{−1} (mod m). Then z_{h,m} = p10q with |p| = k − 2. In other words, the left palindrome is short by exactly 2 from the inverse of the rotation step.

*Proof.* Use 1-indexed letters. r_{k−1} ≡ 1 − h = m − h + 1 lies in the window because h ≥ 2, so a_{k−1} = 1. r_k = 1 lies outside it because h ≤ m − 2, so a_k = 0. For p = a_1 … a_{k−2} and for q = a_{k+1} … a_{m−2}, the reflections n ↦ k − 1 − n and n ↦ m + k − 1 − n both send r_n to 1 − h − r_n (mod m). If r_n is in the window [m − h, m − 1], the image lies in [m − h + 2, m + 1]. Its two values that wrap are attained only at n ≡ k − 1 and n ≡ −1. If r_n is in [0, m − h − 1], the image lies in [2, m − h + 1], with the top two values attained only at n ≡ 0 and n ≡ k. None of these four residues occurs within the index ranges of p or q, so each reflection preserves the window indicator and p, q are palindromes. Uniqueness of the factorisation is the source's (Corollary 2.2.9). It is also confirmed by computation for 4 ≤ m < 200 (11756 words, `check.py`).

**Consequence.** The three descriptions of one non-unary central word line up. They are the unit h (height h − 1), the pair {h^{−1}, −h^{−1}} mod m (periods), and the split |p| = h^{−1} − 2, |q| = −h^{−1} − 2 (palindromes). Exchanging 0 and 1 sends h ↦ m − h, which swaps the roles of p and q.

## Example

**Source-stated.** acow-ms p. 63, Example 2.2.14 gives z_{5,18} = 0010001001000100, with periods 7 and 11. The computation reproduces that word and those periods, with 5^{−1} ≡ 11 (mod 18), so the pair is {11, 7}. The split is p = 001000100 (length 9 = 11 − 2), then 10, then q = 00100 (length 5 = 7 − 2).

## Computational evidence

`check.py` (investigation directory) passed every check here. For 2 ≤ m ≤ 20, it confirmed by brute force over all binary words that the words with a coprime period pair summing to m are exactly {z_{h,m}}, that there are φ(m) of them, that all are palindromes, and that each non-unary one has a unique pair. For 2 ≤ m ≤ 60 it confirmed that H inverts Z and that z_{h,m} has periods h^{−1}, m − h^{−1}. For all coprime 2 ≤ p < q < 30 it confirmed that the component partition of G(p + q − 2; p, q) is the letter partition of z_{p^{−1} mod m, m}.

## Uses and open threads

- Fine–Wilf extremal words for any d = gcd(p, q) are built from this record by placing z_{h, p′+q′} on the last residue column ([fine-wilf.md](../laws/fine-wilf.md)).
- The standard-pair definition and the link to characteristic Sturmian words (acow §2.2.2) are only cited here. Whether the rotation window also yields the standard pair (z_{h,m}10 = xy) directly is **unknown**: it is not attempted.
