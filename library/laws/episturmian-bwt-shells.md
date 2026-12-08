```toml
id = "episturmian-bwt-shells"
kind = "law"
notation = "A finite alphabet with an arbitrary total order <; w a primitive cyclic word; BWT_<(w) its Burrows-Wheeler transform (last column of the sorted rotations); r(L) number of maximal equal-letter runs; mu_x: x -> x, y -> xy and tau_x: x -> x, y -> yx (y != x) the elementary episturmian morphisms (FZ write sigma_x for tau_x); |w|_{<x}, |w|_{>x} numbers of letters of w below and above x; for a directive word delta = x_1 ... x_m and seed s, sigma_delta(s) = phi_{x_1} o ... o phi_{x_m}(s) with each phi in {mu, tau}; w_i = phi_{x_{i+1}} o ... o phi_{x_m}(s); D_u(T) the cyclic derived word of T with respect to the factor u, as in library/laws/return-derivation-branching-bwt.md"
standing = "independently-proved"
statement = "(S1) For every primitive w, letter x and order <: BWT_<(mu_x w) = BWT_<(tau_x w) = x^{|w|_{<x}} . BWT_<(w) . x^{|w|_{>x}}; the same holds for the eBWT of a multiset of primitive words, and a letter permutation pi acts by BWT_<(pi w) = pi(BWT_{<^pi}(w)). (S2) r(BWT(mu_x w)) - r(BWT w) = [|w|_{<x} > 0 and BWT(w) does not begin with x] + [|w|_{>x} > 0 and BWT(w) does not end with x], in {0, 1, 2}. (S3) For every directive word and primitive seed, BWT(sigma_delta s) = x_1^{alpha_1} ... x_m^{alpha_m} . BWT(s) . x_m^{beta_m} ... x_1^{beta_1} with alpha_i = |w_i|_{<x_i}, beta_i = |w_i|_{>x_i}; Theorem L4b of return-derivation-branching-bwt is the case sigma_k = mu_0 o pi. (S4) For a letter seed z, sigma_delta(z) clusters for < (one run per occurring letter) iff it is perfectly clustering for < iff no position i <= m of delta.z has letters both below and above x_i strictly later in delta.z; for three letters this is Ferenczi-Zamboni's Corollary 13. (S5) D_x(mu_x w) = w with the same induced order, so derivation by the first directive letter preserves perfect clustering for the same order and can create it."
hypotheses = ["A finite, totally ordered by an arbitrary order (all |A|! orders treated alike)", "w, s primitive nonempty finite words, read cyclically; x any letter of A (x need not occur in w)", "S4 and S5 clustering statements: letter seed z; directive words arbitrary finite words over A (every finite word is a prefix of an Arnoux-Rauzy directive sequence)"]
sources = [
  "S. Ferenczi and L. Q. Zamboni, Clustering and Arnoux-Rauzy words, arXiv:2305.18986v1 (30 May 2023; Adv. Appl. Math. 153 (2024)), freely available; PDF sha256 92f925625f299c58a1857169972a71213bfeb548d1377fc696b8c8f44393d960; sec. 3.1 Definition 2 (p. 6: AR rules and the morphisms sigma_x, tau_x); sec. 3.4 Proposition 12 and Corollary 13 (pp. 12-13); the remark on finitely many clustering words (p. 7, after Lemma 9)",
  "G. Fici, G. Romana, M. Sciortino and C. Urbina, On the impact of morphisms on BWT-runs, CPM 2023, LIPIcs 259, paper 10 (open access, doi 10.4230/LIPIcs.CPM.2023.10); PDF sha256 d3b248968605e941a98df410231215ae8f5f97ce2ca0e31ac4b77e31f06f6962; Lemma 20 (p. 10:8: binary bwt(phi(w)) = bwt(w)^R a^{|w|_a} for phi = (ab, a)) and Theorem 21 (p. 10:9: Sturmian morphisms are exactly the binary morphisms preserving r)",
  "acow; acow-ms; ch. 2, sec. 2.3 (Sturmian morphisms; generators E, phi, phi-tilde); used only for the binary specialisation; printed-edition locators unknown"
]
dependencies = [
  "library/laws/return-derivation-branching-bwt.md",
  "library/laws/sturmian-morphisms.md"
]
evidence = [
  "research/transformations-and-realisations/episturmian-bwt-shells/LOG.md",
  "research/transformations-and-realisations/episturmian-bwt-shells/check.py",
  "research/transformations-and-realisations/episturmian-bwt-shells/check.out",
  "research/transformations-and-realisations/episturmian-bwt-shells/general_k.py",
  "research/transformations-and-realisations/episturmian-bwt-shells/general_k.out"
]
```

