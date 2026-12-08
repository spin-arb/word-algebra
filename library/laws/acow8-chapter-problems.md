+++
id = "law.acow8-chapter-problems"
kind = "law"
notation = "w = a_1...a_n; p(w) least period; point i (1 <= i < n) between a_i and a_{i+1}; rho_2(w, i) central local period of order 2 (least |x| with (x, x) matching w at i, letters outside w free); Z_2(w) least critical point; for infinite words R(n) recurrence function, l_{phi^2} left local period of order phi^2, L_{phi^2} its supremum; phi = (1+sqrt5)/2, psi = (1-sqrt5)/2; G_0 = 1, G_1 = 2, G_{i+1} = G_i + G_{i-1}"
standing = "source-stated (the Problems, acow ch. 8, manuscript pp. 269-272); independently-proved (the repairs of Problems 8.1.4 (given the Berstel-Boasson form) and 8.2.2, the reduction for Problem 8.3.7, the inequality for Problem 8.3.9 given the closed form, L >= P2 for Problem 8.3.5); computational-evidence (exhaustive checks Q0-Q14, research/factorisation-and-periodicity/acow8-chapter-problems/); computer-assisted proof (Problem 8.3.7, |u| <= 4, exact graph computation); four printed defects; no second reader"
statement = "Of the Problems of Lothaire II ch. 8 not executed before: 8.1.2, 8.1.3, 8.1.5 (tight), 8.2.1, 8.2.3 (position read inside v), 8.2.7 and 8.3.2 hold on exhaustive checks. 8.1.4 is false as printed (aaa, aba) and holds exactly when n >= 2 max(p, q). 8.2.2 is false with < and true with <=. 8.3.5 has its inequality reversed: L_{phi^2} = P1 >= P2. 8.3.7 is decided exactly: square suffixes with |u| <= 4 force eventual periodicity (period <= 4) over every alphabet; with |u| <= 5 the binary word aababaaba followed by any sequence over {ababaaba, baaba} is a counterexample family. 8.3.9 as printed is refuted by the Fibonacci word, whose recurrence quotients stay below 2 + phi and tend to it."
hypotheses = ["finite or infinite words over a finite alphabet", "central and left repetitions with the chapter's matching convention (free letters outside a finite or one-sided word; none for two-sided words)", "ranges of each check as stated below"]
sources = [
  "acow; acow-ms; manuscript p. 269; ch. 8, Problems 8.1.2 (graph G on {1..p+q}), 8.1.3 (graph proof of Fine and Wilf for coprime periods), 8.1.4 (two words agreeing off one position), 8.1.5 (uv and vu common prefix)",
  "acow; acow-ms; manuscript p. 270; Problems 8.1.7 (Theorem 1.3.13 via Fine and Wilf), 8.2.1, 8.2.2, 8.2.3, 8.2.7 (read on the page image)",
  "acow; acow-ms; manuscript pp. 271-272; Problems 8.3.2, 8.3.5, 8.3.6, 8.3.7, 8.3.8, 8.3.9 (read on the page image)",
  "acow; acow-ms; manuscript pp. 272-273; Notes: attributions for these Problems",
  "acow; acow-ms; manuscript pp. 249-252, 267; definitions (pointed word, matching, central repetition, internal and external, rho_alpha, P_alpha, critical point; l_alpha and L_alpha on two-sided words), Proposition 8.2.4, Theorem 8.3.17",
  "acow; acow-ms; ch. 1, Theorem 1.3.13 (PostScript page 29)",
  "printed-edition locators: unknown",
]
dependencies = ["library/laws/fine-wilf.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/structures/central-local-periods-of-infinite-words.md", "library/laws/infinite-word-local-period-characterisations.md", "library/laws/acow8-left-local-period-theorem.md", "library/laws/acow8-golden-ratio-and-prefix-squares.md"]
evidence = ["research/factorisation-and-periodicity/acow8-chapter-problems/LOG.md", "research/factorisation-and-periodicity/acow8-chapter-problems/findings.tsv", "research/factorisation-and-periodicity/acow8-chapter-problems/finite.out", "research/factorisation-and-periodicity/acow8-chapter-problems/infinite.out", "research/factorisation-and-periodicity/acow8-chapter-problems/q3_repair.out", "research/factorisation-and-periodicity/acow8-chapter-problems/q7_repair.out", "research/factorisation-and-periodicity/acow8-chapter-problems/q12_extra.out", "research/factorisation-and-periodicity/acow8-chapter-problems/q13_fib.out"]
+++

