```toml
id = "critical-factorisation-theorem"
kind = "law"
notation = "p = p(w); π(w, i) = π_2(w, i); P(w) = max_i π(w, i); C(w) = {i : π(w, i) = P(w)} ⊆ {1, …, n − 1}"
standing = "source-stated (acow-ms p. 252, Theorem 8.2.5; appcw-ms p. 422, Theorem 8.7.1 in a weaker window form); independently re-proved below; computational evidence: exhaustive binary n ≤ 16, ternary n ≤ 10, quaternary n ≤ 8"
statement = "For every word w with |w| ≥ 2: (a) P(w) = p(w), so some cut 1 ≤ i < |w| has π(w, i) = p(w); (b) every run of max(1, p(w) − 1) consecutive cuts in {1, …, |w| − 1} contains a critical cut; (c) the bound p(w) − 1 in (b) cannot be lowered to p(w) − 2 for any p ≥ 3 (witness a^m b a^m b a^m, m ≥ 2)."
hypotheses = ["|w| ≥ 2 (no cut exists otherwise)"]
sources = ["acow, acow-ms p. 252–253 (Proposition 8.2.4, Theorem 8.2.5 and proof), p. 253 (Corollary 8.2.6), p. 254 (sharpness), p. 273 (history: Schützenberger 1976, Césari–Vincent 1978, Duval 1979/1982/1998; proof from Duval–Mignosi–Restivo 2001)", "appcw, appcw-ms p. 422 (Theorem 8.7.1)"]
dependencies = ["library/constructions/critical-factorisation/local-period.md", "library/constructions/critical-factorisation/maximal-suffix-cut.md", "research/factorisation-and-periodicity/critical-factorisation/witness.py"]
```

# Critical Factorisation Theorem

A cut whose local period equals the global period is *critical*. The theorem converts one local observation into global information: at a critical cut, the shortest square straddling the cut, overhangs included, already has the full period of the word as its root length. This is what makes it useful in two-way string matching and in arguments that propagate periods.

**Part (a), existence.** This part is proved non-inductively in [maximal-suffix-cut.md](maximal-suffix-cut.md), which exhibits an explicit critical cut. Unary words are immediate: every local period is 1 = p.

**Part (b), window (independently expressed; same induction scheme as acow-ms p. 252).** The induction is on P = P(w). Throughout, π(w, i) ≤ p for every cut, by the bound in [local-period.md](local-period.md).

- **Base, P = 1.** Every π(w, i) = 1, so a_i = a_{i+1} for all i. Then w is unary, p = 1 = P, and every cut is critical.
- **Step, P = k > 1.** Suppose the claim holds for all words of smaller P. Let j be a critical cut and let j + 1, …, j + l be non-critical cuts, with j + l ≤ n − 1. Put u = a_{j+1}⋯a_{j+l+1}, so |u| = l + 1 ≥ 2.
  1. A central square of w at cut j + t, for 1 ≤ t ≤ l, restricts to a central square of u at cut t. Restricting to a subword only removes agreement constraints, so π(u, t) ≤ π(w, j + t) < k. Hence P(u) < k, and by induction p(u) = P(u) < k.
  2. Let x be the root of the minimal central square at j, so |x| = k. It is unbordered (local-period.md), so p(x) = k.
  3. The word x is prefix-comparable with a_{j+1}⋯a_n, and hence with its prefix u. If x were a prefix of u, then k = p(x) ≤ p(u) < k. So u is a proper prefix of x, and l + 1 < k.

  The mirror argument handles non-critical cuts j − l, …, j − 1 to the left of a critical j, with u = a_{j−l}⋯a_j. A maximal run of non-critical cuts is bounded on at least one side by a critical cut, because C(w) ≠ ∅. Every such run therefore has length at most k − 2, so every k − 1 consecutive cuts meet C(w).
- **Closing the induction: P = p.** For any i with i + P ≤ n, the P cuts i, …, i + P − 1 meet C(w) at some j. The minimal central square at j has root length P and covers the positions j − P + 1, …, j + P, which include i and i + P. So a_i = a_{i+P}, and P is a period of w. Therefore P ≥ p, and with P ≤ p this gives P = p. Replacing P by p in the run bound gives (b). When p = 1, max(1, p − 1) = 1 and every cut is critical.

**Part (c), sharpness (source-stated, acow-ms p. 254; checked).** The word a^m b a^m b a^m has period p = m + 1 and critical cuts exactly {m, m + 1, 2m + 1, 2m + 2}. The m − 1 = p − 2 cuts m + 2, …, 2m are non-critical. This was computed for m = 1..8. For m ≥ 2 the run is non-empty, so run length p − 2 does not force a critical cut. In the exhaustive range, runs of exactly p − 2 non-critical cuts occur for 3 176 binary, 1 452 ternary and 1 224 quaternary words with p ≥ 3; longer runs never occur. Problem 8.2.4 (acow-ms p. 270) asks for further tight words and points to central words.

**Corollary (acow-ms p. 253, Corollary 8.2.6; derived here from (b)).** If p > 1, then Z(w) = min C(w) < p and S(w) = max C(w) > n − p:
- When p ≤ n − 1, the p − 1 cuts 1, …, p − 1 contain a critical cut. When p = n, all cuts are at most n − 1 < p.
- The cuts n − p + 1, …, n − 1 are handled symmetrically.

Equivalently, the minimal square at the least critical cut overhangs the left end, and the one at the greatest critical cut overhangs the right end.

**Order 2 is tight (source-stated, acow-ms p. 253, Example 8.2.8; checked m = 2..8).** For v = b a^{m−1} b a^m b, p(v) = 2m + 1 and C_2(v) = {m + 1}. At order ρ = 2m/(m + 1) < 2, the maximal central local period is m + 1 < p(v). So (a) fails for every order below 2 once m is large.

**Variant statements and discrepancies (observed).**
- appcw-ms p. 422 states the window as "any p(w) consecutive positions", which is weaker than (b).
- appcw-ms p. 422 also says "for each word w". It does not say whether the end cuts are positions, and for |w| ≤ 1 there is no interior cut.
- acow-ms p. 251 notes that its critical points (π_ρ = P_ρ) differ from the literature's (π_2 = p). For ρ = 2 they coincide by (a).

**What is not shown.** No linear-time computation is verified here. appcw-ms §8.7 (pp. 421–425) gives one, and that is unchecked in this repository. Nothing here addresses left repetitions or the φ² analogue (acow-ms §8.2.2), or Duval's conjecture (Problem 8.2.13, acow-ms p. 271).
