+++
id = "law.sturmian-bispecial-thresholds"
kind = "law"
notation = "x a one-sided Sturmian word (aperiodic, complexity n + 1) over {a, b}; c_alpha the characteristic word of slope alpha, the limit of s_{-1} = b, s_0 = a, s_k = s_{k-1}^{d_k} s_{k-2}; B(x) the lengths of bispecial factors of x (0 included), listed b_0 < b_1 < ...; E(x) = {b_i : b_{i+2} = b_{i+1} + b_i + 2} and e_1 < e_2 < ... its elements; G_n(x) the factor (Rauzy) graph; rho_2(x, j) the least period of a central square at the cut after x_j, internal or left external, as in library/structures/central-local-periods-of-infinite-words.md; R(n) the recurrence function; phi = (1 + sqrt 5)/2"
standing = "independently-proved here: L1 (circuit update at a bispecial factor), L2 (returns of a bispecial factor, so Fine-Wilf extremality of every bispecial factor), L3 (return lengths are bispecial lengths plus 2), L4 (external cut lemma and rho_2 - 2 in B for every Sturmian word), the 2 + phi consequence given the closed form of R. Computational evidence only: T1 on c_alpha (external cuts exactly at E), E + 2 = standard-word lengths, the closed form of R(n) in terms of E. Refuted by a witness: the converse of L2 (Fine-Wilf extremal factors need not be bispecial). Seven slopes; research/explore/sturmian-bispecial-thresholds/final.out. No second reader."
statement = "Three Fibonacci thresholds become laws about bispecial lengths for every Sturmian word, but not about all bispecial lengths alike. (T2) Every bispecial factor w has exactly two return lengths p < q, they are coprime periods of w and p + q = |w| + 2, so every bispecial factor is Fine-Wilf extremal; each of p, q is 1 or |w'| + 2 for a shorter bispecial w'. The converse fails: aabaa is a Fine-Wilf extremal factor of the Fibonacci word and not bispecial. (T1) In every Sturmian word, the minimal central square at a cut is external iff the cut has no internal central square, and then rho_2 is the first return of the prefix, which is |w| + 2 for a bispecial w. On c_alpha the external cuts are observed to be exactly the subset E of bispecial lengths with rho_2 = j + 2; on the Fibonacci word E = B, which is why Prop 8.3.2 sees every F_n - 2. (T3) R(n) - n is observed to jump exactly at n = e + 2, e in E, with R(n) = n + e_k + e_{k+1} + 3 for e_k + 2 <= n < e_{k+1} + 2. Given that form, R(n) < (2 + phi) n for all large n iff the directive sequence is eventually 1; otherwise R(n)/n >= 4 infinitely often."
hypotheses = ["x Sturmian, one-sided; binary alphabet", "the empty word counts as bispecial", "T1 on c_alpha and the closed form in T3 are evidence on the seven slopes and ranges stated, not proved", "a general one-sided Sturmian word is represented by shifts of c_alpha: any finite window of any Sturmian word of slope alpha is a factor of c_alpha, and a test at cut j reads a finite window"]
sources = [
  "acow; acow-ms; manuscript pp. 53-56; ch. 2, Prop 2.1.23 (left special factors of a Sturmian word of slope alpha are the prefixes of c_alpha), as recorded in library/laws/sturmian-characterisations.md",
  "acow; acow-ms; manuscript pp. 60-62; ch. 2, Corollary 2.2.9 and Theorem 2.2.11 (central words are the palindrome prefixes of characteristic words and exactly the words with coprime periods k, l and length k + l - 2), as recorded in library/constructions/central-words.md and library/constructions/standard-sturmian-words.md",
  "acow; acow-ms; manuscript pp. 259-260; ch. 8, Proposition 8.3.2 (Fibonacci word: minimal central square external exactly at F_n - 2, period F_n), as recorded in library/laws/infinite-word-local-period-characterisations.md",
  "acow; acow-ms; manuscript pp. 271-272; ch. 8, Problem 8.3.9 (recurrence quotient below 2 + phi), as recorded in library/laws/acow8-chapter-problems.md",
  "cow ch. 1, Fine and Wilf, extremal length p + q - 2, as recorded in library/laws/fine-wilf.md",
  "The closed form R(n) = n - 1 + |s_k| + |s_{k+1}| on |s_k| <= n < |s_{k+1}| is the Morse-Hedlund formula as recalled; it is not located in the pinned sources here and is used only as computational evidence",
]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-561b16.md", "library/laws/sturmian-characterisations.md", "library/constructions/central-words.md", "library/constructions/standard-sturmian-words.md", "library/laws/fine-wilf.md", "library/structures/central-local-periods-of-infinite-words.md", "library/laws/infinite-word-local-period-characterisations.md", "library/laws/acow8-chapter-problems.md"]
evidence = ["research/explore/sturmian-bispecial-thresholds/LOG.md", "research/explore/sturmian-bispecial-thresholds/sbt.py", "research/explore/sturmian-bispecial-thresholds/t1.py", "research/explore/sturmian-bispecial-thresholds/t1_300.out", "research/explore/sturmian-bispecial-thresholds/t23.py", "research/explore/sturmian-bispecial-thresholds/t23_200.out", "research/explore/sturmian-bispecial-thresholds/final.py", "research/explore/sturmian-bispecial-thresholds/final.out", "research/explore/sturmian-bispecial-thresholds/findings.tsv"]
+++

