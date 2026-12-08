# Synthesis pass b9716c: pointwise against collective evaluation

Investigation `explore--synthesis-b9716c`, mechanism `synthesis:pointwise-vs-collective-standardisation-fibres`, entered alongside a hold on the recurring `synthesise` claim. Routine: swarm run 20261208T120029Z-b9716c, "take one with preference for synthesise on pointwise against collective evaluation, as an independent question". Base: origin/master 395d133.

## Question (frozen 2026-12-08 ~12:10Z)

When can a word transformation, or the distribution of a statistic, be computed by enumerating whole fibres or classes instead of evaluating word by word? The library holds at least four quotient maps whose fibres have the same shape: words of length n are in bijection with pairs (skeleton, filling) where the admissible fillings of a skeleton are determined by one descent-type set of the skeleton.

- ordinary standardisation std (positions ranked by letter, ties left to right): R(c) <-> {sigma in S_n : iDes(sigma) subset S(c)}, S(c) the partial sums of c;
- omega-standardisation (Gessel normalisation, acow Thm 11.6.1, library/constructions/gessel-normalisation.md);
- Robinson-Schensted (P, Q) with the Knuth class of P in bijection with SYT(sh P) (library/laws/knuth-equivalence-cross-section.md);
- conjugacy classes and BWT: a primitive necklace is determined by an n-cycle (its standard permutation) and its content (library/laws/ebwt-multi-necklace-first-return.md).

Sub-questions:
- C1. std restricted to R(c) is a bijection onto {iDes subset S(c)}. (Standard; re-proved in the record.)
- C2. Lifting criterion: a content-preserving T on words of length n with std T = T_S std exists iff iDes(T_S sigma) subset iDes(sigma) for all sigma; then it is unique, T(w) = destd_c(T_S(std w)); if T_S is bijective, iDes is preserved exactly and T is a bijection of every R(c).
- C3. Mobius reduction: for std-invariant statistics s, t (s(w) = s(std w)): s, t equidistributed on every rearrangement class of length n iff equidistributed on every {sigma in S_n : iDes sigma = S}. So a finite permutation check certifies a word law for every alphabet size.
- C4. Which library transforms are std-equivariant (computed by their skeleton), which are equivariant for the omega-standardisation instead (BBWT), which act on the Knuth skeleton (Schensted), which are class-constant (BWT); and which statistics are std-invariant (des, maj, inv expected yes; exc, den, imv expected no).
- C5. Collective counts: Sum over R(c) of q^maj = Sum_lambda K_{lambda,c} Sum_{Q in SYT(lambda)} q^{maj Q}; # primitive necklaces of content c = #{n-cycles pi : iDes(pi) subset S(c)}.

## Frozen rules

