+++
id = "law.binary-pattern-avoidability"
kind = "law"
notation = "E = {a, b} pattern variables (the source's alpha, beta); A_k a k-letter alphabet; h non-erasing morphism; p | q divisibility (q has a factor h(p), h into variables); p~ the mirror image; mu(p) the avoidability index; l_{nk} the least l such that every pattern of length >= l on n variables is k-avoidable"
standing = "source-stated (definition and monotonicity of mu, Lemmas 3.3.1, 3.3.2, Theorem 3.3.3, Problems 3.1.2, 3.3.1, 3.3.4); independently-proved (the Lemma 3.3.1 table, the finite reduction of Theorem 3.3.3 to Lemma 3.3.2, the R_n family and l_{n2} >= 3*2^(n-1), formula-to-pattern transfer, 3-unavoidability of the Problem 3.3.4 formula, 2-unavoidability of the Problem 3.1.2 formula: exhaustive finite computations are proofs of finite statements); computational-evidence (the six Lemma 3.3.2 avoiders on prefixes, their square sets and synchronisation lengths; a 2000-letter binary avoider of aabbcc); printed defect (Lemma 3.3.1 table, N for aab)"
statement = "A binary pattern has avoidability index infinity (exactly epsilon, a, b, ab, ba, aba, bab), 3 (exactly 22 patterns: aa, aab, aaba, abba, aabb, abab, aabaa, aabab, their mirror images and the exchange of a and b) or 2 (all others, every pattern of length >= 6 among them). The finite part is exact: every binary pattern of length 6, and every avoidable binary pattern of length <= 5 outside the 22, is divisible by one of aaa, ababa, ababba, aababb, abaab, aabba or a mirror image; the 22 are exactly the avoidable 2-unavoidable patterns of length <= 6. So Theorem 3.3.3 reduces to the 2-avoidability of those six patterns (Lemma 3.3.2), which rests on four morphic words."
hypotheses = ["patterns are words over variables, instances use non-erasing morphisms (not necessarily injective)", "k-unavoidable certified only by an exhaustive extension search that terminates", "avoidance by an infinite morphic word is checked on finite prefixes only"]
sources = [
  "acow; acow-ms; manuscript p. 108; ch. 3, sec. 3.3.1; avoidability index, 2 <= mu <= infinity, monotone under divisibility",
  "acow; acow-ms; manuscript p. 109; ch. 3, sec. 3.3.1-3.3.2; open status of mu(aabbcc); unary case; Lemma 3.3.1 with its table",
  "acow; acow-ms; manuscript p. 110; ch. 3, sec. 3.3.2; Lemma 3.3.2 and its four avoiding words; Theorem 3.3.3 (first category)",
  "acow; acow-ms; manuscript p. 111; ch. 3, sec. 3.3.2-3.3.4; Theorem 3.3.3 (index 3 and index 2 categories) and proof; definition of l_{nk}, l_22 = 6, l_2k = 4",
  "acow; acow-ms; manuscript pp. 101-102; ch. 3, sec. 3.1.3; Proposition 3.1.3 (p unavoidable on A implies p x p unavoidable on A), used here as source-stated",
  "acow; acow-ms; manuscript pp. 115-117; ch. 3, Problems 3.1.2, 3.3.1, 3.3.2, 3.3.4, 3.3.5",
  "acow; acow-ms; manuscript p. 118; ch. 3, Notes; attribution of the binary classification (Schmidt, Roth, Cassaigne, Vanicek)",
]
dependencies = ["library/constructions/zimin-reduction.md", "library/laws/reducible-pattern-length-bound.md", "library/laws/avoidability-index-bounds.md", "library/constructions/universal-pattern-avoider.md"]
evidence = ["research/word-structures/acow3-binary-patterns/LOG.md", "research/word-structures/acow3-binary-patterns/findings.tsv", "research/word-structures/acow3-binary-patterns/runs/"]
+++

# Binary patterns and the avoidability index

Printed-edition locators are unknown; manuscript pages are `acow-ms` running heads. The pattern variables α, β of the source are written a, b; alphabet letters are also written a, b, c where no confusion arises (the code keeps them apart). Unavoidability in general (Theorem 3.2.1, Zimin reduction) is in library/constructions/zimin-reduction.md.

## The index and its monotonicity (source-stated, p. 108)

