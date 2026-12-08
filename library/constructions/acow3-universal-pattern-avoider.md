+++
id = "construction.acow3-universal-pattern-avoider"
kind = "construction"
notation = "A_k = {a_0..a_{2k-1}, b_0..b_{2k-1}} (4k letters, indices mod 2k); phi_k the 2k-uniform morphism below; w(k) = phi_k^omega(a_0); I_k(n) in Z/2k the index of the letter at position n (positions from 0); f the regular paperfolding sequence, f(2m) = f(m), f(2t+1) = t mod 2 (n >= 1); a pattern is locked when its adjacency graph AG(p) is connected"
standing = "source-stated (the morphism, Lemmas 3.2.3-3.2.8, Corollary 3.2.9, Theorem 3.2.1's converse, Problem 3.2.2); independently-proved (Toeplitz description of w(k), identification of w(1) with the parity-tagged paperfolding sequence); computational-evidence (Lemma 3.2.6 table exact for k <= 6; avoidance census of w(1), w(2) on finite prefixes; an exact witness that w(1) encounters the irreducible pattern abcbabc)"
statement = "phi_k(a_i) = a_0 b_i a_1 b_{i+1} ... a_{k-1} b_{i+k-1} and phi_k(b_i) = a_k b_i a_{k+1} b_{i+1} ... a_{2k-1} b_{i+k-1}. Its fixed point w(k) avoids every avoidable pattern with at most 2k - 1 variables (Corollary 3.2.9, source-stated), which proves that irreducible patterns are avoidable and that mu(p) <= 4 ceil((n+1)/2). Here: w(k) is the letter-to-letter coding of (n mod 2, I_k(n)) where I_k(2t) = t mod 2k and I_k(2kq + 2s + 1) = I_k(q) + s (0 <= s < k); for k = 1, I_1(n) = f(n+1), so w(1) is the regular paperfolding sequence tagged by position parity. The length-2 factors are exactly 8k^2 and the printed decode table of Lemma 3.2.6 is exact (k <= 6). w(1) encounters the irreducible 3-variable pattern abcbabc (exact witness), so the corollary's variable bound cannot be dropped, while w(1) is absent-tested for every locked pattern in the census (Problem 3.2.2)."
hypotheses = ["k >= 1; patterns over a countable variable set; non-erasing morphisms", "census statements are about the finite prefixes named, except encounters, which are exact for the infinite word"]
sources = [
  "acow; acow-ms; manuscript p. 104-105; ch. 3, sec. 3.2.3; Lemmas 3.2.3, 3.2.4 (transport of free sets along division)",
  "acow; acow-ms; manuscript p. 105; ch. 3, sec. 3.2.3; Lemma 3.2.5",
  "acow; acow-ms; manuscript p. 106; ch. 3, sec. 3.2.3; definition of phi_k and w(k), Lemma 3.2.6 with its decoding rules",
  "acow; acow-ms; manuscript pp. 106-107; ch. 3, sec. 3.2.3; Lemma 3.2.7 (decisive words)",
  "acow; acow-ms; manuscript pp. 107-108; ch. 3, sec. 3.2.3; Lemma 3.2.8, proof of Theorem 3.2.1, Corollaries 3.2.9-3.2.10",
  "acow; acow-ms; manuscript p. 116; ch. 3, Problems 3.2.2 (locked patterns 4-avoidable via w(1)) and 3.2.3 (2-chops)",
  "acow; acow-ms; manuscript pp. 117-118; ch. 3, Notes (Zimin; Bean, Ehrenfeucht and McNulty; Baker, McNulty and Taylor; Mel'nichuk's construction as adapted)",
]
dependencies = ["library/constructions/zimin-reduction.md", "library/laws/acow3-avoidability-index-bounds.md"]
evidence = ["research/construction-discovery/acow3-universal-avoider-morphisms/LOG.md", "research/construction-discovery/acow3-universal-avoider-morphisms/avoider.py", "research/construction-discovery/acow3-universal-avoider-morphisms/encounter.c", "research/construction-discovery/acow3-universal-avoider-morphisms/runs/c1.txt", "research/construction-discovery/acow3-universal-avoider-morphisms/runs/c2_encounters.tsv"]
+++

# The universal avoider w(k) (acow ch. 3, pp. 104-108)

Printed-edition locators are unknown; manuscript pages are the manuscript's running heads. Free sets, reduction and AG(p) are defined in `library/constructions/zimin-reduction.md`; this record is the half of Theorem 3.2.1 that the reduction record left source-stated.

## The construction (source-stated, p. 106)

On A_k, phi_k(a_i) interleaves a_0, ..., a_{k-1} with b_i, ..., b_{i+k-1}; phi_k(b_i) interleaves a_k, ..., a_{2k-1} with the same b's. phi_k is 2k-uniform, phi_k(a_0) begins with a_0, and w(k) is its fixed point. The source credits the construction to Mel'nichuk (unpublished, via Goralčík), adapted to Zimin's proof (p. 118).

## How it avoids (source-stated, with the checks made here)

