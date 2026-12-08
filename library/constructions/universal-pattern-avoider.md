+++
id = "construction.universal-pattern-avoider"
kind = "construction"
notation = "A_k = {a_0..a_{2k-1}, b_0..b_{2k-1}} (4k letters, indices mod 2k); phi_k the 2k-uniform morphism below; w(k) = phi_k^omega(a_0); a pattern p is a word over variables, encountered by w when h(p) is a factor of w for some non-erasing h"
standing = "source-stated (the construction, Lemmas 3.2.6-3.2.8, Corollary 3.2.9, Problem 3.2.2); independently-proved (the decoding rules of Lemma 3.2.6 re-derived below); computational-evidence (Lemma 3.2.6 on long prefixes for k <= 4; no encounter of an avoidable pattern on finite prefixes)"
statement = "For k >= 1, the fixed point w(k) of phi_k: a_i -> a_0 b_i a_1 b_{i+1} ... a_{k-1} b_{i+k-1}, b_i -> a_k b_i a_{k+1} b_{i+1} ... a_{2k-1} b_{i+k-1} avoids every avoidable pattern with at most 2k-1 variables (Corollary 3.2.9). Every length-2 factor of w(k) occurs at a single position class mod 4k and determines the letter it came from under phi_k (Lemma 3.2.6), which lets an occurrence of a pattern in phi_k(v) be pulled back to an occurrence in v of a reduced pattern (Lemma 3.2.7). Hence every avoidable pattern on n variables is 4 ceil((n+1)/2)-avoidable (Theorem 3.3.4, law.avoidability-index-bounds)."
hypotheses = ["k >= 1", "patterns over a countable variable set, non-erasing morphisms", "avoidable / reducible as in construction.zimin-reduction"]
sources = [
  "acow; acow-ms; manuscript p. 106; ch. 3, sec. 3.2.3; definition of phi_k and w(k), Lemma 3.2.6 with its four decoding rules",
  "acow; acow-ms; manuscript pp. 106-107; ch. 3, sec. 3.2.3; Lemma 3.2.7 (decisive words, the morphism f and the reduction F_0, F_1, ..., F_k)",
  "acow; acow-ms; manuscript pp. 107-108; ch. 3, sec. 3.2.3; Lemma 3.2.8, proof of Theorem 3.2.1, Corollary 3.2.9",
  "acow; acow-ms; manuscript p. 116; ch. 3, Problems; Problem 3.2.2 (locked patterns are 4-avoidable; hint: w(1) avoids them)",
  "acow; acow-ms; manuscript pp. 117-118; ch. 3, Notes; the construction is credited to Mel'niuk (unpublished), adapted from Zimin's proof",
]
dependencies = ["library/constructions/zimin-reduction.md", "library/laws/avoidability-index-bounds.md"]
evidence = ["research/equations-and-constraints/acow3-universal-avoider/LOG.md", "research/equations-and-constraints/acow3-universal-avoider/avoider.py", "research/equations-and-constraints/acow3-universal-avoider/encounter.c", "research/equations-and-constraints/acow3-universal-avoider/results.txt"]
+++

# The universal avoider w(k)

Printed-edition locators are unknown; manuscript pages only. Definitions of free set, reduction and reducible: `library/constructions/zimin-reduction.md`.

## Construction (source-stated, p. 106)

Alphabet A_k of 4k letters a_0, ..., a_{2k-1}, b_0, ..., b_{2k-1}, indices mod 2k. The morphism phi_k is uniform of length 2k:

- phi_k(a_i) = a_0 b_i a_1 b_{i+1} ... a_{k-1} b_{i+k-1}
- phi_k(b_i) = a_k b_i a_{k+1} b_{i+1} ... a_{2k-1} b_{i+k-1}

Both images start with an a-letter (a_0 or a_k) and alternate a, b, so w(k) = phi_k^omega(a_0) is well defined and alternates a-letters (even positions) and b-letters (odd positions). For k = 1: a_0 -> a_0 b_0, a_1 -> a_0 b_1, b_0 -> a_1 b_0, b_1 -> a_1 b_1.