# How episturmian morphisms transform the Burrows-Wheeler transform

## What this says

Apply the morphism mu_x (keep x, send every other letter y to xy) to a primitive cyclic word w. The BWT of the image is the BWT of w wrapped in a shell of x's: one x for every letter of w smaller than x, placed in front, and one x for every letter larger than x, placed behind. This holds for every alphabet size and every order of the alphabet, and for the conjugate morphism tau_x (y to yx). Iterating along a directive word gives the whole BWT of any finite standard episturmian (in particular Arnoux-Rauzy) word as a nested run-length shell, computable from Parikh vectors without building the word ([construction](../constructions/episturmian-rle-bwt.md)). The shell decides clustering: a standard episturmian word clusters for an order exactly when no letter of its directive word is followed, later on, by letters on both sides of it in that order.

| Part | Statement | Standing |
|---|---|---|
| S1 | shell law for mu_x, tau_x, permutations; eBWT version | independently proved here; 5,294,566 exhaustive and 4,000 random eBWT cases, 0 failures |
| S2 | run increment in {0, 1, 2}, exact | independently proved (immediate from S1); 2,647,283 cases, 0 failures |
| S3 | nested shell for directive words; L4b as a corollary | independently proved; 531,432 directive cases and 49 k-bonacci words, 0 failures |
| S4 | clustering criterion, any alphabet size | independently proved; 20,638,608 (delta.z, order) pairs for k = 3, 4, 5; for k = 3 agrees with FZ Corollary 13 on all 494,784 three-letter cases |
| S5 | first-letter derivation recovers w, preserves perfect clustering | independently proved; 54,471 derivation and 531,414 preservation cases, 0 failures |

No second reader. The checks are computational evidence over finite ranges; the general statements rest on the proofs below.

## S1. The shell law

**Theorem S1.** Let w be primitive of length n over A, x in A, and < any total order on A. Then mu_x(w) and tau_x(w) are primitive and

BWT_<(mu_x w) = BWT_<(tau_x w) = x^{|w|_{<x}} . BWT_<(w) . x^{|w|_{>x}}.

*Proof.* Write T = mu_x(w). Each letter c of w produces a block mu_x(c), which begins with x and ends with c. Every occurrence of x in T begins a block, because in a block xy the letter after x is y != x. So the blocks are exactly the segments between consecutive occurrences of x. A rotation by 0 < p < |T| fixing T maps occurrences of x to occurrences of x, hence blocks to blocks, and induces a rotation of w by 0 < q < n fixing w; w is primitive, so T is.

The rows of the BWT matrix of T are of two kinds. A rotation beginning with a letter y != x begins inside a block xy, so its preceding letter is x; there are |w|_y of these. A rotation beginning with x begins a block; it equals mu_x(rot(w, i)) for the position i of w producing that block, and its preceding letter is the last letter of the previous block, which is w_{i-1}.

