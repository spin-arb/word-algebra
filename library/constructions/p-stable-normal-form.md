+++
id = "construction.p-stable-normal-form"
kind = "construction"
notation = "p: a primitive word, m = |p|; w: a word over the constant alphabet A; an occurrence of p at position s means w[s, s+m) = p; a chain is a set of occurrences s, s+m, ..., s+(e-1)m; a maximal p-run is a chain with e >= 2 that cannot be extended at either end by an occurrence of p at the same phase; per(w): least period; exp(w): exponent of periodicity, max{e : w = r q^e t, q nonempty}"
standing = "source-stated (definition of the p-stable normal form, Proposition 12.1.6 uniqueness, Proposition 12.1.3, Lemma 12.1.4, Example 12.1.5); independently-proved (existence by the maximal-run construction, the characterisation minimal = reduced, the count 2^(l_1+...+l_k) of admissible sequences, the height criterion for domino towers); computational-evidence (exhaustive brute force over every binary word of length at most 14 with every primitive p of length at most 4, and every ternary word of length at most 9 with five choices of p; all checks pass)"
statement = "For p primitive and any word w, call (u_0, l_1, u_1, ..., l_k, u_k) admissible if w = u_0 p^{l_1} u_1 ... p^{l_k} u_k with l_i >= 0, k = 0 iff p^2 is not a factor of w, and for k >= 1 the blocks satisfy u_0 in A*p, u_k in pA*, middle u_i in A*p ∩ pA*, none containing p^2. The p-stable normal form is the admissible sequence of least k (source definition; uniqueness is Proposition 12.1.6). It exists and is computed from the maximal p-runs: k is the number of maximal p-runs, the run p^{e_j} contributes l_j = e_j - 2, and u_j stretches from the start of the last p of run j to the end of the first p of run j+1. An admissible sequence is the normal form iff no middle block equals p; every other admissible sequence comes from the normal form by promoting some inner copies of p to separators, so there are exactly 2^(l_1 + ... + l_k) admissible sequences. Minimality of k is therefore essential: for p^3 both (p, 1, p) and (p, 0, p, 0, p) are admissible."
hypotheses = ["p primitive (nonempty, not a proper power); without primitivity uniqueness fails: for p = aa, w = aaaaa has the two shortest admissible sequences (aa, 0, aaa) and (aaa, 0, aa) (runs/nonprimitive.txt)", "w is any finite word over A, possibly empty; for k = 0 the sequence is (w)", "the exponents l_i are allowed to be 0, as in the source"]
sources = [
  "acow; acow-ms; manuscript p. 345; ch. 12, sec. 12.1.3; Proposition 12.1.2 (conjugate words xy = zx); proofs referred to Lothaire (1983) sec. 1.3",
  "acow; acow-ms; manuscript p. 346; ch. 12, sec. 12.1.3; Proposition 12.1.3 (p primitive and p^2 = xpy imply x or y empty, not both)",
  "acow; acow-ms; manuscript pp. 347-348; ch. 12, sec. 12.1.4; domino towers, exponent of periodicity exp(w), Lemma 12.1.4",
  "acow; acow-ms; manuscript p. 348; ch. 12, sec. 12.1.5; definition of the p-stable normal form, conditions (i)-(iii), Example 12.1.5 (p = aba), Proposition 12.1.6 with proof",
  "acow; acow-ms; manuscript p. 350 onward; ch. 12, sec. 12.2; Theorem 12.2.1 (context only: the bound on the exponent of periodicity that uses this normal form; not re-proved here)",
]
dependencies = []
evidence = ["research/equations-and-constraints/acow12-p-stable-normal-form/LOG.md", "research/equations-and-constraints/acow12-p-stable-normal-form/psnf.py", "research/equations-and-constraints/acow12-p-stable-normal-form/runs/main.txt", "research/equations-and-constraints/acow12-p-stable-normal-form/runs/sanity.txt", "research/equations-and-constraints/acow12-p-stable-normal-form/runs/nonprimitive.txt"]
+++

# The p-stable normal form and maximal p-runs

Printed-edition locators are unknown. Manuscript pages are the `acow-ms` running-head numbers (chapter 12 begins on manuscript p. 342, PostScript page 352).

## Where it is used

Makanin's algorithm in Lothaire II.12 rests on a bound for the *exponent of periodicity* of a minimal solution of a word equation (Theorem 12.2.1). The bound is obtained by writing the solution, for each primitive p, in a canonical form that isolates the long powers of p as integer exponents l_i. Those exponents then satisfy a linear system, and the bound comes from linear algebra. The canonical form is the p-stable normal form. It is used whenever a word must be cut into "stable" pieces whose shape does not change when the exponents of p are varied. That reuse is why it is recorded here as a construction in its own right.

## The source definition (paraphrased, manuscript p. 348)