# The remaining Problems of the periodicity chapter: four defects and an exact square-suffix threshold

Manuscript pages of `acow-ms`; printed locators unknown. Problem statements are paraphrased. "Checked" means agreement with exact computation over the stated family (computational evidence, not proof); binary words have the first letter fixed (renaming preserves every quantity). Definitions follow [central local periods](../structures/central-local-periods-of-infinite-words.md) and the [critical factorisation theorem](../constructions/critical-factorisation/critical-factorisation-theorem.md).

## Why this matters

The chapter's Problems are where its local-to-global arguments are meant to be reused: one-hole periodicity, the unbordered-square lemma, square suffixes and recurrence. Four of them fail as printed, and each repair says something exact about where the threshold sits. Problem 8.3.7 becomes a finite computation once one sees that its hypothesis is a sliding-window condition.

## Problems 8.1.2-8.1.3: the Fine-Wilf graph (holds)

For coprime p ≠ q, the graph on {1, …, p+q} joining i and j when |i − j| ∈ {p, q} is a single cycle, and deleting any vertex leaves it connected. A word of length p + q − 1 with periods p and q identifies letters along the edges of G minus vertex p + q, which is connected, so it is constant: the coprime case of Fine and Wilf ([fine-wilf](fine-wilf.md)).

- Checked (Q1, Q2): all 550 coprime pairs with p + q ≤ 60; brute force over binary words of length p + q − 1 ≤ 15. Boundary: p = q = 1 gives one edge on two vertices, not a cycle; the Problem needs p ≠ q.

## Problem 8.1.4: one position of disagreement (false as printed; repaired)

**As printed.** v of period p and w of period q, p ≠ q, p + q ≤ n, agree except possibly at one position t. Then both have period gcd(p, q), and v = w.

**Counterexample (Q3).** n = 3, p = 1, q = 2: v = aaa and w = aba. Generally v = a^n and w = a^n with one b at a position t with n − q < t ≤ q (so t has no partner at distance q) give a failure whenever p + q ≤ n ≤ 2q − 1.

**Repair.** Let p < q. (R1, the Berstel-Boasson one-hole form, cited by the Notes and not read here) Some word z of period gcd(p, q) agrees with v and w off t. Then:

1. v = z, so v has period gcd(p, q): since p < n/2 the position t has a partner t ± p inside w, and v_t = v_{t±p} = z_{t±p} = z_t.
2. The printed conclusion v = w holds for every such pair if and only if n ≥ 2q. If n ≥ 2q, t has a partner t ± q, and w_t = w_{t±q} = z_{t±q} = z_t. If n ≤ 2q − 1 the family above fails.

Standing: R1 is computational evidence here (no failure in 38 144 instances, binary n ≤ 16, ternary n ≤ 10); 1 and 2 are proved from R1. The largest failing n is exactly 2q − 1 for every p < q in range (`q3_repair.out`).

## Problem 8.1.5: uv and vu (holds, tight)

uv and vu share a prefix of length |u| + |v| − gcd(|u|, |v|) if and only if uv = vu. The length is optimal for every (|u|, |v|) checked: some non-commuting pair shares a prefix of length one less.

- Checked (Q4): binary |u| + |v| ≤ 16, ternary ≤ 10; tightness for all 120 binary length pairs.

## Problem 8.1.7: Theorem 1.3.13 (evidence only)

For x = w u^ω with binary |w| ≤ 5 and |u| ≤ 5, the factor complexity is bounded by |w| + |u| and stops growing at some n ≤ |w| + |u|. The Fibonacci word has complexity n + 1 for n ≤ 60. The Fine-and-Wilf proof that the Problem asks for is not written here.

## Problem 8.2.1: critical points and external repetitions (holds)

If j is critical of order α and i ≠ j is not, the minimal central repetition at i is not left external when i > j and not right external when i < j.

- Checked (Q6): every binary word of length ≤ 14 and ternary ≤ 9, α ∈ {6/5, 3/2, 2, 5/2, 3}, 2 177 790 instances. The variant with the sides swapped fails at aaba, so the printed sides are correct.

## Problem 8.2.2: the gap in central local periods (false with <; true with ≤)