mu_x is strictly order-preserving on infinite words: if u and v first differ at index t, with u_t = c and v_t = d, then mu_x(u) and mu_x(v) agree up to the block of index t, and the next two letters are x c' and x d', where c' = c and d' = d (if c = x, the block x is followed by a block beginning with x, so the second letter is x = c). Hence the comparison is decided by c against d. Since w is primitive, its rotations have distinct infinite powers, so the x-rows are sorted exactly as the rotations of w, and their last column reads BWT(w). Rows are sorted first by their first letter: the |w|_{<x} rows beginning below x come first with last letter x, then the x-rows, then the |w|_{>x} rows beginning above x. Finally tau_x(w) is conjugate to mu_x(w) (mu_x(w) = x . tau_x(w) . x^{-1} as cyclic words: move each leading x of a block to the end of the previous block), and the BWT is a conjugacy invariant. ∎

The same argument, with rotations of all words of a multiset sorted by omega-order, gives the eBWT version. For a permutation pi of A, BWT_<(pi w) = pi(BWT_{<^pi}(w)) where c <^pi d iff pi(c) < pi(d), since pi transports the rotation order. So the whole episturmian monoid generated by {mu_x, tau_x, permutations} acts on pairs (cyclic word, order) with an explicit BWT rule.

*Binary specialisation.* For |alph(w)| = 2 with a < b, BWT(w) begins with b and ends with a (CPM, proof of Lemma 20), so S2 gives an increment 0 for both mu_a and mu_b: the elementary Sturmian morphisms preserve r, as in CPM Lemma 20 and Theorem 21. CPM's generator phi = (ab, a) composes mu_a with the exchange E, which is why their formula carries a reversal bwt(w)^R; S1 for mu_x has no reversal and no relabelling.

## S2. Run increment

Immediate from S1: the front shell x^{|w|_{<x}} merges with BWT(w) exactly when BWT(w) begins with x, and similarly at the back. So r(BWT(mu_x w)) - r(BWT w) is in {0, 1, 2} for every alphabet size and order. Over three or more letters the increment is not always 0, unlike the binary case.

## S3. Directive words and the k-bonacci shells

Iterating S1 along delta = x_1 ... x_m (outermost x_1, each step mu or tau freely, since each step fixes the conjugacy class):

BWT(sigma_delta s) = x_1^{alpha_1} x_2^{alpha_2} ... x_m^{alpha_m} . BWT(s) . x_m^{beta_m} ... x_1^{beta_1},  alpha_i = |w_i|_{<x_i},  beta_i = |w_i|_{>x_i}.

The Parikh vectors follow |mu_x(w)|_x = |w| and |mu_x(w)|_y = |w|_y (y != x), so the run-length BWT of an exponentially long word costs O(m |A|) integer operations ([construction](../constructions/episturmian-rle-bwt.md)).

*Corollary (Theorem L4b).* The k-bonacci morphism of return-derivation-branching-bwt is sigma_k = mu_0 o pi with pi(c) = c + 1 mod k. From pi mu_x = mu_{pi(x)} pi, sigma_k^n = mu_0 mu_1 ... mu_{(n-1) mod k} pi^n, so t_n = sigma_k^n(0) = mu_0 mu_1 ... mu_{(n-1) mod k}(n mod k): directive word 0 1 2 ... with seed n mod k. Under the standard order, x_i = 0 has alpha_i = 0 and x_i = k - 1 has beta_i = 0, which gives the left shells of letters 1, ..., k-1 and right shells of k-2, ..., 0 of L4b. This is a second, independent derivation of L4b's word and run count; check.py confirms both for k = 2..5 and every t_n of length up to 6,000. The cyclic order shifts in the proof of L4b are artefacts of the relabelling pi.

## S4. When a standard episturmian word clusters

Take a letter seed z and put W = x_1 ... x_m z. For a stage i <= m, call i *interior* for < if W has a letter below x_i and a letter above x_i at positions after i.

**Theorem S4.** For every alphabet size and order <, the following are equivalent: (a) sigma_delta(z) clusters for < (each occurring letter forms one run of BWT_<); (b) it is perfectly clustering for < (BWT_< non-increasing); (c) no stage is interior.

