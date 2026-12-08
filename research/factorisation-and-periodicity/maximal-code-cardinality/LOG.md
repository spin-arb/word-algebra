# Investigation log: cardinality of finite maximal codes that are neither prefix nor suffix

Investigation `factorisation-and-periodicity--maximal-code-cardinality` (mechanism `kraft-parity-neither-prefix-suffix`). Append-only. Opened 2026-12-08 by a scheduled take-one preferring factorisation and periodicity (run 20261208T133013Z-98ca0d). Draws on research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger and library/laws/bounded-delay-maximal-code-prefix.md at master c0c494a1 (provenance only). Their open item: "whether every four-element finite maximal code is prefix or suffix (observed for binary word length ≤ 4 and ternary ≤ 3, unproved)".

## Question (frozen at claim time)

Which cardinalities admit a finite maximal code that is neither prefix nor suffix over k letters? Prove the four-element case for every alphabet, determine the least such cardinality for small k, and test whether the small ones are positively factorising.

## Definitions and imported facts

- A = alphabet, k = |A| ≥ 2. X ⊆ A⁺ finite. Maximal: not strictly contained in a code over A. Complete: every word is a factor of a word of X*. π_k(X) = Σ_{x∈X} k^{−|x|} (Kraft sum).
- Source-stated (acow-ms ch. 6, proof of Theorem 6.4.1 part 1, pp. 195-196, as already recorded in law:bounded-delay-maximal-code-prefix): a finite maximal code is complete.
- Positive factorisation: finite sets P, S ⊆ A* with X − 1 = P(A − 1)S as noncommutative polynomials with integer coefficients (A denotes the sum of the letters). This is the shape of Schützenberger's factorisation conjecture; no source text for that conjecture is read here, so any statement about its literature status is a pointer, and the computation is self-contained.

## Frozen rules (before any code was written)

R1 (proof obligations, written below before computation): (a) finite code ⇒ π_k(X) ≤ 1; (b) finite complete X ⇒ π_k(X) ≥ 1; (c) a finite code with π_k(X) = 1 is maximal. Hence for finite codes: maximal ⇔ π_k(X) = 1. (d) π_k(X) = 1 ⇒ |X| ≡ 1 (mod k − 1). (e) π_k(X) = 1 with n = |X| ⇒ every word has length ≤ (n − 1)/(k − 1).

R2 (enumeration, new code maxcodes.py, not importing earlier codes.py/schutz.py): for each (k, n) in the frozen domain below, list every length multiset with Σ k^{−l} = 1 and n parts, then every set of words with those lengths that passes an independent Sardinas–Patterson code test, up to permutation of letters (canonical representative = lexicographically least image under letter permutations). Classify each code as prefix, suffix, bifix, neither. Domain: k = 2, n ≤ 7; k = 3, n ≤ 9; k = 4, n ≤ 10, then n = 13 if within budget. Cross-check: on binary n ≤ 5 a brute-force enumeration over all n-subsets of words of length ≤ n − 1 must agree with the Kraft-driven enumeration (count of codes with π = 1, per class).

R3 (factorisation): for every neither-code found, search finite sets P ∋ ε with |P| dividing (n − 1)/(k − 1), P among the proper prefixes of words of X; S is then forced by left division (S = Q′S − (X − 1) solved length by length with Q = P(A − 1) = −1 + Q′) and accepted only if it is a finite set (0/1 coefficients, zero beyond length max|X|). Report every code for which none is found as "not found in this restricted domain", never as non-factorising.

R4: any failure of a proved statement in R1 on the computed data refutes the write-up and stops reporting. Budget: 60 CPU minutes total; any single run capped at 15 minutes, a capped run reports nothing.

## Proofs of R1 (written before computation)

(a) McMillan. Let L = max |x|. For m ≥ 1, π(X)^m = Σ_{(x_1,…,x_m) ∈ X^m} k^{−|x_1⋯x_m|}. Because X is a code, the map (x_1,…,x_m) ↦ x_1⋯x_m is injective, so at most k^j tuples give a word of length j, and j ≤ mL. Hence π(X)^m ≤ mL for every m, and π(X) ≤ 1.

(b) Let X be finite and complete, L = max |x|, c_j the number of words of length j in X*. If π(X) < 1 then Σ_j c_j k^{−j} = 1/(1 − π(X)) < ∞ (unique factorisation is not even needed: c_j is at most the number of factorisations, whose generating series is 1/(1 − Σ t^{|x|})), so c_j k^{−j} → 0. Completeness gives every w ∈ A^N a factor occurrence in some word of X*: either w is a factor of one word of X (at most |X|L² words, bounded) or w = s y p with s a proper suffix and p a proper prefix of words of X (at most (|X|L)² choices of the pair) and y ∈ X* of length between N − 2L and N. So k^N ≤ |X|L² + (|X|L)² Σ_{j=N−2L}^{N} c_j, and dividing by k^N the right side tends to 0. Contradiction; so π(X) ≥ 1.