**As printed.** For a factor u = a_i…a_j with 1 ≤ i < j < n: ρ_2(w, j) < p(u) or ρ_2(w, j) ≥ |u| + 1.

**Counterexample (Q7).** w = aaa, i = 1, j = 2: u = aa, p(u) = 1 = ρ_2(w, 2).

**Repair (proved).** ρ_2(w, j) ≤ p(u) or ρ_2(w, j) ≥ |u| + 1. Proof: let x² be the minimal central square at j, |x| = ρ_2(w, j). If p(u) < |x| ≤ |u|, then x is the suffix of length |x| of a_1…a_j, hence a suffix of u, so it has period p(u) < |x| and a nonempty border of length |x| − p(u). That contradicts Proposition 8.2.4 (x is unbordered). Both alternatives are attained (ρ_2 = p(u) 203 703 times, ρ_2 = |u| + 1 42 345 times in range), so neither can be tightened.

- Checked: 1 341 300 instances, no failure of the repair.

## Problem 8.2.3: non-extendable factors (holds, position inside v)

If v = a_h…a_k (1 < h) has p(v) ≥ 2 and a_{h−1}v has a larger period, then ρ_2(w, h − 1 + Z_2(v)) > p(v): the central local period of w at the point that is v's least critical point exceeds p(v). Read literally as point Z_2(v) of w, it fails (w = aab, v = ab), so the translated reading is the meaning.

- Checked (Q8): 609 622 instances, binary length ≤ 14, ternary ≤ 9.

## Problem 8.2.7: squares in the Fibonacci word (holds in range)

Every square uu that is a factor of the Fibonacci word has |u| a Fibonacci number and u a conjugate of the finite Fibonacci word of that length.

- Checked (Q9): in a prefix of length 17 711, 2 582 distinct squares with |u| ≤ 1000; the half-lengths that occur are exactly 1, 2, 3, 5, …, 987. The Notes credit a solution to Séébold 1985 (not read).

## Problem 8.3.2: local periods along a sparse sequence (holds)

For x eventually periodic with period p, and points m(i) with m(i+1) < 2m(i) and ρ_2(x, m(i)) = m(i+1) − m(i), the steps are eventually p. Beyond the preperiod ρ_2 depends only on the cut's residue mod p, so the steps follow the map r ↦ r + ρ_2(r) mod p, and the claim is that every cycle of this map uses only residues with ρ_2 = p. ρ_2 is not eventually constant (for (aab)^ω it takes the values 1, 3, 3), so the claim is not a restatement of Theorem 8.3.12.

- Checked (Q10): every primitive root, binary length ≤ 12 and ternary ≤ 7 (5 091 roots); the reduction from w u^ω to u^ω had no mismatch (binary |w| ≤ 4, |u| ≤ 5).

## Problem 8.3.5: two-sided words with bounded left local periods (inequality reversed)

**As printed.** For two-sided x, if L_{φ²}(x) is finite then x is eventually periodic to the left (period P1) and to the right (period P2), P1 = L_{φ²}(x) ≤ P2, and P1 = P2 implies x periodic.

**Counterexample (Q11).** x = ^ω(aab) · a^ω: P1 = 3, P2 = 1, and every position has a left repetition of order φ² with L_{φ²}(x) = 3 > P2.

**What holds.** L_{φ²}(x) ≥ P2 always (proved): for a one-sided suffix y of x that is periodic with period P2, every left repetition of x at a point of y is one of y (y has free letters on the left, x has none), so l_{φ²}(y, j) ≤ l_{φ²}(x, j), and Theorem 8.3.17 gives P2 ≤ L_{φ²}(y) ≤ L_{φ²}(x). So the printed "≤ P2" would force P1 = P2 every time. In every checked case with L finite, L_{φ²}(x) = P1 = max(P1, P2), and P1 = P2 implied periodicity: read "P1 = L_{φ²}(x) ≥ P2".

**Reading of L.** The source notes that l_{φ²} can be undefined on a two-sided word. If L is the supremum over defined positions only, P1 = P2 does not force periodicity (^ω a · b^ω has L = 1). The Problem needs L to be infinite whenever some position has no left repetition.

- Checked: all 7 502 words ^ω u · w · v^ω with u, v primitive binary of length ≤ 4 and |w| ≤ 4; 135 have a left repetition at every position.