p is *k-avoidable* when some infinite word over k letters has no factor h(p) for a non-erasing h. The *avoidability index* μ(p) is the least such k, and ∞ for unavoidable p. Since one letter cannot avoid anything, μ(p) ≥ 2. If p | q then every word encountering q encounters p, so μ(p) ≥ μ(q): divisibility is the transport along which avoidability moves upward and unavoidability downward. Unlike reducibility, μ has no known algorithm (p. 109).

## Why binary patterns have index 2, 3 or ∞ (source-stated argument, p. 109)

aa (a square) is 3-avoidable (a square-free ternary word, Prop. 3.1.1) and 2-unavoidable (every binary word of length 4 has a square). Every binary pattern divisible by aa is therefore 3-avoidable. A binary word with no square factor xx at all has length ≤ 3, and the words over {a, b} not divisible by aa are exactly ε, a, b, ab, ba, aba, bab, all unavoidable (Zimin reducible). Hence μ ∈ {2, 3, ∞}. The remaining work is separating 2 from 3.

## Theorem 3.3.3 (source-stated, pp. 110-111) and its finite skeleton (independently proved)

**Statement.** μ = ∞ for the 7 patterns above; μ = 3 for the 22 patterns aa, bb, aab, abb, baa, bba, aaba, aabb, abaa, abab, abba, baab, baba, babb, bbaa, bbab, aabaa, aabab, ababb, babaa, bbaba, bbabb; μ = 2 for every other binary pattern, including all of length ≥ 6.

**Structure of the proof.** Two halves, of different kinds:

1. *Finite half, exact here.* The classification itself was first checked by search in research/equations-and-constraints/zimin-avoidability/LOG.md (normal forms to length 7); this is a second, independent check that adds the divisibility reduction. Over all 127 words on {a, b} of length ≤ 6:
   - Zimin reduction singles out exactly the printed 7.
   - Exhaustive extension search (C implementation, cross-checked by a second Python implementation on Lemma 3.3.1) finds exactly 22 avoidable patterns that are 2-unavoidable, and they are exactly the printed 22.
   - The 22 are exactly the closure of the eight Lemma 3.3.1 patterns under reversal and exchange of a and b, and every one is divisible by aa (so μ = 3).
   - Every one of the 64 patterns of length 6, and every one of the 34 avoidable patterns of length ≤ 5 outside the 22, is divisible by a Lemma 3.3.2 pattern or its mirror image.
   Since every pattern of length > 6 has a factor of length 6 and divisibility is transitive, the theorem is equivalent to Lemma 3.3.2 plus these finite facts.
2. *Infinite half, source-stated.* Lemma 3.3.2: μ = 2 for aaa, ababa (Thue–Morse word, Prop. 3.1.1), ababba, aababb (u = ν^ω(a), ν: a ↦ aab, b ↦ bba), abaab (ψ(μ^ω(a)), μ: a ↦ abc, b ↦ ac, c ↦ b, ψ: a ↦ aaa, b ↦ bbb, c ↦ ababab) and aabba (χ(μ^ω(a)), χ: a ↦ aa, b ↦ aba, c ↦ abbb). The proofs are sketched in the source (case analysis modulo 3; synchronisation lemmas). Here, as computational evidence: none of the six patterns occurs in prefixes of 3000 (Thue–Morse, u) or 2000 (the two images) letters; u's squares have period divisible by 3 except aa, bb (prefix 1500, periods ≤ 300); the square roots in ψ(μ^ω(a)) are exactly a, b, aa, ab, ba, bb, baba as printed; the χ image has squares of unbounded period as printed (periods 1, 2, 3, 6, 9, ..., 48 seen). The synchronisation lengths are sharp on the prefixes checked: every factor of length 7-14 of ψ(μ^ω(a)) (resp. 5-12 of χ(μ^ω(a))) has a unique decomposition s·ψ(y)·p with d y e a factor of μ^ω(a), while one factor of length 6 (resp. 4) has none or two. The decomposition must allow y = ε; with y required nonempty, four length-7 factors have no decomposition.

**Consequences.** l_{1,2} = 3, l_{2,2} = 6, l_{2,3} = 4 (= l_{2,k} for k ≥ 3, since index 3 is the top value), recomputed from the classification and agreeing with p. 111.

## Lemma 3.3.1 table (p. 109): reproduced, with one printed defect

