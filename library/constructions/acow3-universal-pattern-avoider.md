+++
id = "construction.acow3-universal-pattern-avoider"
kind = "construction"
notation = "as in construction.universal-pattern-avoider: A_k (4k letters), phi_k, w(k) = phi_k^omega(a_0); in addition I_k(n) in Z/2k, the index of the letter of w(k) at position n (positions from 0); f the regular paperfolding sequence, f(2m) = f(m), f(2t+1) = t mod 2 (n >= 1); locked: AG(p) connected"
standing = "independently-proved (Toeplitz description of w(k); w(1) is parity-tagged paperfolding); computational-evidence (second, independent check of Lemma 3.2.6 by exact factor closure for k <= 6; census of w(1) on prefixes; an exact witness that w(1) encounters the irreducible pattern abcbabc); source-stated (Lemmas 3.2.3-3.2.5, located here for pp. 104-105)"
statement = "Complements construction.universal-pattern-avoider (library/constructions/universal-pattern-avoider.md), which records the morphism, Lemma 3.2.6 and Corollary 3.2.9. Here: w(k) is the letter-to-letter coding of (n mod 2, I_k(n)) with I_k(2t) = t mod 2k and I_k(2kq + 2s + 1) = I_k(q) + s (0 <= s < k); for k = 1, I_1(n) = f(n+1), so w(1) is the regular paperfolding sequence tagged by position parity, and Corollary 3.2.9 at k = 1 says that tagged word is square-free. w(1) encounters the irreducible, non-locked 3-variable pattern abcbabc (exact witness of length 15), the only irreducible pattern with at most 3 variables and length at most 7 it meets; it meets no locked pattern among 753 tested (13 undecided)."
hypotheses = ["k >= 1; patterns over a countable variable set; non-erasing morphisms", "census statements are about the finite prefixes named, except encounters, which are exact for the infinite word"]
sources = [
  "acow; acow-ms; manuscript pp. 104-105; ch. 3, sec. 3.2.3; Lemmas 3.2.3, 3.2.4 (free sets transported along division) and 3.2.5 (deleting a non-free set that a larger reduction forces)",
  "acow; acow-ms; manuscript p. 106; ch. 3, sec. 3.2.3; definition of phi_k and w(k), Lemma 3.2.6 with its decoding rules",
  "acow; acow-ms; manuscript pp. 107-108; ch. 3, sec. 3.2.3; Lemma 3.2.8, Corollaries 3.2.9-3.2.10",
  "acow; acow-ms; manuscript p. 116; ch. 3, Problem 3.2.2 (locked patterns 4-avoidable via w(1))",
]
dependencies = ["library/constructions/universal-pattern-avoider.md", "library/constructions/zimin-reduction.md", "library/laws/acow3-avoidability-index-bounds.md"]
evidence = ["research/construction-discovery/acow3-universal-avoider-morphisms/LOG.md", "research/construction-discovery/acow3-universal-avoider-morphisms/avoider.py", "research/construction-discovery/acow3-universal-avoider-morphisms/encounter.c", "research/construction-discovery/acow3-universal-avoider-morphisms/runs/c1.txt", "research/construction-discovery/acow3-universal-avoider-morphisms/runs/c2_encounters.tsv"]
+++

# The universal avoider w(k): Toeplitz structure and what w(1) avoids

Printed-edition locators are unknown; manuscript pages are the manuscript's running heads. The construction, the decoding of Lemma 3.2.6 and the source's proof outline of Corollary 3.2.9 are recorded in `library/constructions/universal-pattern-avoider.md`; this record adds to it and does not repeat it. Free sets, reduction and AG(p) are in `library/constructions/zimin-reduction.md`.

## Pages 104-105: transport of free sets (source-stated)

Lemma 3.2.3: if f(q) is a factor of p for a non-erasing f and F is free for p, the variables of q mapped into F^+ form a free set F' of q, and deleting the two sets commutes with f (the adjacency graph of q maps into that of p through first and last letters of images). Lemma 3.2.4 iterates this along a reduction of p. Lemma 3.2.5: if deleting a set V of variables, not necessarily free, gives q, and some r with r reducing to q is divided by p through a morphism sending exactly V into the deleted letters, then p reduces to q (a length comparison forces equality). These are Zimin's Lemmas 4, 6, 7 and 8 (Notes, p. 118). They are what Lemma 3.2.7 uses to turn a non-free deletion into a reduction.

