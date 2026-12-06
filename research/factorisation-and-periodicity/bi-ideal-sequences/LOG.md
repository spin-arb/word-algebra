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
