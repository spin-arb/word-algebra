+++
id = "law.appcw6-spectrum-recoverability"
kind = "law"
notation = "spec_l(s): multiset of length-l factors of s (the l-spectrum); t = l-1; the de Bruijn multigraph of s: vertices the t-factors, one edge per l-factor occurrence; rotation: first and last t-factors equal; three-way repeat: a t-factor occurring at least 3 times; interleaved pair: t-factors x != y with occurrences x..y..x..y; Y_{i,j}: leftmost (t)-repeat indicator; p_q = sum_a mu(a)^q"
standing = "source-stated (appcw ch. 6, sec. 6.7.2: characterisation attributed in the chapter, Example 6.7.1, P_l approximation, E(Y_alpha), Theorem 6.7.2); independently-proved (the Catalan proportion; the corrected self-overlap repeat probability); computational-evidence (exhaustive spectrum classes, research/word-structures/appcw6-statistics-on-words/runs/r6.txt and r6b.txt); candidate erratum (E(Y_alpha) for i != 0, render-checked)"
statement = "A word is not uniquely recoverable from its l-spectrum iff some rotation, some exchange of two loops at a three-way-repeated (l-1)-factor, or some exchange of the two x-to-y segments of an interleaved pair produces a different word. The bare presence of the three structures is necessary for non-uniqueness but not sufficient (aaab, abab for l = 2 are uniquely recoverable). Among the (2k-1)!! pairings of k repeat pairs in uniformly random order, the proportion with no interleaved pair is exactly C_k/(2k-1)!! = 2^k/(k+1)!. In M0, a self-overlapping leftmost repeat at lag d <= t with t + d = qd + r has probability p_{q+1}^r p_q^{d-r} when anchored at the start, and (p_q - p_{q+1}) p_{q+1}^r p_q^{d-r-1} otherwise; the source prints (p_q - p_{q+1})^r p_q^{d-r} for the latter, which fails in every case tested."
hypotheses = ["finite words over a finite alphabet; spectra with multiplicities (the source's simplification: multiplicities known)", "probability statements: letters i.i.d. (model M0)", "the characterisation was checked exhaustively only for binary n <= 14 (literal test) / 13 (refined test), ternary n <= 9 / 8, l = 2, 3, 4"]
sources = [
  "appcw; appcw-ms; manuscript pp. 312-313; ch. 6, sec. 6.7.2; l-spectrum, de Bruijn graph characterisation, the three structures (rotation, transposition with a three-way repeat, transposition with two interleaved pairs)",
  "appcw; appcw-ms; manuscript pp. 313-314; ch. 6, sec. 6.7.2; Example 6.7.1 (acacactcac and acactcacac); Catalan argument and P_l approximately e^{-lambda} sum (2 lambda)^k/(k!(k+1)!)",
  "appcw; appcw-ms; manuscript pp. 314-315; ch. 6, sec. 6.7.2; Y_{i,j}, E(Y_alpha) for non-self-overlapping and self-overlapping alpha (formula read on a 130 dpi render), lambda*, Theorem 6.7.2 (Chen-Stein process bound, pointer only)",
  "appcw; appcw-ms; manuscript p. 327; ch. 6, Notes (characterisation due to Pevzner 1989; the three-structure statement conjectured by Ukkonen 1992 and proved by Pevzner 1995; SBH treatment and Theorem 6.7.2 from Arratia et al. 1996; improvement by Shamir and Tsur 2001)",
]
dependencies = ["library/constructions/appcw6-clumps-and-principal-periods.md"]
evidence = ["research/word-structures/appcw6-statistics-on-words/LOG.md", "research/word-structures/appcw6-statistics-on-words/r6_sbh.py", "research/word-structures/appcw6-statistics-on-words/r6b_transforms.py", "research/word-structures/appcw6-statistics-on-words/runs/r6.txt", "research/word-structures/appcw6-statistics-on-words/runs/r6b.txt"]
+++

# Recovering a word from its l-spectrum

Manuscript pages of `appcw-ms`; printed locators unknown.

## Setting (source-stated, paraphrased)

The l-spectrum of s is the multiset of its length-l factors. Reading s as a walk in the de Bruijn multigraph on its (l−1)-factors (an edge for each l-factor occurrence), the words with the same spectrum are exactly the Eulerian walks of that multigraph with the same start; s is uniquely recoverable iff that walk is unique. The source states that three structures prevent unique recoverability: a **rotation** (s starts and ends with the same (l−1)-factor, so the walk is a circuit), a **three-way repeat** (two loops at one vertex can be traversed in either order), and an **interleaved pair** of repeats x…y…x…y (two routes from x to y). Example 6.7.1 (p. 313): acacactcac and acactcacac have the same 4-spectrum {acac², caca, cact, actc, ctca, tcac}; reproduced exactly (runs/r6.txt).

