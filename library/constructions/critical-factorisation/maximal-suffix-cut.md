```toml
id = "maximal-suffix-critical-cut"
kind = "construction"
notation = "≤ a total order on the alphabet, ≤̃ its reverse, both extended lexicographically (a proper prefix is smaller); w = u v with v the ≤-greatest suffix, w = u' v' with v' the ≤̃-greatest suffix; c(w) = max(|u|, |u'|)"
standing = "independently proved (below); computational evidence: every order of the letters present, all non-unary words binary n ≤ 16, ternary n ≤ 10, quaternary n ≤ 8 (2 200 112 word–order cases in all, no counterexample); attribution: acow-ms p. 273 lists Crochemore and Perrin 1991 among applications of the theorem, and that paper is not pinned here, so its own statement is unknown in this repository"
statement = "For a non-unary word w, the cut c = c(w) satisfies 1 ≤ c ≤ |w| − 1, c < p(w) and π(w, c) = p(w). The minimal central square at c overhangs the left end of w."
hypotheses = ["w contains at least two distinct letters (then |w| ≥ 2)", "≤ any total order on the letters of w"]
sources = ["acow, acow-ms p. 273 (Notes to §8.2, bibliographic pointer only)"]
dependencies = ["library/constructions/critical-factorisation/local-period.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "research/factorisation-and-periodicity/critical-factorisation/witness.py"]
```

# A critical cut from two maximal suffixes

**Construction.** Fix a total order ≤ on the letters, and let ≤̃ be the opposite order. Compute the lexicographically greatest suffix of w for each order: w = u v for ≤ and w = u' v' for ≤̃. Cut at the longer of the two prefixes u, u'. Equivalently, cut before the shorter of the two maximal suffixes.

**Well-defined cut (boundary cases).**
- A greatest suffix starts with the greatest letter occurring in w. So v starts with the ≤-largest letter and v' with the ≤-smallest letter.
- For a non-unary w these letters differ, so v ≠ v'. At most one of them is all of w, hence c ≥ 1. Both are non-empty, hence c ≤ n − 1.
- For a unary word a^n, both maximal suffixes are a^n and the recipe gives the degenerate cut 0. Every interior cut is critical there anyway, with π = 1 = p.

**Theorem (independently proved).** Assume w is non-unary and, by symmetry of the two orders, |v| ≤ |v'|, so c = |u|. Let r = π(w, c) and let x be the root of a minimal central square at c, so |x| = r, x is suffix-comparable with u and prefix-comparable with v. Then r is a period of w. Since r ≤ p(w) always (local-period.md), r = p(w). Moreover |u| < r = p(w).

*Step 1: x is not a suffix of u. This uses only that v is ≤-greatest.* Suppose it were. Then xv is a suffix of w, so xv ≤ v.
- If x is a prefix of v, write v = x t. Left-cancelling x in x x t ≤ x t gives v = x t ≤ t. The suffix t of w also satisfies t ≤ v, so t = v, which is impossible because |t| < |v|.
- If v is a proper prefix of x, then v is a proper prefix of xv, so v < xv, a contradiction.

Hence u is a proper suffix of x, and |u| < r.

*Step 2: v is a prefix of x.* Then x has u as a suffix and v as a prefix. In the square xx placed about the cut, w = uv sits as a factor (the suffix u of the first copy followed by the prefix v of the second). A factor of xx inherits its period r.

*Step 3: x is a proper prefix of v. This uses that v' is ≤̃-greatest and |v'| ≥ |v|.*
- Write v = x t with t non-empty, and x = s u with s non-empty (Step 1). So w = u s u t.
- Since |v'| ≥ |v|, write v' = y v with y a suffix of u. Because ut is a suffix of w and y is a suffix of u, yt is also a suffix of w.
- ≤̃-maximality gives y v ≥̃ y t, hence v ≥̃ t. ≤-maximality gives v ≥ t.
- If t were not a prefix of v, then, since |t| < |v|, the two words would first differ at some index where the letter of v is larger than that of t in ≤ and also larger in ≤̃, which is impossible. So t is a prefix of v = x t, and v has period r = |x|.
- Hence v is a prefix of x^k for some k, and u is a suffix of x. So w = uv is a factor of x^{k+1} and has period r.

Steps 1–3 exhaust the comparability cases, which proves the theorem. ∎

**Consequences.**
- *A second, non-inductive proof of CFT (a).* Every non-unary word has a critical cut, and unary words trivially do.
- *Agreement with acow-ms p. 253, Corollary 8.2.6.* The cut lies in [1, p − 1], so there is a critical cut strictly below p, consistent with Z(w) < p. Step 1 shows directly that the minimal square at c overhangs the left end.
- *Not the least critical cut (computational observation).* Over binary words n ≤ 16 and both orders, c equals Z(w) in 100 072 of 262 076 cases. The construction picks *a* critical cut, not a canonical one among the critical cuts.

**Transport.**
- Renaming the letters by an order-isomorphism preserves c.
- Reversing the order swaps the roles of v and v', so c depends only on the unordered pair {≤, ≤̃}. For a binary alphabet c is therefore canonical: there is one pair of opposite orders.
- With three or more letters, distinct pairs of opposite orders can give distinct critical cuts. Each one is critical.

**Cost.** Naive comparison of all suffixes costs O(n²) letter comparisons, which is what `witness.py` does. Linear-time maximal-suffix computation is standard but is not established or checked in this repository (unknown here).
