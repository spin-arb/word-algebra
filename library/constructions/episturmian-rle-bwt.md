```toml
id = "episturmian-rle-bwt"
kind = "construction"
notation = "As in library/laws/episturmian-bwt-shells.md: delta = x_1 ... x_m directive word (outermost x_1), s primitive seed, w_i = phi_{x_{i+1}} o ... o phi_{x_m}(s), P_i the Parikh vector of w_i, < an arbitrary order"
standing = "independently-proved"
statement = "The run-length BWT of sigma_delta(s), for any finite directive word, primitive seed and order, is the merged list [(x_i, alpha_i) for i ascending with alpha_i > 0] + RLE(BWT(s)) + [(x_i, beta_i) for i descending with beta_i > 0], with alpha_i = sum of P_i over letters below x_i and beta_i over letters above; P_m = Parikh(s), P_{i-1} = P_i + (|w_i| - P_i(x_i)) e_{x_i}. It costs O(m |A|) big-integer operations plus one BWT of s, never materialising sigma_delta(s)."
hypotheses = ["s primitive (a letter suffices)", "each step mu or tau, freely mixed (same conjugacy class)", "any total order on A"]
sources = ["S. Ferenczi and L. Q. Zamboni, Clustering and Arnoux-Rauzy words, arXiv:2305.18986v1, sec. 3.1 Definition 2 (p. 6) for the directive-word convention"]
dependencies = ["library/laws/episturmian-bwt-shells.md"]
evidence = ["research/transformations-and-realisations/episturmian-bwt-shells/check.py (shell_word, rle_merge)", "research/transformations-and-realisations/episturmian-bwt-shells/check.out"]
```

# Run-length BWT of standard episturmian words without building them

**Input.** A directive word delta = x_1 ... x_m over A, a primitive seed s, an order <.

**Procedure.**
1. P_m := Parikh vector of s. For i = m, m-1, ..., 1: |w_i| = sum of P_i; P_{i-1} := P_i with the x_i entry raised by |w_i| - P_i(x_i) (mu_{x_i} adds one x_i per letter other than x_i).
2. For each i: alpha_i := sum of P_i(c) over c < x_i; beta_i := sum over c > x_i.
3. Output the list (x_1, alpha_1), ..., (x_m, alpha_m), RLE(BWT_<(s)), (x_m, beta_m), ..., (x_1, beta_1), dropping zero exponents and merging adjacent equal letters.

**Correctness.** Theorem S3 of [episturmian-bwt-shells](../laws/episturmian-bwt-shells.md), applied m times.

**Inverse.** From BWT(sigma_delta s) alone, the word is recovered by the ordinary BWT inverse; from the shell list, peeling the outermost pair recovers x_1 when it occurs on both sides, and in general by the first-row letter count (the x_1-section has length |w_1|). An inverse on shells alone is not claimed here.

**Checks.** check.py compares the expanded list with a naive BWT for all 531,432 (delta, z, order) with |delta| <= 9 over three letters (0 failures). For the Tribonacci directive (abc)^{m/3} with seed a and order a < b < c it produces the shell of a word of length about 4.9 x 10^47 (|delta| = 180) with 241 runs, growing by 4 runs per period of the directive word, consistent with L4b's 2(k-1) per period for k = 3.

**Uses.** Exact run counts for BWT-based indexes over episturmian texts; a test bed with known r for compressed-index experiments; deciding clustering by Theorem S4 in O(m |A|).
