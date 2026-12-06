# Bi-ideal sequences, canonical factorisations and n-divisions (acow ch. 4, sec. 4.1–4.2)

Investigation `factorisation-and-periodicity--bi-ideal-sequences`. Source: acow, representation `acow-ms` (`livre.ps.gz`, sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-verified on retrieval 2026-12-06; text via Ghostscript `ps2pdf` and `pdftotext -layout`, PDF leaves 129–155 = manuscript pp. 119–143). Manuscript page numbers are the running heads; printed-edition locators are unknown. Chosen as the zero-cited row acow-4 of `research/word-structures/surface-denominators/counts.tsv` (5 sections, 24 results, 0 cited).

## Question and frozen rules (written before any computation)

Question. Manuscript pp. 120–124 define bi-ideal sequences (f_{i+1} = f_i g_i f_i, g_i possibly empty), sesquipowers of order n, the degree of a word, the canonical and inverse canonical factorisations, n-sequences and inverse n-sequences, and n-divisions; Proposition 4.2.2 (reciprocity) and Propositions 4.2.5, 4.2.6 (adjacent-swap criterion for n-divisions). Are the stated correspondences bijective and mutually inverse; how is the degree computed; do the criteria hold on exhaustive small families; and where do they stop holding when a hypothesis is dropped?

Hypotheses.
- H1 (degree recursion, to be proved from the definition). deg(f) = 1 + max{deg(u) : u a border of f, u nonempty, 2|u| ≤ |f|}, the max over the empty set being 0.
- H2 (greedy degree). deg(f) = 1 + deg(u*) where u* is the longest nonempty border with 2|u*| ≤ |f| (deg(f) = 1 if none). So the degree is computable from the border array in linear time.
- H3 (correspondences). For every f and n: bi-ideal sequences of order n ending in f, n-sequences with product f, inverse n-sequences with product f, and non-erasing morphisms h with h(Z_n) = f (Z_n the Zimin word on n variables) are in bijection by the maps of manuscript pp. 120–122, and Proposition 4.2.2 holds for every such sequence.
- H4 (n-division criterion). Over all n-sequences (respectively inverse n-sequences) in the families, the brute-force permutation test for n-division (and inverse n-division) agrees with the adjacent condition w_{i+1}w_i < w_i w_{i+1} (respectively >) of Propositions 4.2.5 and 4.2.6.
- H5 (source examples). Examples 4.1.1, 4.2.1, 4.2.3 and the abababababa example on manuscript pp. 120–123 reproduce, including the assertions that ababbaba has exactly one 3-division and no 4-division.

Families (exhaustive). Degree (H1, H2): all words over {a,b} of length 1–20 and over {a,b,c} of length 1–12. Correspondences (H3): all words over {a,b} of length ≤ 14 and {a,b,c} of length ≤ 9, all orders n. Criterion (H4): all n-sequences and inverse n-sequences with n = 2, 3, 4 whose product has length ≤ 12 over {a,b} and ≤ 8 over {a,b,c}, lexicographic order with a < b < c.

Decision rules, frozen. A hypothesis holds on its family if there are zero mismatches; one mismatch is a counterexample and is recorded with the minimal instance found (shortest, then lexicographically least). A boundary probe (H4 without the n-sequence hypothesis) is exploratory: a mismatch there is a scope note, not a refutation of the source. Exhaustive agreement is computational evidence on the family, not a proof; a general claim is upgraded only by a proof written in this log.

Budget. 30 minutes of CPU in total; any family not completed is recorded with the part actually run, the rest `unknown`.

## Deviations (appended; the frozen rules above are unchanged)

1. H4 at n = 4 was nearly vacuous on the frozen family: no n-sequence of product length ≤ 12 (binary) or ≤ 8 (ternary) is a 4-division, so agreement there only says that both tests answer "no". An extension run (`bi_ideal.py extended`, `runs/extended.txt`) widened n = 4 to binary length ≤ 18 and ternary ≤ 12. That was still vacuous, which led to the minimal-length search (`min_division.py`). The search found the shortest binary 4-division n-sequence at length 19. So the n = 4 criterion is non-vacuously confirmed only through the general-tuple runs and the minimal witnesses. Its proof covers it in any case.
2. The boundary probe (H4 without the n-sequence hypothesis) found no exception. It was turned into a theorem with proof, the omega-value lemma, and then checked on wider general-tuple families (`runs/extended.txt`).
3. Questions not in the frozen list, added after the runs: the minimal product length of an n-division n-sequence (`min_division.py`, `min_division_check.py`, `runs/min_division_*.txt`), a probe of two local length lemmas (`xgrowth.py`; both are false, and the output is quoted under Results), and the degree census (`runs/census.txt`). CPU used in total: about 3 minutes, within the 30-minute budget.

## Results

- H5 holds. All source examples reproduce (`runs/main.txt`), including the uniqueness of the 3-division of ababbaba and the absence of a 4-division.
- H1, H2 hold, and H2 is now proved (border nesting plus monotonicity of the degree along borders). There are 0 mismatches among the greedy, recursive and forward computations on all 2 097 150 binary words of length ≤ 20 and 797 160 ternary words of length ≤ 12. Corollaries proved: the degree is a function of the period set; deg = 1 iff unbordered; N(2m+1, d) = k·N(2m, d). Record: `library/laws/sesquipower-degree.md`.
- H3 holds, and the bijection is proved with explicit inverses. There are 0 mismatches on 96 608 binary and 73 446 ternary (word, n) pairs. Record: `library/constructions/bi-ideal-canonical-factorisation.md`.
- H4 holds, and is generalised and proved for arbitrary sequences of nonempty words: n-division ⟺ adjacent condition ⟺ strictly decreasing omega-value r. 0 mismatches.
- Minimal n-divided canonical factorisations. Every increment x_i is nonempty, so the length is ≥ 2^n − 1, attained iff the alphabet has ≥ n letters, exactly by the C(k, n) Zimin images with strictly decreasing letters (proved). For binary words, ≤ 3·2^{n−1} − n − 1 for all n (proved by the family w_i = t_{i+1}b^{n−i}), with equality for n ≤ 5 and a unique minimiser (exhaustive). Equality for n ≥ 6 is a conjecture. The table m(k, n) for k ≤ 6, n ≤ 5 is in `runs/min_division_table.txt`. Probe output (`xgrowth.py`): the local claims |x_i| ≥ |x_{i+1}| + 1 and |x_i| ≥ n − i both fail, first at (aabab, aab, a) for n = 3; for n = 4 the first failure is (ababbaababb, ababba, ab, a).
- Record: `library/laws/n-division-adjacent-criterion.md`.

## Next

Sections 4.3–4.5 remain without records. Natural next steps: (i) Proposition 4.3.3's D(n) for a concrete uniformly recurrent word, for example Fibonacci, compared against the true least length forcing a sesquipower of order n; (ii) the Lyndon coding δ of Lemmas 4.4.2–4.4.3 and Theorem 4.4.5, using the omega-value criterion above; (iii) a proof or counterexample for m(2, n) = 3·2^{n−1} − n − 1 at n = 6 (exact search at length 89 may be feasible with the pruned search).