## Toeplitz description (independently proved)

Position n of w(k) carries the letter type n mod 2 and an index I_k(n) in Z/2k, with

- I_k(2t) = t mod 2k, and
- I_k(2kq + 2s + 1) = I_k(q) + s mod 2k for 0 <= s < k.

*Proof.* The image of the letter at position q occupies positions 2kq..2kq + 2k - 1. Its a-letters are a_s or a_{k+s}, according as w(k)_q is an a or a b, that is as q is even or odd, and both equal a_{(kq+s) mod 2k}; its b-letters are b_{i+s}, where i is the index of w(k)_q, whatever its type. ∎

So w(k) is a letter-to-letter image of a 2k-automatic sequence over Z/2k whose even terms count and whose odd terms copy the sequence itself with a shift: a generalised paperfolding (Toeplitz) scheme. For k = 1 the recursion reads I_1(2t) = t mod 2, I_1(2q + 1) = I_1(q); with g(n) = I_1(n - 1) this is g(2m) = g(m), g(2t + 1) = t mod 2, the regular paperfolding sequence. **w(1) is the regular paperfolding sequence f(n+1) with each term tagged by the parity of its position** (checked on 16383 terms; proof by the two recursions). Corollary 3.2.9 at k = 1 is then the statement that this tagged 4-letter word is square-free; the companion record checks a^2..a^7 on its 4096 prefix, and the census below agrees.

## Lemma 3.2.6, second check (computational evidence)

Independently of the companion record's prefix check, the set of length-2 factors of w(k) was computed exactly as the closure of the factors of phi_k(a_0) under taking length-2 factors of phi_k(xy). For k = 1..6 it has exactly 8k^2 elements, each with one position mod 4k; the four printed rules decode every occurrence in a prefix of length 4k * 256; and for every letter the 2k recognising words end in 2k distinct letters (the property Lemma 3.2.7 needs). The two checks agree.

## What w(1) avoids (computational evidence)

Census over all normal-form patterns with at most 3 variables and length at most 7 (550) and all locked 4-variable patterns of length at most 8 (424), on the prefix of w(1) of length 4096 (or 1024 where the 4096 search exceeded its 20 s cap). An encounter is found by exact search and verified; it is a certificate for the infinite word. An absence holds for the prefix only; absences are also inferred from an absent divisor at the same prefix. `runs/c2_encounters.tsv`:

- All 17 reducible patterns are encountered.
- Of the 957 irreducible ones, 943 are absent from the prefix (881 at 4096, 62 at 1024), 13 are undecided (all four-variable, locked, length 8), and **one is encountered: abcbabc**.
- **Problem 3.2.2:** no pattern among the 753 locked ones (329 with at most 3 variables, 424 with 4) is encountered. This extends the companion record's 329-pattern check to four variables and to the longer prefix.
- **abcbabc** is irreducible: its free sets are {a}, {b}, {c} and {a, c}, giving abaab, abab, abbab and aaa, all irreducible. It is not locked: AG has the two components {a^L, c^L, b^R} and {b^L, a^R, c^R}. It occurs in w(1) at position 4, with h(a) = a_0, h(b) = b_1 and h(c) = a_1 b_0 a_0 b_0 a_1 (the factor a_0 b_1 a_1 b_0 a_0 b_0 a_1 b_1 a_0 b_1 a_1 b_0 a_0 b_0 a_1). So the 2k - 1 bound of Corollary 3.2.9 cannot be dropped at k = 1, even for patterns w(1) nearly always avoids. The class that w(1) avoids lies strictly between the avoidable 1-variable patterns and all irreducible patterns, and contains every locked pattern tested.
- w(2) on the same 3-variable family: every reducible pattern is encountered and none of the 533 irreducible ones (525 absent at 4096, 8 at 1024). This agrees with the companion record (prefix 256 complete, 1024 partial) and extends it to 4096.

## Not established here

The converse half of Theorem 3.2.1 is source-stated in both records; no step of Lemmas 3.2.3-3.2.8 was re-proved. Problem 3.2.2 is finite evidence, not a proof. The exact class of patterns w(1) avoids is open. Nothing here has a second reader.