# Which bispecial lengths the Fibonacci thresholds measure

The [synthesis record](../derivations/2026-12-08-explore--synthesis-561b16.md) (R3) showed that acow Prop. 1.3.14 is sharp on a Sturmian word exactly one past a bispecial length. Three other records found Fibonacci thresholds: external minimal central squares at F_n − 2 (Prop 8.3.2), the Fine–Wilf extremal length p + q − 2, and recurrence quotients approaching 2 + φ (Problem 8.3.9). This record asks of each whether it is a statement about bispecial lengths in every Sturmian word.

All three are, but they split. The Fine–Wilf threshold belongs to **every** bispecial factor. The square and recurrence thresholds belong only to the subset **E** of bispecial lengths b_i with b_{i+2} = b_{i+1} + b_i + 2. On the Fibonacci word E is all of B, because its bispecial lengths F_k − 2 satisfy that recursion. So the Fibonacci word cannot tell the two families apart. On the slope [3, 3, 3, …], B = 0, 1, 2, 3, 7, 11, 15, 28, 41, … but E = 2, 11, 41, 140, 467, ….

## The circuit lemma (independently proved)

The proofs below use the factor graph G_n(x) as R3 sets it up: n + 1 vertices, n + 2 edges, one right-special vertex r, one left-special vertex l, two circuits through the shared path P from l to r, and the path of x uses every edge.

**L1 (circuit update).** Let w be bispecial, n = |w|. Then l = r = w, so P is the single vertex w and G_n(x) is two circuits I and R through w, of lengths ℓ_I and ℓ_R with ℓ_I + ℓ_R = n + 2. Exactly one of them, I, is never traversed twice in a row. Write the walk of x as a sequence over {I, R}. Then the next bispecial w⁺ has return lengths ℓ_R and ℓ_I + ℓ_R = |w| + 2, and |w⁺| = |w| + ℓ_R.