Fix a primitive word p. The p-stable normal form of w is a sequence (u_0, l_1, u_1, …, l_k, u_k) with k as small as possible, satisfying

1. w = u_0 p^{l_1} u_1 ⋯ p^{l_k} u_k with every l_i ≥ 0;
2. k = 0 exactly when p² is not a factor of w;
3. when k ≥ 1, u_0 ∈ A*p, the middle blocks u_1, …, u_{k−1} lie in A*p ∩ pA*, u_k ∈ pA*, and no block contains p² as a factor.

Call any sequence satisfying 1–3, whatever its k, *admissible*. Call it *reduced* when no middle block equals p. Proposition 12.1.6 states that the shortest admissible sequence is unique. The source proves this by induction on k with Proposition 12.1.3. The step that strips the first block uses u_1 ≠ p, which holds because the sequence is shortest (see the merging remark below). Existence is not stated as a separate item.

When k ≥ 1, condition 2 holds automatically: u_0 ends with p and u_1 begins with p, so u_0 p^{l_1} u_1 contains p².

## Synchronisation (source-stated, Proposition 12.1.3)

If p is primitive and p² = xpy, then x = ε or y = ε, and not both. Equivalently, if p² occurs at t and p occurs at r with t ≤ r ≤ t + m, then r = t or r = t + m. This is the only property of primitivity used below.

## Maximal runs (independently proved)

**Lemma A (every p² sits in a run at its phase).** An occurrence of p² at t lies in the maximal p-run obtained by extending the chain t, t + m by same-phase occurrences in both directions, with t at a chain position.

**Lemma B (runs are separated).** Let R = (s, e) and R′ = (s′, e′) be distinct maximal p-runs with s < s′. Then s′ > s + (e − 1)m. In words, the next run begins strictly after the start of the last p of R. Consequently s′ + m > s + em, and the two runs overlap in fewer than m letters.

*Proof.* Suppose s′ ≤ s + (e − 1)m. If s′ ≡ s (mod m), then s′ is a chain position of R other than s, so s′ − m is an occurrence and R′ is not maximal at its left end. Otherwise choose i with s + im < s′ < s + (i + 1)m. Then i ≤ e − 2, so p² occurs at s + im and p occurs at s′ strictly inside its window, contradicting synchronisation. ∎

**Construction (existence).** Let R_1 = (s_1, e_1), …, R_k = (s_k, e_k) be the maximal p-runs of w ordered by start. If k = 0, output (w). Otherwise output

- u_0 = w[0, s_1 + m), up to the end of the first p of R_1;
- l_j = e_j − 2;
- u_j = w[s_j + (e_j − 1)m, s_{j+1} + m) for 1 ≤ j < k, from the start of the last p of R_j to the end of the first p of R_{j+1};
- u_k = w[s_k + (e_k − 1)m, |w|).

By Lemma B each middle u_j is well defined, begins and ends with p, and has length (s_{j+1} − s_j − (e_j − 1)m) + m > m, so u_j ≠ p. Each block is p²-free. If p² occurred at t inside u_j, Lemma A puts it in some run R_i at a phase with t + 2m ≤ s_i + e_i m. For i = j this forces t ≤ s_j + (e_j − 2)m, which lies before u_j starts. For i < j, R_i ends before s_{i+1} + m ≤ s_j + m by Lemma B, which is before u_j starts. For i = j + 1 it forces t ≤ s_{j+1} − m. For i > j + 1, R_i starts after s_{j+1} + m, which is after u_j ends. The same cases cover u_0 and u_k. The pieces concatenate to w, because p^{e_j − 2} fills exactly [s_j + m, s_j + (e_j − 1)m). So the construction is admissible and reduced. It runs in time linear in |w| once the occurrences of p are known.

## Every admissible sequence refines the runs (independently proved)

Take an admissible sequence with k ≥ 1. Let a_i be the start of the last p of u_{i−1}. The *extended chain* C_i is the last p of u_{i−1}, followed by p^{l_i}, followed by the first p of u_i. It is a chain of l_i + 2 occurrences starting at a_i.

1. *Each C_i lies in exactly one maximal run* (Lemma A applied to its first two occurrences).
2. *Each maximal run R contains some C_i, and its first chain starts at the start of R.* Let t = s be the start of R, so p² occurs at t. Let b_i be the start of u_i. Choose the largest i with b_i ≤ t. If i = k, then p² lies inside u_k, which is impossible. So b_{i+1} > t, and because u_i contains no p², the end of u_i is before t + 2m. Then some occurrence r of the chain C_{i+1} satisfies t ≤ r < t + m, and synchronisation gives r = t. So t is a chain position of C_{i+1}. Since chain positions are at least a_{i+1} and C_{i+1} ⊆ R, a_{i+1} = t. By reversal symmetry (reversing w and p swaps A*p with pA*), the last chain in R ends at the end of R.
3. *Two consecutive chains C_i, C_{i+1} lie in the same run iff u_i = p.* If u_i = p, the chains share that occurrence and concatenate. Conversely, if both lie in R, then u_i is a same-phase stretch of R from b_i to its end. Its length is a multiple of m, at least m. If it were 2m or more, p² would occur at b_i inside u_i. So u_i = p.