*Synchronising and recognising letters (Lemma 3.2.6).* Letters alternate a, b; the a at position 2t is a_{t mod 2k}, so any factor of length 2 fixes its position mod 4k, and with its neighbouring a, a letter b_j recognises the letter x of w(k) whose image contains the factor: v = a_i b_j or b_j a_{i+1} gives x = a_{j-i} when i <= k - 1 and x = b_{j+k-i} when i >= k. Checked here exactly (closure of the length-2 factor set under phi_k, not a sample) for k = 1..6: there are exactly 8k^2 length-2 factors, each has one position mod 4k, the printed four rules decode every occurrence in a prefix of length 4k * 256, and for every letter x the 2k recognising words end in 2k distinct letters (the fact Lemma 3.2.7 uses).

*Desubstitution of patterns (Lemma 3.2.7, p. 106-107).* If 2k > |alph p| and phi_k(v) encounters p, pick for each letter x a decisive word: a recognising word of x whose last letter begins no h(alpha). Variables whose image contains no decisive word form a set V; reading decisive words gives h' with h'(delta_V(p)) a factor of v. V need not be free, so the source builds an auxiliary pattern r = f(p) over E plus A_k, reduces it by the free sets {b_0..b_{2k-1}}, {a_1, a_{k+1}}, ..., {a_0, a_k}, and concludes p reduces to delta_V(p) by Lemma 3.2.5 (division transports free sets, Lemmas 3.2.3-3.2.4). Iterating down the levels phi_k^m(a_0) (Lemma 3.2.8) shows a pattern with fewer than 2k variables met by w(k) is reducible. Hence Corollary 3.2.9: w(k) avoids every avoidable pattern on at most 2k - 1 variables, and with k = ceil((n+1)/2), every irreducible n-variable pattern is 4k-avoidable.

## A Toeplitz description (independently proved)

Position n of w(k) carries the letter type n mod 2 and an index I_k(n) in Z/2k, with

- I_k(2t) = t mod 2k, and
- I_k(2kq + 2s + 1) = I_k(q) + s mod 2k for 0 <= s < k.

*Proof.* The image of the letter at position q occupies positions 2kq..2kq + 2k - 1. Its a-letters are a_s or a_{k+s}, according as w(k)_q is an a or a b, that is as q is even or odd, and both equal a_{(kq+s) mod 2k}; its b-letters are b_{i+s}, where i is the index of w(k)_q, whatever its type. ∎

So w(k) is a letter-to-letter image of a 2k-automatic sequence over Z/2k whose even terms are a counter and whose odd terms copy the sequence itself with a shift, a generalised paperfolding (Toeplitz) scheme. For k = 1 the recursion is I_1(2t) = t mod 2 and I_1(2q + 1) = I_1(q); with g(n) = I_1(n - 1) this is g(2m) = g(m), g(2t + 1) = t mod 2, the regular paperfolding sequence. **w(1) is the regular paperfolding sequence f(n+1), each term tagged by the parity of its position** (checked on 16383 terms; proof by the two recursions). Corollary 3.2.9 for k = 1 then says this 4-letter word is square-free; the prefix of length 4096 indeed has no square.

## What w(1) and w(2) actually avoid (computational evidence)

Census over all normal-form patterns with at most 3 variables and length at most 7 (550), and for w(1) also all locked 4-variable patterns of length at most 8 (424), on prefixes of w(1) and w(2): an encounter is found by exact search and verified (it is a certificate for the infinite word); an absence is evidence for the prefix only (length 4096, or 1024 where the 4096 search exceeded its time cap; absence is also inferred from an absent divisor at the same prefix). Results, `runs/c2_encounters.tsv`:

| word | reducible, encountered | irreducible, encountered | irreducible, absent from prefix | unknown (time cap) |
|---|---|---|---|---|
| w(2), 8 letters | 17 of 17 | 0 | 533 (525 at 4096, 8 at 1024) | 0 |
| w(1), 4 letters | 17 of 17 | 1: abcbabc | 943 (881 at 4096, 62 at 1024) | 13 (locked, 4 variables, length 8) |

- Corollary 3.2.9 for k = 2 (at most 3 variables) holds on the whole family.
- **Problem 3.2.2's hint (w(1) avoids locked patterns):** no pattern among the 753 locked ones of the two families (329 with at most 3 variables, 424 with 4) is encountered; 740 are absent from the prefix and 13 four-variable ones stayed undecided within the cap.
- **w(1) does not avoid all irreducible 3-variable patterns.** abcbabc is irreducible (free sets {a}, {b}, {c}, {a, c}, none leading to a reducible pattern) and not locked (AG has the two components {a^L, b^R, c^L} and {b^L, a^R, c^R}); it occurs in w(1) at position 4 with h(a) = a_0, h(b) = b_1, h(c) = a_1 b_0 a_0 b_0 a_1 (length 15). This is the only irreducible pattern of the 3-variable family that w(1) meets; every other irreducible one, locked or not, is absent from the prefix. So the 2k - 1 variable bound of Corollary 3.2.9 cannot be removed for k = 1, and the class w(1) avoids is strictly between "at most 1 variable, avoidable" and "irreducible".

## Not established here

The converse half is source-stated: no step of Lemmas 3.2.3-3.2.8 was re-proved. Problem 3.2.2 is evidence on finite prefixes, not a proof. Whether w(1) avoids every locked pattern, and the exact class of patterns w(1) avoids, are open here. The ternary classification and the source's open Problem 3.3.5 are not addressed.