*Proof.* Counting the length-(n + 2) factors by their middle length-n factor gives n + 3 = n + e(w), where a non-special vertex has one two-sided extension and e(w) is the number of letter pairs (α, β) with αwβ a factor. So e(w) = 3. One of the four pairs (in-edge, out-edge) is missing. If it joined different circuits, the walk could never pass from one circuit to the other, but it uses both. So it joins a circuit to itself: that circuit I is never repeated. The word RR occurs, since otherwise the walk would be (IR)^ω and x periodic. The left-special factor of length n + 1 is w·e with e the out-edge of R, because e is the out-edge that both in-edges reach. Its occurrences are the starts of R-traversals, and consecutive starts are ℓ_R apart (RR) or ℓ_I + ℓ_R apart (RIR). Both gaps occur. Extending w·e on both sides as long as the extension is forced does not change its occurrences, and it ends at the next bispecial w⁺. Hence the returns of w⁺ are ℓ_R and ℓ_I + ℓ_R. Applying the graph count to w⁺ gives |w⁺| + 2 = ℓ_R + (ℓ_I + ℓ_R) = |w| + 2 + ℓ_R. ∎

**L2 (bispecial factors are Fine–Wilf extremal).** A bispecial w ≠ ε has exactly two return lengths p < q. They are coprime periods of w, and p + q = |w| + 2.

*Proof.* The returns are the circuit lengths ℓ_I, ℓ_R of L1, whose sum is |w| + 2. A return length t ≤ |w| is a period of w, because w occurs at two positions t apart. If one return is |w| + 1 the other is 1, and w is a power of one letter. If gcd(p, q) = d > 1, Fine and Wilf (p + q − d ≤ |w|) makes d a period of w. Every return word would then be a power of the length-d prefix of w, and x would be eventually periodic, which is impossible. ∎

L2 recovers, from the walk alone, the source's identification of bispecial factors with central words (Prop 2.1.23 with Thm 2.2.11). Fine–Wilf extremality therefore holds at **every** bispecial length of every Sturmian word, with the pair given by its two return times. For Fibonacci the pairs are consecutive Fibonacci numbers.

**The converse is false (counterexample).** aabaa is a factor of the Fibonacci word. It has the coprime periods 3 and 4, and 5 = 3 + 4 − 2. It is not bispecial, because the Fibonacci word has no bispecial factor of length 5. On every one of the seven slopes, for n ≤ 200, 18 to 23 extremal factors are not bispecial (`t23_200.out`). The reason is that being central is a property of a word, while being bispecial is a property of its position in the language. A central factor is bispecial iff it is left special, that is, iff it is a prefix of c_α.

**L3 (return lengths are bispecial lengths plus 2).** Every return length of every bispecial factor is 1, or it is |w′| + 2 for a strictly shorter bispecial w′.

*Proof.* By induction along the bispecial chain with L1. The empty word has returns 1 and 1. Each step keeps ℓ_R and adds |w| + 2. ∎

**The recursion that defines E.** By L1, the step from b_i to b_{i+1} keeps a return length k_i, and b_{i+1} − b_i = k_i. The next step keeps either k_i or the new length b_i + 2. So b_{i+2} = b_{i+1} + b_i + 2 holds exactly when the step after b_i keeps the new length b_i + 2, which means the circuit created at b_i is the repeated one. In the evidence, E + 2 is exactly the set of standard-word lengths |s_k|, k ≥ 1, up to 8000 on all seven slopes. The other bispecials, m|s_k| + |s_{k−1}| − 2 for m < d_{k+1}, are the intermediate ones.

## T1: external minimal squares (Prop 8.3.2)

**L4 (external cuts, every Sturmian word; independently proved).** Let L = x_0 ⋯ x_j. The minimal central square at j is external iff x has no internal central square at j. In that case ρ_2(x, j) = r(L), the first nonzero occurrence of L, and ρ_2(x, j) − 2 ∈ B(x).

*Proof.* By the window criterion, an external square of period t ≥ j + 2 exists iff L occurs at t. Every internal square has period ≤ j + 1. If L occurs at some t ≤ j + 1, x has period t on [0, j + t], which gives an internal square of period t. So when no internal square exists, r(L) ≥ j + 2 and the minimal square has period r(L). Extend x to a two-sided Sturmian word with the same language. The occurrences of L at 0 and at r(L) are then consecutive. Forced extension carries them to consecutive occurrences of the bispecial closure W of L, so r(L) is a return length of W. By L3, r(L) = |w′| + 2 for a bispecial w′ (r(L) ≥ 2 rules out 1). ∎