## Synchronisation and decoding (Lemma 3.2.6; rules re-derived here)

*Even positions.* An a-letter of w(k) sits at an even position and its image is followed by the image of a b-letter, which starts with a_k; a b-letter's image is followed by an a-letter's image, which starts with a_0. Inside an image the a-indices run consecutively. So the a-indices at even positions run a_0, a_1, a_2, ... cyclically: w(k)_{2i} = a_{i mod 2k}. An a-letter therefore fixes the position mod 4k, and every length-2 factor contains one.

*Preimage.* A factor v of length 2 at position n lies in the image of the letter x at position floor(n/2k) (or straddles its last letter and the next image's first letter, a_0 or a_k). Inside phi_k(a_x) the pairs are a_t b_{x+t} and b_{x+t} a_{t+1} (t < k), so x = a_{j-i} for v = a_i b_j or v = b_j a_{i+1} with i <= k-1; inside phi_k(b_x) the pairs are a_{k+t} b_{x+t} and b_{x+t} a_{k+t+1}, so x = b_{j+k-i} for i >= k. These are the four printed rules. There are 8k^2 such pairs, all distinct.

Checked (computational evidence): on prefixes of 32,768 to 65,536 letters for k = 1..4, the 8k^2 pairs are exactly the length-2 factors, each has one residue mod 4k and one preimage, and the rules match every occurrence (`results.txt` R1).

## Why w(k) avoids avoidable patterns (source-stated outline, pp. 106-108)

For each letter x the 2k pairs recognising phi_k(x) end in 2k different letters. If p has fewer than 2k variables, some recognising pair for x, the *decisive word* d_x, ends in a letter that starts no h(variable); then every occurrence of d_x in h(p) lies inside a single h(variable). Reading the decisive words inside each h(variable) gives a non-erasing h' with h'(q) a factor of v, where q deletes the variables containing no decisive word (Lemma 3.2.7). That deletion need not be a free set, so the source builds an auxiliary pattern f(p) over E and A_k whose reduction by the free sets {b_0..b_{2k-1}}, then {a_i, a_{k+i}} for i = 1..k-1, then {a_0, a_k} lands on q, and concludes p reduces to q via Lemma 3.2.5. Iterating from phi_k^m(a_0) down to a single letter (Lemma 3.2.8) shows: if w(k) encounters p with fewer than 2k variables, p is reducible, hence unavoidable (Lemma 3.2.2). This is Corollary 3.2.9 and the hard direction of Theorem 3.2.1 (take k = ceil((|alph p| + 1)/2)).

## Finite evidence (computational evidence, not proof)

Exhaustive encounter searches (`encounter.c`, every start and every image length on the prefix):

- w(1) prefix 4,096 avoids a^2, ..., a^7.
- w(2) prefix 256 avoids all 533 irreducible normal-form patterns with at most 3 variables and length at most 7; at prefix 1,024 none of them is encountered (416 decided, 117 over budget).
- All 17 reducible normal-form patterns with at most 3 variables and length 1..7 are encountered by the w(2) prefix 1,024 (control).
- **The five patterns aabac, aabaca, aabca, ababcb, abbcb**, left `unknown` by `research/equations-and-constraints/zimin-avoidability` (no avoider found on k <= 5 letters), are irreducible, so by Corollary 3.2.9 w(2) avoids them: avoidability index at most 8. The w(2) prefix 4,096 avoids each (exhaustive). Their exact indices remain unknown.
- Problem 3.2.2 (locked patterns, AG(p) connected, are 4-avoidable, via w(1)): the w(1) prefix 256 avoids all 329 locked patterns with at most 3 variables and length at most 7; at 1,024, 264 decided avoided and 65 over budget, none encountered.

## Boundaries and open points

- k = 1 covers only one-variable patterns in Corollary 3.2.9, yet the w(1) prefix 1,024 avoids all 55 irreducible two-variable patterns up to length 6 (exploratory; consistent with Problem 3.2.2, not a sharpening claim).
- The prefix checks cannot certify avoidance of an infinite word; only the source's proof does. No second reader of the derivation above.