## Necessary, not sufficient, as a literal test

Exhaustive comparison with brute-force spectrum classes (all binary words, n ≤ 14; all ternary, n ≤ 9; l = 2, 3, 4; runs/r6.txt):

- **No word is non-unique without one of the three structures.** The direction "non-unique ⇒ a structure is present" held in every case.
- **The converse fails.** Many uniquely recoverable words contain a structure: for l = 2, aaab (three-way repeat of a: both loops are the same edge aa) and abab (interleaved a, b: both a→b routes are the single edge ab); for every l, aᵐ (a rotation that returns the same word). In each case the transformation the structure licenses reproduces s.

**Refined statement (computational evidence, runs/r6b.txt).** Define the three single transformations explicitly — re-rooting the circuit at another occurrence of the first (l−1)-factor; exchanging the two consecutive loops between three occurrences of one (l−1)-factor; exchanging the first and third segments of x→y→x→y between interleaved occurrences — and say s is *movable* if one of them yields a word ≠ s. Over all binary words n ≤ 13 and ternary n ≤ 8, l = 2, 3, 4 (78 590 words): every transformation preserved the spectrum, and s is non-unique **iff** s is movable, with no disagreement. This is the form in which the characterisation should be used; it is consistent with the source's description of the three structures as the mechanisms, and corrects only the reading of "presence of a structure" as sufficient. A proof for all n is not attempted here. The Notes (p. 327) attribute the three-structure theorem to Ukkonen's 1992 conjecture and Pevzner's 1995 proof; neither paper is pinned in this repository, so whether their statement is the transformation form above is unknown here.

## The Catalan proportion (independently proved)

The source (p. 314) says that with k repeat pairs placed in uniformly random order, the "number of interleaved pairs" is approximately 2^k/(k+1)!. What the subsequent formula uses is the **probability that none of the k pairs interleave**, and that is exact for a uniformly random pairing: the pairings of 2k ordered positions number (2k−1)!! = (2k)!/(2^k k!), the non-crossing ones number the Catalan number C_k = (2k)!/(k!(k+1)!), and the ratio is 2^k/(k+1)!. Enumerated for k ≤ 7: 1, 2/3, 1/3, 2/15, 2/45, 4/315, 1/315, equal to 2^k/(k+1)! in every case (runs/r6.txt). With k ~ Poisson(λ), this gives the source's P_l ≈ e^{−λ} Σ_k (2λ)^k/(k!(k+1)!); the approximation lies only in the Poisson and uniform-ordering steps, and in neglecting rotations and three-way repeats.

## Leftmost repeat probabilities and a candidate erratum

Y_{i,j} (p. 314) marks a repeat X_{i+1..i+t} = X_{j+1..j+t} that cannot be extended to the left (X_i ≠ X_j), with a separate convention when the repeat starts at the beginning. For lag d = j − i ≤ t the repeat overlaps itself: the positions i+1, …, j+t split into d residue classes mod d, the repeat forces each class to be constant, and t + d = qd + r gives r classes of size q+1 and d−r of size q. For i.i.d. letters, with p_q the probability that q letters coincide:

- start-anchored: p_{q+1}^r p_q^{d−r}, as printed (p. 315). Verified exactly for t ≤ 5, all d ≤ t, binary (1/3,2/3) and ternary (1/2,1/3,1/6).
- otherwise: the left-maximality condition X_i ≠ X_j lengthens exactly **one** residue class by one element (the class of j, of size q since r < d), turning its factor p_q into p_q − p_{q+1}. The probability is (p_q − p_{q+1}) p_{q+1}^r p_q^{d−r−1}. This agrees with exact enumeration in all 30 cases; the printed (p_q − p_{q+1})^r p_q^{d−r} (read on a 130 dpi render of p. 315) disagrees in all 30, and for r = 0 it reduces to the start-anchored value, which cannot be right since the extra condition has positive probability of failing. Recorded as a candidate erratum against the manuscript; the printed edition was not consulted.

The Chen–Stein process bound (Theorem 6.7.2, b(n,t) ~ 16λ²t/n uniform, n μ_max^t non-uniform) is a source-stated pointer; not checked.