4. *The chains of one run are consecutive.* The starts a_i increase with i. A chain inside R = (s, e) starts in [s, s + (e − 2)m]. If C_{i+1} lies in a run R′ ≠ R that starts after R, then Lemma B gives a_{i+1} ≥ s′ > s + (e − 1)m, so no later chain returns to R. If R′ started before R, Lemma B would give a_{i+1} ≤ s′ + (e′ − 2)m < s ≤ a_i, which is impossible.

Hence the chains are grouped run by run, consecutively. A run p^e split into g consecutive chains glued at g − 1 separators u = p satisfies Σ(l + 2) − (g − 1) = e. Therefore:

- **k ≥ number of runs**, with equality iff every run holds one chain, iff the sequence is reduced. The shortest admissible sequence is the reduced one, and it is the run construction. This gives existence and uniqueness (Proposition 12.1.6) together. It also shows that the normal form is exactly the admissible sequence with no middle block equal to p.
- **Merging remark.** A middle block u_i = p can always be removed: u_{i−1} p^{l_i} p p^{l_{i+1}} u_{i+1} = u_{i−1} p^{l_i + l_{i+1} + 1} u_{i+1}. That is why a shortest sequence never has u_i = p.
- **Count.** A run of exponent e is cut by choosing which of its e − 2 inner copies of p become separators. Every subset works, so there are 2^{e−2} ways, and w has exactly 2^{l_1 + ⋯ + l_k} admissible sequences, with the l_j taken from the normal form.

Without the minimality of k, uniqueness fails at once: p³ has the two admissible sequences (p, 1, p) and (p, 0, p, 0, p), and p⁴ has four.

## Example 12.1.5, read through the runs

For p = aba and w = ab(aba)⁵ba(aba)⁴ba (length 33), the source gives the normal form (ababa, 3, ababa, 3, ababa). As printed the word shows powers 5 and 4, but both maximal runs have exponent 5. The run p⁵ starts at position 2, and a second run p⁵ starts at position 16, because the last a of the first run followed by ba is another aba. So both exponents are 5 − 2 = 3. The computation confirms that the printed form is the unique shortest admissible sequence, and that w has 2⁶ = 64 admissible sequences.

## Domino towers (source Lemma 12.1.4, with a criterion proved here)

A domino tower of height h ≥ 2 on nonempty w consists of words x_1, …, x_{h−1} and nonempty y_i, z_{i+1} with w = x_i y_i = z_{i+1} x_i and |z_2 ⋯ z_h| ≤ |w|. Each x_i is a proper border, possibly empty, so |z_{i+1}| = |w| − |x_i| is a period of w. Repetitions are allowed. **Criterion:** a tower of height h exists iff (h − 1)·per(w) ≤ |w|. For the forward direction, every period is at least per(w). For the converse, take every x_i equal to the border of length |w| − per(w). Since w begins with (w[0, per(w)))^{⌊|w|/per(w)⌋}, exp(w) ≥ ⌊|w|/per(w)⌋ ≥ h − 1, which is Lemma 12.1.4. The source proves the lemma with Proposition 12.1.2 applied to the shortest z_i. The inequality can be strict: abbba has period 4, so its tallest tower has height 2, yet its exponent of periodicity is 3.

## Evidence

`psnf.py` enumerates admissible sequences directly from conditions 1–3, by brute force and independently of the run construction. It then checks the hypotheses frozen in the investigation log:

- H1: the minimal admissible sequence is unique;
- H2: it equals the run construction;
- H3: minimal iff reduced;
- H4: the count is 2^{Σ l};
- H5: the tower criterion and Lemma 12.1.4, over all binary words of length at most 12;
- H6: Example 12.1.5;
- H7: Proposition 12.1.3, over primitive words up to length 8 (binary) and 5 (ternary).

It covers 720,874 binary (word, p) pairs with every primitive p of length at most 4, and 147,620 ternary pairs. Everything passes (`runs/main.txt`). The smallest non-minimal admissible sequences are listed in `runs/sanity.txt`. Finite checks are computational evidence. The proofs above are written here and have not been read by a second reader.

## Not established here

Theorem 12.2.1 (the exponent-of-periodicity bound of sec. 12.2, with the estimates for e(d) that follow it) and its use of the normal form in the linear system are source-stated context only. The rest of the chapter is not recorded here: boundary equations, convex chains and the transformation rules. The quadratic-system procedure of sec. 12.1.2 and the reductions of Propositions 12.1.7–12.1.11 (inequalities and systems to one equation) are also not recorded here.