For each of aa, aab, aaba, abba, aabb, abab, aabaa, aabab, the binary avoiders form a finite set. Maximal lengths 3, 4, 9, 10, 11, 18, 18, 38 and the printed longest words all agree. The counts N (avoiders including ε) agree, 7, 91, 93, 147, 477, 1699, 26241, **except for aab: N = 15, not 13**. Hand check: aab is encountered exactly by words containing a square followed by a further letter. The avoiders are ε; a, b; aa, ab, ba, bb; aba, bab, abb, baa; abaa, abab, baba, babb. Every length-5 word fails, so there are 1 + 2 + 4 + 4 + 4 = 15.

## The family R_n and the lower bound for l_{n2} (Problem 3.3.1, independently proved)

Let R_1 = aa and R_{n+1} = R_n x_{n+1} R_n with x_{n+1} a new variable. Then |R_n| = 3·2^{n−1} − 1 (from |R_{n+1}| = 2|R_n| + 1). R_1 is 2-unavoidable (above), and Prop. 3.1.3 (p. 101: p unavoidable on A and x not in p imply p x p unavoidable on A) gives every R_n 2-unavoidable by induction. Since R_n is a 2-unavoidable pattern on n variables of length 3·2^{n−1} − 1, l_{n2} ≥ 3·2^{n−1}, as the Problem asks. R_2 = aabaa is the Lemma 3.3.1 row with 1699 avoiders and maximal length 18. The proof of Prop. 3.1.3 gives a bound of k^l(l+1) + l = 84 from l = 4, so it is far from tight. Equality l_{n2} = 3·2^{n−1} is Problem **3.3.2 (marked hard; not attempted). `law.avoidability-index-bounds` points to Ochem and Pinlou (arXiv:1301.1873), who state it; that pointer was not re-read here. An exhaustive search for R_3 (length 11) did not finish in 300 s.

## Formulas: transfer and two exact instances

A *simple formula* p_1·…·p_m is encountered by u when one non-erasing h makes every h(p_i) a factor of u (Problem 3.1.2, p. 115).

**Transfer (independently proved, one direction).** If the formula f is k-unavoidable, so is the pattern P = p_1 z_1 p_2 … z_{m−1} p_m with new variables z_i. Proof: any infinite word x over k letters has a uniformly recurrent word y in its orbit closure, so Fact(y) ⊆ Fact(x). A prefix of y encounters f through some h. By uniform recurrence, occurrences of h(p_1), h(p_2), … can be chosen in order with nonempty gaps, and sending z_i to the i-th gap gives an instance of P in y, hence in x. The converse (P avoidable implies f avoidable) is immediate, since an instance of P contains every h(p_i).

- **Problem 3.1.2's comparison.** The formula aab·baba has exactly 719 binary avoiders (longest 18, e.g. abaabbaaabbbaaabaa), so it is 2-unavoidable, and by transfer so is the pattern aabcbaba. An exhaustive count of the pattern's own avoiders did not finish in 300 s, which illustrates the point of the Problem: the formula is much cheaper to check.
- **Problem 3.3.4's hint.** The formula ab·bc·ca·ba·ac has exactly 112 ternary avoiders, of maximal length 7 (e.g. abacaba), so it is 3-unavoidable. By transfer, the locked pattern ab z_1 bc z_2 ca z_3 ba z_4 ac is 3-unavoidable, so its index is at least 4. Index exactly 4 needs 4-avoidability, which Problem 3.2.2 (locked patterns are 4-avoidable via w(1); source-stated, with prefix evidence in `construction.universal-pattern-avoider`) would supply. As evidence for this pattern specifically, the 500-letter prefix of the 4-letter word w(1) contains no instance of it (runs/c6.txt; prefix 1000 was cut at 10 minutes). A plain 4-letter backtracking search of depth 300 did not finish in 300 s.

## Open at the time of writing: μ(aabbcc) (p. 109)

The source reports μ(aabbcc) ∈ {2, 3} as open, with experimental evidence for 2. Here a depth-first search found a binary word of length 2000 with no instance of aabbcc, checked independently by a second matcher (`runs/aabbcc_avoider.txt`). This is evidence for μ = 2, not proof. Whether the question has since been settled in the literature was not checked.

## Boundaries and what is not covered

- The source's 27-case proof for u and the synchronisation-lemma proofs are not reproduced. Lemma 3.3.2 therefore stands as source-stated with finite evidence.
- Ternary patterns: the Notes (p. 118) state that their classification was incomplete.
- Secs. 3.2.3 and 3.3.3-3.3.5 and Props. 3.1.1-3.1.3 are recorded in `law.avoidability-index-bounds` and `construction.universal-pattern-avoider` (investigation `equations-and-constraints--acow3-universal-avoider`).