## Problem 8.3.6: begin without (1 + φ)-powers (evidence only)

For the Fibonacci and Thue-Morse words, w′ = w already works: no prefix of length ≤ 2000 has order ≥ 1 + φ (maxima 2.6148 and 5/3). The general statement is credited to Holton and Zamboni 2000 (not read).

## Problem 8.3.7: square suffixes of half-length at most 4 (decided exactly)

**Construction.** Fix c. An infinite word whose prefixes, from some point on, all end with a square uu with 1 ≤ |u| ≤ c is the label of an infinite path, after a finite prefix, in the graph whose vertices are words of length 2c − 1 and whose edges append a letter a when the resulting 2c-letter word ends with such a square. Conversely every such path label has the property. The labels of infinite paths are all eventually periodic if and only if every strongly connected component is a single simple cycle. (A path that eventually stays in a cycle component is eventually periodic. A vertex with two out-edges inside its component gives two distinct cycles through it, and the Fibonacci sequence of choices between them gives a path, hence a label, that is not eventually periodic.)

**Alphabet reduction (proved).** If the prefix ending at position m > N ends with uu, |u| ≤ c, then x_m = x_{m−|u|}. So every letter after position N − c is one of the at most c letters of x_{N−c+1}…x_N, and the suffix from N − c + 1 is such a path over at most c letters. Graphs over k ≤ c letters therefore cover every alphabet.

**Result (exact computation).** For c ≤ 4 and every k ≤ c every component is a simple cycle (c = 4, k = 4: 16 384 vertices, 90 components). So **every word satisfying the hypothesis with |u| ≤ 4 is eventually periodic, over any alphabet, and its eventual period is at most 4.** The possible roots, up to rotation and renaming, are a; ab; aab, abc; aaab, aabb, aabc, abac, abcd. For c = 5 the binary graph already has two non-cycle components of 12 vertices. From the vertex aababaaba both X = ababaaba and Y = baaba return to it, so aababaaba followed by any infinite sequence over {X, Y} satisfies the hypothesis with |u| ≤ 5. With a non-eventually-periodic choice sequence, such as the Fibonacci one, the result is not eventually periodic. This is the example the Problem asks for, and it shows that the counterexamples form a set of positive entropy.

- Checked: the Fibonacci-choice word's first 6 000 letters directly (every prefix of length ≥ 10 ends with a square of half-length ≤ 5; no period ≤ 1000 on the second half). c = 6 with k ≤ 3 also has non-cycle components; c = 6, k = 4 was not run and is implied by c = 5. The Notes credit a solution to Karhumäki, Lepistö and Plandowski 1998 (not read).

## Problem 8.3.8: the second-occurrence constant (pointer)

The Notes credit the answer to Cassaigne 1997, which is not read here. Its value is unknown in this record.

## Problem 8.3.9: the recurrence quotient (false as printed; Fibonacci)

**As printed.** If w is recurrent and R(n)/n < 2 + φ for all but finitely many n, then w is periodic.

**Counterexample.** The Fibonacci word is recurrent and not periodic. In range, R(n) = n + G_{i+2} − 1 for G_i ≤ n < G_{i+1}. Given this closed form, R(n) < (2 + φ)n for every n: R(n)/n ≤ 1 + (G_{i+2} − 1)/G_i, and G_{i+2} − φ²G_i = ψ^{i+2} (Binet, with G_i = F_{i+2}), so G_{i+2} − 1 < φ²G_i and R(n)/n < 1 + φ² = 2 + φ. The quotients at n = G_i increase to 2 + φ from below (3.6000 at 55, 3.6170 at 987). The constant 2 + φ is therefore approached but never reached. A statement with lim sup R(n)/n < 2 + φ is not refuted by this example, and it is not tested here (unknown).

- Checked (Q13): the closed form for every n ≤ 300 and at G_i − 1, G_i, G_i + 1 up to 988, with R computed on a 300 000-letter prefix. Thue-Morse, Tribonacci and the Sturmian word of slope √2 − 1 reach R(n)/n ≥ 2 + φ for many n ≤ 100. Standing: the counterexample is computational evidence for n ≤ 988 and proved for all n *given* the closed form, which is not proved here.

## Gaps

No second reader. R1 for Problem 8.1.4 and the Fibonacci closed form are evidenced, not proved, here. The papers named in the Notes were not read. Printed-edition page numbers are unknown.
