+++
id = "law.acow8-golden-ratio-and-prefix-squares"
kind = "law"
notation = "p(w): least period of a nonempty word; ord(w) = |w|/p(w); x^alpha (alpha rational, |x| alpha an integer) is the prefix of x^omega of length alpha|x|; phi = (1+sqrt5)/2, phi^2 = phi + 1; u < w: u is a prefix of w; s_i(w): number of distinct squares that start at position i of w and occur at no later position; SQ(w): number of distinct nonempty square factors of w; Fibonacci words f_1 = b, f_2 = a, f_(n+1) = f_n f_(n-1), F_n = |f_n|"
standing = "source-stated (acow ch. 8, secs. 8.1.4-8.1.5, manuscript pp. 245-249; Problems 8.1.6, 8.2.6, p. 270); independently-proved (the golden-ratio computation, the gap in the proof of Theorem 8.1.16 and the log_phi consequence, written below); computational-evidence (exhaustive checks G1-G4, research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/gr.out); one printed defect (Problem 8.2.6); no second reader"
statement = "If a word has two periods q < p and length greater than phi p, it begins and ends with a repetition of order at least phi^2 (Theorem 8.1.12); phi cannot be lowered (Fibonacci prefixes). If uu < vv < ww are prefix squares, u primitive and v not a power of u, then |u| + |v| <= |w| (Lemma 8.1.14, tight). Hence at most two distinct squares have their last occurrence starting at any position (Theorem 8.1.16), a word of length n has at most 2n - 2 distinct squares (Corollary 8.1.17), and a word has O(log_phi n) primitively rooted prefix squares."
hypotheses = ["finite words over an arbitrary alphabet", "squares are nonempty; 'distinct' counts square words, not occurrences", "Theorem 8.1.12: x, y nonempty, alpha and beta rational with phi < alpha < beta (so |x| > |y|)"]
sources = [
  "acow; acow-ms; manuscript p. 245; ch. 8, sec. 8.1.4 opening: comparison with Fine and Wilf, the golden ratio",
  "acow; acow-ms; manuscript p. 246; ch. 8, sec. 8.1.4; Theorem 8.1.12 with proof; Remark 8.1.13 (Fibonacci words v_(n+2), alpha_n, alpha'_n)",
  "acow; acow-ms; manuscript p. 247; ch. 8, sec. 8.1.4; tightness via alpha'_n -> phi; sharpness example a^6 b a^6",
  "acow; acow-ms; manuscript pp. 247-248; ch. 8, sec. 8.1.5; Lemma 8.1.14 with proof; Remark 8.1.15 (abbab, abbababb, abbababbabbab; scheme pr, prp, prppr)",
  "acow; acow-ms; manuscript p. 248; ch. 8, sec. 8.1.5; s_i(w), example s_3(abaababaababa) = 1, Theorem 8.1.16 with proof",
  "acow; acow-ms; manuscript p. 249; ch. 8, sec. 8.1.5; s_n = 0, SQ(x) = sum of s_i, Corollary 8.1.17 (read on the page image: SQ(x) <= 2n - 2)",
  "acow; acow-ms; manuscript p. 270; Problems 8.1.6 (primitive iff not an internal factor of uu) and 8.2.6",
  "printed-edition locators: unknown",
]
dependencies = ["library/laws/fine-wilf.md", "library/laws/appcw8-repetition-counts.md", "library/laws/acow8-left-local-period-theorem.md"]
evidence = ["research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/LOG.md", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/gr.py", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/gr.out", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/sq_extra.py", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/sq_extra.out", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/findings.tsv"]
+++

# Two periods below |w|/φ force long end repetitions; prefix squares grow like Fibonacci numbers

Manuscript pages of `acow-ms`; printed locators unknown. Statements are paraphrased. "Checked" means agreement with exact computation over the stated family (computational evidence, never proof); the families are binary words of length ≤ 20 and ternary words of length ≤ 12 with the first letter fixed (letter renaming preserves every quantity here) unless stated.

## Why this matters for locally unstructured words

Both results bound how much repetition a word can carry *without* being globally periodic. Fine and Wilf says two periods p, q on a word of length ≥ p + q − gcd(p, q) collapse to gcd(p, q). Theorem 8.1.12 weakens the length hypothesis to |w| > φp and gets a local conclusion instead: both ends of the word are repetitions of order ≥ φ² ≈ 2.618. Lemma 8.1.14 says nested prefix squares with primitive roots have root lengths that grow at least like Fibonacci numbers, so a position can begin only logarithmically many of them, and only two "last" squares. A word whose positions carry few short squares and no high-order end repetitions is therefore constrained in measurable ways; the left-local-period theorem ([acow8-left-local-period-theorem](acow8-left-local-period-theorem.md)) uses Theorem 8.1.12 as its engine.

## Theorem 8.1.12 (source-stated, ms p. 246)

Let w = x^α = y^β with x, y nonempty and φ < α < β. Then w has a nonempty prefix z^γ and a nonempty suffix z'^γ' with γ, γ' ≥ φ + 1 = φ².

**Argument (source's, with the inequality made explicit; independently checked).** Put p = |x| > q = |y|; w has periods p and q. If β ≥ α + 1, take z = y, γ = β > φ + 1. Otherwise β < α + 1. The suffix (and the prefix) v of w of length |w| − q has period p − q (overlap of the two periods; [fine-wilf](fine-wilf.md), Lemma 8.1.1 of the source). Its order is at least (|w| − q)/(p − q) = (αp − q)/(p − q), and

(αp − q)/(p − q) > α + 1 ⟺ p < αq ⟺ p/q < α.

From β < α + 1, p/q = β/α < (α + 1)/α, and (α + 1)/α ≤ α exactly when α² − α − 1 ≥ 0, i.e. α ≥ φ. So the order of v exceeds α + 1 > φ + 1. The golden ratio enters only through α² ≥ α + 1.

- Checked (G1): every binary word of length ≤ 18 and ternary word of length ≤ 11 carrying two periods q < p with |w| > φp (127 and 34 words) has a prefix and a suffix of order ≥ φ², and in every case with β < α + 1 the length-(|w| − q) suffix has period p − q and order > α + 1.
- **Sharpness (source-stated, p. 247; checked).** w = a⁶ba⁶ has periods 7 and 8, α = 13/8, β = 13/7, and prefix and suffix a⁶, but w itself is not a repetition of order ≥ φ² (its period is 7, 13/7 < φ²): the conclusion cannot in general be the whole word.
- **φ is tight (Remark 8.1.13, source-stated; checked).** With f_1 = b, f_2 = a, f_{n+1} = f_n f_{n−1}, let v_{n+2} be f_{n+2} without its last two letters (which differ). v_{n+2} has periods F_n and F_{n+1} (checked n = 1..20), so v_{n+2} = f_n^{α_n} = f_{n+1}^{α'_n} with α'_n < φ (checked n = 1..20) and α'_n → φ. No prefix or suffix of v_{n+2} has order ≥ φ² (checked n ≤ 24). So for every ε > 0 the hypothesis "α > φ − ε" does not suffice.

**Printed defect: Problem 8.2.6 (p. 270).** It asks to prove that no prefix *or suffix* of f_n has order ≥ φ + 1. The prefix half holds (checked n ≤ 24). The suffix half is false for every odd n ≥ 7 checked (n = 7, 9, …, 23): f_7 = abaababaabaab ends with abaabaab, period 3, order 8/3 > φ²; f_9 ends with a suffix of length 21 and period 8. Remark 8.1.13's own claim, about v_{n+2}, is unaffected: deleting the last two letters destroys these suffixes. (G2, findings F7.)

## Lemma 8.1.14: three prefix squares (source-stated, pp. 247-248)

If uu < vv < ww (each a proper prefix of the next), u is primitive and v ∉ u*, then |u| + |v| ≤ |w|.

The source's proof assumes |v| < |w| < |vu| and derives that u is an internal factor of uu (impossible for primitive u: Problem 8.1.6) or, in the case u < v < uu, writes v = uz, takes the primitive root x of z and reaches tu < uu with 1 ≤ |t| < |u|, again contradicting primitivity. The appcw version ([appcw8-repetition-counts](appcw8-repetition-counts.md), Lemma 8.2.2) concludes only |u| < |w|/2; since |u| < |v|, the acow inequality implies it.

- **Tight (Remark 8.1.15, source-stated; checked).** u = abbab, v = abbababb, w = abbababbabbab: lengths 5, 8, 13, all primitive, uu < vv < ww, equality. The general scheme u = pr, v = prp, w = prppr (r a proper prefix of p) gave a valid equality triple in 472 of the 516 binary instances with |p| ≤ 6 (the others fail primitivity or v ∉ u*; exploratory).
- Checked (G3): every chain of three squares ending at the same position in every binary word of length ≤ 20 (1 483 chains; 168 equalities) and ternary ≤ 12 (2 chains). Reading a word backwards turns suffix-square chains into prefix-square chains with the same lengths, primitivity and the condition v ∉ u*, so this covers every prefix-square chain inside words of those lengths.

**Consequence (independently proved here).** Let u_1u_1 < u_2u_2 < … < u_ku_k be prefix squares of a word of length n with every u_i primitive. Distinct lengths and primitivity give u_{i+1} ∉ u_i*, so the lemma applies to consecutive triples: |u_{i+2}| ≥ |u_i| + |u_{i+1}|. With |u_1| ≥ 1, |u_2| ≥ 2, induction gives |u_i| ≥ F_{i+1} (this indexing), and 2|u_k| ≤ n forces k ≤ log_φ n + O(1). This is the log_φ bound cited as a pointer in the appcw Notes.

## Theorem 8.1.16 and Corollary 8.1.17 (source-stated, pp. 248-249)

For every word x of length n and every position i, s_i(x) ≤ 2, and s_n(x) = 0. Since every distinct square is counted exactly once, at the start of its last occurrence, SQ(x) = Σ s_i(x) ≤ 2n − 2.

**Argument (source's, paraphrased).** Suppose three squares u² < v² < w² start at i and occur nowhere later; put r = |u| < q = |v| < p = |w|. If p ≥ 2r then u² < w, and w also starts at i + p, so u² recurs: impossible. Hence r < q < p < 2r, so |u| + |v| > p and Lemma 8.1.14 forces u to be imprimitive: u = y^k with y primitive, k ≥ 2, r_1 = |y|. Then the source applies Lemma 8.1.14 to yy < uu < vv to get r_1 + q ≤ p, shows that r_1 and q are periods of w with r_1 + q ≤ p, uses Fine and Wilf to get gcd(r_1, q) = r_1 as a period, so v = y^{k+h} (h ≥ 1), and then u² = y^{2k} recurs at position i + r_1: contradiction.

**Gap and repair (independently proved).** The application of Lemma 8.1.14 to yy < uu < vv needs u ∉ y*, which is false (u = y^k); the lemma's hypothesis is about the middle square, so the correct triple is yy < vv < ww, or more simply: if v ∈ y*, then v = y^m with m > k and u² = y^{2k} occurs again at i + r_1 inside v² = y^{2m}, the same contradiction the source reaches; if v ∉ y*, Lemma 8.1.14 applied to yy < vv < ww gives r_1 + q ≤ p, which is exactly the inequality the source uses next. The rest of the proof stands. (The source's text reads "yy < uu < vv"; whether a typesetting slip or an oversight is unknown.)

- Checked (G4): s_i ≤ 2 at every position, binary ≤ 20 and ternary ≤ 12 (computed on reversals: at most two squares are new when a letter is appended); the value 2 is attained. SQ(w) ≤ 2n − 2 on the same range. The example s_3(abaababaababa) = 1 is reproduced (G0).
- **The constant is not tight (exploratory, pointer).** On the same range SQ(w) ≤ n − σ, σ the number of distinct letters, with equality at aabb and aabbcc. Brlek and Li (arXiv 2204.10204; Combinatorial Theory, 2025) announce this bound for all words, answering the Fraenkel–Simpson conjecture; the paper is a pointer only, located by web search, not read here.

## What is not covered

The Notes on these sections (ms pp. 273-274) are not read here; Theorem 8.1.16 is the Fraenkel–Simpson theorem in the form the chapter gives, with Lemma 8.1.14 attributed in the appcw Notes to Crochemore and Rytter. Problems 8.1.1-8.1.9 other than 8.1.6 are outside this record.