**On c_α (computational evidence).** On c_α the external cuts are exactly j ∈ E, and there ρ_2 = j + 2. This holds at every cut j < 600 on all seven slopes. A mutant that predicts external cuts at all of B is caught on the six slopes where E ≠ B. On Fibonacci, E = B = {F_n − 2}, which is Prop 8.3.2. On shifts of c_α (m = 1, …, 40, j < 600), the external ρ_2 − 2 also runs through intermediate bispecial lengths, as L4 allows. On [3, 3, 3, …] with m = 1, for example, there is an external square of period 3 = 1 + 2. Whether "external iff j ∈ E" can be proved from L1 is open here. The obstacle is excluding internal squares at the E cuts and producing one at the other cuts.

## T2: the Fine–Wilf length p + q − 2

T2 is settled by L2, its counterexample converse and L3. The extremal length p + q − 2 is, in every Sturmian word, the length of each bispecial factor, with (p, q) its return pair. The pairs run along the chain of L1. Each step replaces the pair (ℓ_I, ℓ_R) by (ℓ_R, ℓ_I + ℓ_R), the subtractive Euclidean algorithm run backwards. Unlike T1 and T3, this threshold does not single out E.

## T3: the recurrence quotient (Problem 8.3.9)

**Reduction (independently proved).** R(n) = n − 1 + max over length-n factors u of the largest return length of u. That return length equals q(W) for the bispecial closure W of u (forced extension preserves occurrences, then L2). This held for every factor checked (G3a, n ≤ 200).

**Closed form in terms of E (computational evidence).** For all n ≤ 250 on all seven slopes, R(n) = n + e_1 + 2 for n < e_1 + 2, and R(n) = n + e_k + e_{k+1} + 3 for e_k + 2 ≤ n < e_{k+1} + 2. This is the Morse–Hedlund form n − 1 + |s_k| + |s_{k+1}| as recalled, rewritten through E + 2 = {|s_k|}. R(n) − n jumps exactly at E + 2. A mutant that puts the jumps at all of B + 2 is caught wherever E ≠ B.

**The 2 + φ threshold (proved given the closed form).** On each interval R(n) − n is constant, so R(n)/n is largest at the left end n = |s_k|, where it equals 2 + (|s_{k+1}| − 1)/|s_k|.

- If d_{k+1} ≥ 2 for infinitely many k, then |s_{k+1}| ≥ 2|s_k| + 1, so R(n)/n ≥ 4 > 2 + φ infinitely often.
- If d_k = 1 from some point on, set x_k = |s_{k+1}| − φ|s_k|. Then x_k = ψ x_{k−1} with ψ = (1 − √5)/2, so x_k → 0 geometrically. Eventually |s_{k+1}| − 1 < φ|s_k|, hence R(n) < (2 + φ)n for every large n, while the left-end quotients tend to 2 + φ.

So Problem 8.3.9 as printed is refuted by **every** Sturmian word whose directive sequence ends in 1s, and by no other Sturmian word. The threshold is the limit of the ratios (e_{k+1} + 2)/(e_k + 2) of consecutive E-lengths. The [acow8-chapter-problems](acow8-chapter-problems.md) record's Fibonacci case is the instance with e_k = F_{k+1} − 2. Slope [2, 1, 1, …] gives a second refutation: its quotients at n = 3, 4, 7, 11, …, 199 stay below 2 + φ, and at n = 199 the quotient is 3.6131.

## What is not shown

- T1 on c_α ("external iff j ∈ E") and E + 2 = {|s_k|} are evidence, not proofs.
- The closed form of R(n) is evidence plus a recalled theorem, and the 2 + φ statement depends on it.
- Episturmian and Arnoux–Rauzy words are not considered.
- No second reader.