(c) If X is a finite code with π(X) = 1 and X ∪ {w} is a code for some w ∉ X, then π(X ∪ {w}) > 1, contradicting (a). So X is maximal. With the source-stated "finite maximal ⇒ complete" and (a), (b): a finite code is maximal iff π(X) = 1.

(d) If Σ_i k^{−l_i} = 1 with n terms and L = max l_i, then Σ_i k^{L − l_i} = k^L. Every power of k is ≡ 1 (mod k − 1), so n ≡ 1 (mod k − 1).

(e) Lengths with Σ k^{−l_i} = 1 are the leaf depths of a complete prefix code (Kraft's construction: assign the shortest lengths first to lexicographically least available nodes; equality leaves no free node), i.e. of a full k-ary tree with n leaves, which has (n − 1)/(k − 1) internal nodes. The ancestors of a deepest leaf are L distinct internal nodes, so L ≤ (n − 1)/(k − 1).

**Theorem (four elements).** Every four-element finite maximal code is prefix or suffix, over any alphabet.
Proof. By (c), (d): 4 ≡ 1 (mod k − 1), so k ∈ {2, 4}. If k = 4, (e) gives L ≤ 1, so X = A, which is prefix. If k = 2, (e) gives L ≤ 3, and the length multisets with four parts and Σ 2^{−l} = 1 are {2,2,2,2} (X = A², prefix) and {1,2,3,3}. The latter is a finite list of candidate sets (2·4·C(8,2) = 224 before code-testing); it is settled by the exhaustive check in maxcodes.py (R2) and the explicit list in its output. ∎ (The finite case analysis is computational exhaustion, not a hand argument.)

## Order of work (honest provenance)

1. maxcodes.py (first saved as enum.py, renamed because the name shadowed the standard library) was run for binary n ≤ 5 and checked against brute.py (brute.out): identical counts per class. Then binary n ≤ 7 (binary.out), binary 8-10 (binary8-10.out, n = 10 took 2.5 minutes), ternary n ≤ 9 (ternary.out), quaternary n ≤ 10 (quaternary.out) and 13 (quaternary13.out). Binary n = 11 was not run: by the observed growth (about 7× per step) it would exceed the 15-minute cap.
2. **The pattern below was read off binary.out after it ran**, not predicted: binary n = 6 had no neither-code. Its explanation (Theorem C) and the construction (Theorem B) were then written, and only then were ternary, quaternary, binary 8-10, compose.py and factor.py run. Those later runs are the confirmation; binary n ≤ 7 is exploratory for the pattern (it remains exhaustive evidence for the counts).

## Results

Write m = (n − 1)/(k − 1), the number of internal nodes of the Kraft tree of X (an integer by R1(d)).

| k | n | m | maximal codes up to letter permutation | prefix | suffix | bifix | neither |
|---|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 1 | 0 | 0 | 1 | 0 |
| 2 | 3 | 2 | 2 | 1 | 1 | 0 | 0 |
| 2 | 4 | 3 | 5 | 2 | 2 | 1 | 0 |
| 2 | 5 | 4 | 19 | 7 | 7 | 0 | 5 |
| 2 | 6 | 5 | 44 | 22 | 22 | 0 | 0 |
| 2 | 7 | 6 | 168 | 66 | 66 | 0 | 36 |
| 2 | 8 | 7 | 433 | 216 | 216 | 1 | 0 |
| 2 | 9 | 8 | 1 609 | 714 | 714 | 1 | 180 |
| 2 | 10 | 9 | 4 961 | 2 438 | 2 438 | 0 | 85 |
| 3 | 3, 5, 7, 9 | 1, 2, 3, 4 | 1, 2, 6, 26 | 0, 1, 3, 10 | 0, 1, 3, 10 | 1, 0, 0, 1 | 0, 0, 0, 5 |
| 4 | 4, 7, 10, 13 | 1, 2, 3, 4 | 1, 2, 6, 27 | 0, 1, 3, 11 | 0, 1, 3, 11 | 1, 0, 0, 0 | 0, 0, 0, 5 |

("prefix" and "suffix" columns exclude bifix.) In every row, neither-codes occur exactly when m is composite. The four-element theorem's finite case (k = 2, lengths {1,2,3,3}) is the k=2 n=4 block of binary.out: four codes up to letter swap, two prefix, two suffix, listed in full.

**Theorem A (m = 2, every k).** A finite maximal code with n = 2k − 1 elements is prefix or suffix.
Proof. By R1(e) and Kraft, the lengths are k − 1 ones and k twos, so X contains all letters but one, say a. Some a^N with N ≥ 3 is a factor of a word of X* (completeness), and only words in a⁺ can lie strictly inside it, so aa ∈ X. The other k − 1 words of length 2 are not in ((A∖a) ∪ {aa})*, so each is ac or ca with c ≠ a. If X held ac and da (c, d ≠ a), then dac = d·ac = da·c. So all k − 1 are of the form ac, and X = (A∖a) ∪ aA is prefix, or all are ca, and X is suffix. ∎ (m = 1 forces X = A.)

**Theorem B (every composite m, every k).** If m = rs with r, s ≥ 2, there is a finite maximal code over k letters with n = 1 + m(k − 1) that is neither prefix nor suffix.
Construction. Fix a ∈ A. Y = {a^i c : 0 ≤ i < r, c ≠ a} ∪ {a^r} is a prefix code with Kraft sum (1 − 1/k)(1 + … + k^{−(r−1)}) + k^{−r} = 1, so maximal, with |Y| = r(k − 1) + 1 ≥ 3. Let B be an alphabet in bijection β with Y, z = β^{−1}(a^r), and Z = {c z^j : c ∈ B∖z, 0 ≤ j < s} ∪ {z^s}, a suffix code over B. X = β(Z) = {y (a^r)^j : y ∈ Y∖{a^r}, j < s} ∪ {a^{rs}}.
- X is a code: a factorisation over X maps to one over Z after decoding over the code Y (composition of codes).
- Kraft: with ν(b) = k^{−|β(b)|}, a probability on B because π(Y) = 1, π_k(X) = (1 − ν_z)(1 + ν_z + … + ν_z^{s−1}) + ν_z^s = 1. By R1(c), X is maximal.
- |X| = (|Y| − 1)s + 1 = 1 + rs(k − 1).
- Not prefix: for c ≠ a, c and c·a^r are in X. Not suffix: c and a c are in X (r ≥ 2, both are in Y∖{a^r} with j = 0). ∎
compose.py confirms code-ness, Kraft sum 1, class and size for k = 2..4, r, s = 2..4 (27 cases, compose.out, zero failures).

**Theorem C (prime m, conditional).** If X is positively factorising, X − 1 = P(A − 1)S with P, S having nonnegative integer coefficients, and m is prime (or 1), then X is prefix or suffix.
Proof. The constant term gives (P,1)(S,1) = 1, so both are 1. Setting every letter to 1 gives n − 1 = P(1)(k − 1)S(1), so P(1)S(1) = m. If m is prime, P(1) = 1 or S(1) = 1; since the constant term already contributes 1, P = 1 or S = 1. If S = 1, X = 1 + PA − P with 0/1 coefficients forces P∖{ε} ⊆ PA, so P is prefix-closed, and a word of P has coefficient ≤ 0 in X, so X ∩ P = ∅. If x, y ∈ X with x a proper prefix of y = p b (p ∈ P, b a letter), then x is a prefix of p, so x ∈ P, a contradiction. So X is prefix; P = 1 gives suffix by symmetry. ∎
So the existence of a neither-code with prime m would refute Schützenberger's factorisation conjecture; the pattern "neither-codes exist iff m is composite" is Theorem B plus that conjecture. The "only if" half is proved unconditionally here for m ≤ 2 and holds on every enumerated row.

R3 (factor.out): every one of the 316 neither-codes enumerated (binary n ≤ 10, ternary n ≤ 9, quaternary n ≤ 13) has a positive factorisation with |P|, |S| ≥ 2 found in the restricted domain; none is "not found". The smallest: {a, ab, bba, bbab, bbbb} = {ε, bb}(A − 1){ε, b} + 1.

## Not established

- The "only if" half for prime m ≥ 3 without the factorisation conjecture (m = 3 holds for k ≤ 4 and m = 5, 7 for k = 2 computationally only).
- Literature status. De Felice, "Some conjectures on codes", arXiv:1611.04580v1 (fetched 2026-12-08, read only by text search) discusses factorising codes, a^p ∈ X with p prime, and Ω(n) ≤ 2 for subsets of a*ba*, which is a different hypothesis; no statement about m was found there. Whether Theorems A-C are known is unknown; novelty is not claimed.

R4: no failure of any R1 statement in any run. Total CPU about 4 minutes.