*Proof.* Since alph(w_i) is the set of letters of W after position i, alpha_i > 0 iff some later letter lies below x_i, and beta_i > 0 iff some later letter lies above x_i. The shell of S3 lists x_i on the left when alpha_i > 0 and on the right when beta_i > 0, with z in the centre.

(c) implies (b). With no interior stage, alpha_i > 0 means every later letter is at most x_i, and beta_i > 0 means every later letter is at least x_i. For i < j both on the left, x_j is a later letter of i, so x_j <= x_i; z <= x_i for every left entry and z >= x_j for every right entry; for i < j both on the right, x_j >= x_i, and the right side lists j before i. So the shell is non-increasing.

(b) implies (a) trivially. (a) implies (c): let i be interior. Then x_i appears in the shell on both sides of z. Let j > i be the last position of W carrying a letter other than x_i (it exists, since letters on both sides of x_i occur after i). If j = m + 1, z != x_i lies between the two copies of x_i. Otherwise every letter after j equals x_i, so x_j != x_i is listed on the left (if x_j > x_i) or the right (if x_j < x_i), between the two copies of x_i in either case. Either way x_i forms at least two runs. ∎

*Three letters.* For |A| = 3 the only possible interior letter is the middle one of the order, so (c) says that after the first occurrence of the middle letter z', W does not contain both other letters. This is exactly Ferenczi-Zamboni's Corollary 13 (p. 13) for their A_p, B_p, C_p = tau_{D_p}(a), tau_{D_p}(b), tau_{D_p}(c), including its final claim that clustering happens only for orders with an admissible z' in the middle and is then perfect. Theorem S4 extends it to every alphabet size with a two-line criterion and a proof from S1 instead of from bispecial resolutions; FZ's section 4 treats larger alphabets and episturmian languages, and whether it contains S4 is not established here (unknown).

*Corollary (finitely many clustering standard words).* If W contains three distinct letters each followed later by the other two, then whichever of them is in the middle of the order is interior, so sigma_delta(z) clusters for no order. Every directive word in which every letter occurs infinitely often has such a prefix once |A| >= 3, so in every Arnoux-Rauzy language only finitely many standard words cluster, for every alphabet size (FZ's remark after Lemma 9 for three letters).

## S5. Derivation by the first directive letter

In T = mu_x(w), the cyclic return words to the factor x are exactly the blocks mu_x(c), so the derived word D_x(T) is w (up to rotation), with block mu_x(c) renamed c. Comparing complete return words mu_x(c) x lexicographically compares c (proof of S1), so the induced order on the derived alphabet is < itself and the last-letter map is the identity. This is S1's x-section read as L1 of return-derivation-branching-bwt. For a directive word, D_{x_1}(sigma_delta z) = sigma_{x_2 ... x_m}(z), whose shell is the inner factor of the shell of sigma_delta z. A factor of a non-increasing word is non-increasing, so derivation by the first directive letter preserves perfect clustering for the same order (531,414 cases, 0 failures). It can also create clustering: removing an interior first stage removes the obstruction (37,008 non-clustering three-letter cases whose derivative clusters for the same order). This answers campaign lead 13 for this derivation in the Arnoux-Rauzy family: derivation along the directive word never destroys clustering, and in the other direction an Arnoux-Rauzy standard word long enough not to cluster becomes clustering after enough derivations. By contrast, return-derivation-branching-bwt L3 shows perfect clustering is not closed under derivation by arbitrary factors (minimal ternary witness, n = 9).

## Open

1. A closed form for r(BWT(sigma_delta z)) as a function of delta and the order, generalising L4b's run count. Answered for letter seeds in [episturmian-bwt-run-count](episturmian-bwt-run-count.md) (erase-extreme formula, periodic increments, extremal growth).
2. Derivation by factors that are not palindromic prefixes of a standard episturmian word, where S5 does not apply.
3. Whether FZ section 4 (episturmian languages, larger alphabets) already contains S4.