- A relation is recorded only with a written argument; standing is one of proved here / computational evidence (exhaustive over a stated range) / conjecture / observation / source-stated. Novelty is not claimed (C1-C3 and C5 are standard quasisymmetric-function folklore; the contribution is the composition with the library's records).
- Checks are frozen below (range, oracle, pass criterion) before they run. Failures are kept and reported, not re-run under changed rules.
- Oracles are brute force from definitions. The checker reimplements std, destd, iDes, Schensted insertion, necklaces and the statistics itself; it imports the library's existing implementations only for the maps under classification (rearr.py: fft_word, Phi; biword.py: phi, Psi, den; bbwt.py: bbwt, T, gessel_sigma), since the question is about those exact maps.
- Budget: about 2 hours wall clock. No web search planned.
- No transcription of copyrighted text.

## Planned checks (frozen)

Word ranges W: all words over {1,2,3} of length <= 7 and over {1,2,3,4} of length <= 6 (words over integer letters; maps that need 0-based letters get a shift that is undone).

- K1 (C1). For every n <= 8 and every composition c of n: std is injective on R(c) and its image is exactly {sigma : iDes sigma subset S(c)}; destd_c inverts it. Pass: zero failures.
- K2 (C2, consequence check). For each map T in {fft_word, Phi, Phi^{-1}-free variants not included, phi, Psi, bbwt, BWT T, Schensted reading word of P, reversal, reverse-complement on permutations only, Lyndon-sorted rearrangement not included}: (a) record whether std(T w) = T(std w) and content is preserved on all of W (std-equivariance), giving the first counterexample if not; (b) record whether iDes(T sigma) subset iDes(sigma) on S_n, n <= 7. Pass criterion (the theorem's consequence): no map is std-equivariant on W while failing (b) on S_n for n <= 6 (W contains destd_c(sigma) with S(c) = iDes sigma only up to 4 blocks, so (b) is compared only for sigma with |iDes sigma| <= 3, n <= 6 and n <= 7 with |iDes| <= 2). The classification itself is reported, not gated. Prediction (not a rule): Phi equivariant, bbwt and T not.
- K3 (C3). Std-invariance on W of des, maj, inv (expected yes) and of exc, den, imv (expected no; counterexample reported). For each std-invariant s and the joint (des, maj), (des, inv): for all compositions c of n <= 7 with at most 4 parts and n <= 8 with at most 3 parts, Dist_{R(c)}(s) by brute force on words equals Sum_{S subset S(c)} Dist_{iDes = S}(s) on S_n. And the Mobius direction: for n <= 7, recovering Dist_{iDes = S} from the class distributions by inclusion-exclusion over S subset [n-1] (every S is S(c) for exactly one composition) reproduces the brute iDes-refined counts. Pass: zero failures.
- K4 (C5, Knuth skeleton). On W: Q(w) = Q(std w) and P(w) = destd applied entrywise to P(std w); maj(w) = maj(Q(w)) where maj Q sums i with i+1 in a strictly lower row. For compositions c as in K3: Sum_{R(c)} q^maj = Sum_lambda K_{lambda,c} M_lambda(q), K by brute SSYT count, M_lambda by brute SYT enumeration. Pass: zero failures.
- K5 (C5, conjugacy skeleton). For n <= 8 and all compositions c of n: # primitive necklaces of content c (brute, min-rotation representatives) = #{n-cycles pi in S_n : iDes(pi) subset S(c)}; and for each primitive necklace, std(T(w)) (BWT last column) is an n-cycle and destd_c of it returns T(w). Pass: zero failures.
- K6 (omega skeleton). On W (letters shifted to 0-based for bbwt.py): BBWT(w) = destd_c(r sigma(w) r) with sigma = gessel_sigma, r(i) = n+1-i, read as a word after the conventions of library/constructions/bijective-bwt.md (if the convention differs, the first discrepancy is reported and the convention bridge is recorded, not a rule change: the gated statement is that BBWT(w) is a function of (gessel_sigma(w), content)). Pass: (gessel_sigma, content) -> BBWT is a function (no two words with equal pair and different BBWT) and the pair is injective on W.
- Mutants (mutants.py): m1 destd with ties broken right-to-left in K1; m2 K3 with Des in place of iDes; m3 K4 with maj(Q) read with i+1 in a weakly lower row... replaced by i+1 strictly higher row; m4 K5 with Des in place of iDes. Each must be caught (nonzero failures).

## Run 1 (check.py -> check.out, 2026-12-08 ~12:30Z): all frozen checks pass, 0 failures

K1 256 classes; K2 classification: Phi and the Schensted reading word are std-equivariant on W and preserve iDes on S_n (n <= 7); fft_word, acow phi and Psi fail at w = 221 (fft/phi: 221 -> 221 but 231 -> 321), bbwt, BWT T and reversal fail at w = 11. No map is equivariant while violating iDes inclusion (the gated consequence). K3: des, maj, inv, (des, maj), (des, inv) std-invariant; exc, imv, den not (first counterexample 221 for exc and den, 11 for imv). 127 class sums and 635 Mobius recoveries agree. K4, K5, K6 pass. Convention bridge for K6: with this file's std (position -> rank), std(BBWT w) = inverse(r sigma r) on all 7 647 words; bbwt.py's standard_permutation is the inverse convention, so this agrees with library/constructions/bijective-bwt.md.

## Second freeze (2026-12-08 ~12:35Z, after run 1, before K7-K8 run)

Run 1 shows exc and den fail ordinary std-invariance at 221, where the first-ranked 2 is the left one. Hypothesis H: exc and den are invariant under the right-tie standardisation std_R (equal letters ranked right to left), and the Cartier-Foata / Euler maps intertwine the two standardisations. If so the maj-den law and Euler's exc = des law also reduce to permutations, with the fibre condition iAsc(sigma) subset S(c) for std_R (equal letters must sit at inverse descents).

- K7. On W: exc(w) = exc(std_R w), den(w) = den(std_R w) (den with r = max letter on words and r = n on permutations, as in run 1); std_R restricted to R(c) is a bijection onto {sigma : iAsc(sigma) subset S(c)} for all compositions of n <= 8. Then for n <= 8 and every S subset [n-1]: the joint distribution of (exc, den) on {sigma in S_n : iDes(sigma) = [n-1] minus S} equals that of (des, maj) on {iDes(sigma) = S}. Also, for n <= 8 the same with exc alone against des. Pass: zero failures in each part (each part reported separately; a failing part refutes H for that statistic).
- K8. On W: std(T w) = T(std_R w) for T in {fft_word, phi, Psi}, and content preserved. Reported per map; not a gate (an intertwining failure leaves K7's distributional reduction standing).
- Mutant m5: K7 with std in place of std_R must fail.

## Run 2 (check2.py -> check2.out, ~12:40Z): K7 FAILS; H refuted as frozen

exc and den are not std_R-invariant: w = 11 gives std_R = 21, exc 0 against 1. The refined permutation identity also fails from n = 2 (253 of 255 sets S, both for (exc, den) and exc alone). The word-level brute check (exc, den) ~ (des, maj) on R(c) passes (98 classes; this is the source-stated law, not H). K8: fft_word, phi, Psi do not intertwine std_R with std (first failure 11). Mutant m5 is moot (the unmutated check already fails); it is not run. Diagnosis (written after the run): ranking equal letters right to left wrongly turns the non-excedance position of a block into an excedance whenever the block's letters already sit in their own sorted block (11). The correct tie rule depends on the block's place in the sorted word, i.e. on the content, not only on positions.

## Third freeze (~12:45Z, before K9 runs)

Cyclic standardisation std_C: for a letter a whose block in the sorted word y is [L+1, L+m], rank the positions carrying a in the cyclic order L+1, L+2, ..., n, 1, ..., L (so positions at or after the block start come first, left to right, then the earlier positions, left to right). Hypothesis H': exc(w) = exc(std_C w) and den(w) = den(std_C w) (den with r = max letter on words, r = n on permutations). Argument for exc written before the run: positions i <= L carrying a have y_i < a and rank > L >= i (excedance on both sides); positions i > L carrying a are non-excedances (y_i >= a) and, the j-th of them in left-to-right order satisfies i >= L + j = its rank, so it is a non-excedance of std_C w; a letter > a or < a is handled by the block bounds alone.

- K9. On W: exc(w) = exc(std_C w); den(w) = den(std_C w); std_C injective on each R(c), n <= 8, every composition. Report (not gated): for each n <= 6, whether the images std_C(R(c)) are the sets {sigma : X(sigma) subset S(c)} for X = iDes or [n-1] minus iDes (expected no: the fibre is content-dependent). Pass: zero failures in the gated parts; each reported separately.

## Run 3 (check3.py -> check3.out, ~12:50Z): K9 exc passes, den FAILS

exc(w) = exc(std_C w) on all 7 648 words of W (the written argument above is the proof). den fails: 2 561 words, first 2211 (den 4) against std_C = 3412 (den 3). std_C is injective on every R(c), n <= 8 (255 classes). Reported: the images std_C(R(c)) coincide with the iDes-fibre for 21 of 63 compositions with n <= 6 and with the iAsc-fibre for 6 of 63, so the exc fibres are not of descent type; the Mobius reduction of C3 does not apply to exc as stated. H' is accepted for exc and refuted for den.

## Mutants (mutants.py -> mutants.out)

m1, m2, m3 caught. m4 SURVIVED: replacing iDes by Des in K5's necklace count changes nothing, because sigma -> sigma^{-1} preserves cycle type and swaps Des and iDes, so the two counts are equal for every S. This is a mutant-design defect (an equivalent mutant), kept and reported; it also shows that the K5 count part is insensitive to this convention, while K5's destd/cycle part is not affected by m4 at all. No rerun under changed rules.

## Outcome

C1-C3 proved in the record (standard; written out here). C4 classification computed (K2, K3, K7-K9). C5 checked. The occurrence-tracking lemma (record, part L) is proved here after the runs, to explain which K2 maps are equivariant; it was not frozen as a hypothesis.
