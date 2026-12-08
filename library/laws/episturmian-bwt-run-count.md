```toml
id = "episturmian-bwt-run-count"
kind = "law"
notation = "A finite alphabet, < an arbitrary total order; delta = x_1 ... x_m a directive word, z a letter seed, sigma_delta(z) = mu_{x_1} o ... o mu_{x_m}(z) (each mu may be replaced by tau, same conjugacy class), as in library/laws/episturmian-bwt-shells.md; W = delta.z = W_1 ... W_{m+1}; lo_i = min{W_j : j > i}, hi_i = max{W_j : j > i}; r(v) the number of maximal equal-letter runs; ch(v) the number of adjacent unequal pairs of v, chc(v) = ch(v) + [last(v) != first(v)] its cyclic version (0 for empty v); v|S the subsequence of v on the letters of S; n_c(u) = |u|_c"
standing = "independently-proved"
statement = "(R1) r(BWT_<(sigma_delta z)) = r(Lw . z . Rw), where Lw = (x_i : x_i > lo_i) for i ascending and Rw = (x_i : x_i < hi_i) for i descending. (R2) r is unchanged by collapsing a block x^e of delta to x (and by deleting a final block equal to z), and by reversing the order. (R3) For delta = u^N p with N >= 2: r(u^{N+1} p, z) - r(u^N p, z) = chc(u|{> m}) + chc(u|{< M}), m and M the least and greatest letters of u p z; this fails for N = 1 (u = ab, p empty, z = c, a < b < c: increment 3, formula 2). (R4) Per-period increment when alph(u) = A, |u| = n: k = 2: 0; k = 3: at most 2 floor(2n/3), attained for every n >= 3, so the growth rate per directive letter is at most 4/3, attained exactly when 3 divides n (Tribonacci u = abc); k >= 4: at most 2n - 2, attained for every n >= k, so rates approach but never reach 2. (R5) Over all directive words of length m >= 1, letter seeds and orders: max r = 2 for k = 2, floor(4(m+1)/3) for k = 3, and 2m for k >= 4 (the S2 bound 2m + 1 is never reached)."
hypotheses = ["A finite with k >= 2 letters, any total order", "z a single letter (the seed of a standard episturmian word); delta any finite word over A", "R3: N >= 2; R4: periodic directive words whose period contains every letter (the Arnoux-Rauzy regime); R5: maximum over all delta of length m, all z, all orders"]
sources = [
  "S. Ferenczi and L. Q. Zamboni, Clustering and Arnoux-Rauzy words, arXiv:2305.18986v1 (Adv. Appl. Math. 153 (2024)), sec. 3.1 Definition 2 (p. 6), directive-word convention only; pinned in library/laws/episturmian-bwt-shells.md",
  "No source states R1-R5; one web search (2026-12-08) for a run-count formula of Arnoux-Rauzy/episturmian BWTs found none; literature status unknown"
]
dependencies = ["library/laws/episturmian-bwt-shells.md", "library/constructions/episturmian-rle-bwt.md", "library/laws/return-derivation-branching-bwt.md"]
evidence = [
  "research/transformations-and-realisations/episturmian-bwt-run-count/LOG.md",
  "research/transformations-and-realisations/episturmian-bwt-run-count/check.py",
  "research/transformations-and-realisations/episturmian-bwt-run-count/check.out",
  "research/transformations-and-realisations/episturmian-bwt-run-count/extra.py",
  "research/transformations-and-realisations/episturmian-bwt-run-count/extra.out",
  "research/transformations-and-realisations/episturmian-bwt-run-count/derive.py",
  "research/transformations-and-realisations/episturmian-bwt-run-count/derive.out"
]
```

# How many runs the BWT of a standard episturmian word has

## What this says

The shell law ([episturmian-bwt-shells](episturmian-bwt-shells.md), S3) writes the BWT of a standard episturmian word sigma_delta(z) as nested shells of directive letters around the seed. Reading off which shells are nonempty gives the run count in closed form: keep the directive letters that have a smaller letter somewhere after them (the left word Lw), keep those that have a larger letter after them (the right word Rw, read backwards), and count the runs of Lw z Rw. Nothing depends on the length of the word, which is exponential in |delta|, nor on the order beyond which later letters lie below or above each directive letter.

Three consequences follow. For a periodic directive word u^N p the run count grows by a fixed amount per period, chc(u without its least letter) + chc(u without its greatest letter), once N >= 2. The k-bonacci words of [return-derivation-branching-bwt](return-derivation-branching-bwt.md) L4b give 2(k-1) per period. Over three letters no periodic directive word grows faster than 4/3 runs per directive letter, and Tribonacci is extremal. Over four or more letters the rate can be pushed arbitrarily close to 2, the ceiling set by the per-stage bound S2. Over all finite directive words the largest run count is floor(4(m+1)/3) for three letters and 2m for four or more.

| Part | Statement | Standing |
|---|---|---|
| R1 | erase-extreme formula | independently proved; 2,661,316 (delta, z, order) cases against a naive BWT (k = 2, 3, 4; |delta| <= 12, 9, 7), 0 failures |
| R2 | block collapse, order reversal | independently proved; 2,661,316 and 701,394 cases, 0 failures |
| R3 | periodic increment for N >= 2; fails at N = 1 | independently proved; 910,248 cases for each N = 2, 3, 0 failures, 46,860 failures at N = 1 as predicted by the proof; 191,280 naive cross-checks |
| R4 | maximal per-period increment for k = 2, 3, >= 4 | independently proved; exhaustive maxima match for |u| <= 12 (k = 3), 10 (k = 4), 8 (k = 5) |
| R5 | maximal r over directive words of length m | independently proved; exhaustive for k = 3, m <= 13 (all orders), k = 4, m <= 7; extremal families checked to m = 300 (k = 3) and m = 199 (k = 4..7) |

No second reader. Finite checks are evidence only; the general statements rest on the arguments below.

## R1. The erase-extreme formula

By S3 with a letter seed, BWT_<(sigma_delta z) = x_1^{alpha_1} ... x_m^{alpha_m} z x_m^{beta_m} ... x_1^{beta_1}, with alpha_i = |w_i|_{<x_i} and beta_i = |w_i|_{>x_i} for w_i = sigma_{x_{i+1} ... x_m}(z). Since mu_x adds only the letter x, alph(w_i) is exactly the set of letters of W after position i. So alpha_i > 0 iff lo_i < x_i, and beta_i > 0 iff hi_i > x_i. Dropping the zero exponents leaves Lw z Rw letter by letter with positive exponents, and exponents do not affect the run count. ∎

Equivalently, r = 1 + ch(Lw z Rw). Computing it is a right-to-left scan of delta that maintains the suffix minimum and maximum, O(m) comparisons, against O(m |A|) big-integer operations for the full run-length BWT in [episturmian-rle-bwt](../constructions/episturmian-rle-bwt.md).

*Binary case.* With a < b, an occurrence of a is never in Lw and an occurrence of b never in Rw, so Lw = b^s and Rw = a^t. Then r <= 2, and r equals the number of letters occurring: every standard Sturmian word is perfectly clustering, as is known.

*k-bonacci.* For directive word (0 1 ... k-1)^q with seed 0, under the standard order, Lw erases the 0s and Rw the (k-1)s, so the period contributes chc(1 2 ... k-1) + chc(0 1 ... k-2) = 2(k-1). This is L4b's per-period growth, now from R3.

## R2. Invariances

*Block collapse.* If x_i = x_{i+1}, the letters after i are those after i+1 together with x_i itself, which is neither below nor above x_i. So positions i and i+1 have the same membership in Lw and in Rw, their entries are adjacent and equal in Lw z Rw, and removing one does not change the runs. A final block equal to z contributes nothing, because its only later letter is z. Thus r depends only on the run-collapsed directive word, consistent with mu_x o mu_x giving x-shells that merge.

*Order reversal.* Under the reverse order, lo and hi exchange, so Lw' is Rw read in reverse and Rw' is Lw read in reverse. Then Lw' z Rw' is the reversal of Lw z Rw, which has the same runs. (The BWTs themselves differ; only their run counts agree.)

## R3. Periodic directive words

Let delta' = u^N p and prepend one more copy of u. Positions of delta' keep their suffixes, hence their memberships. Every position of the new copy has a full copy of u, then p and z, after it, so its suffix minimum and maximum are m and M, the least and greatest letters of u p z. So the new copy contributes u|{>m} at the front of Lw and the reversal of u|{<M} at the back of Rw. If N >= 2, the first old copy also has a full copy of u after it, so it too contributes u|{>m} at the front of the old Lw and the reversal of u|{<M} at the back of the old Rw. The new runs are therefore the changes inside u|{>m}, plus the junction between its last and first letters, and the same for u|{<M}: chc(u|{>m}) + chc(u|{<M}). If u|{>m} is empty, both sides contribute nothing and chc is 0. ∎

For N = 1 the first old copy need not see a full period after itself, and the junction can differ. The smallest witness under a < b < c is u = ab, p empty, z = c: r(ab.c) = 3, r(abab.c) = 6, r(ababab.c) = 8, so the increment is 3 and then 2, against the formula's 2 (extra.out (a)). The stable increment therefore starts at the third period.

## R4. Extremal growth per period

Assume alph(u) = A (every letter recurs, the Arnoux-Rauzy regime), n = |u|, and, by relabelling, the standard order 1 < ... < k. Then m = 1 and M = k.

*k = 2.* u|{>1} and u|{<2} are constant words, so chc = 0.

*k = 3*, letters a < b < c. The increment is chc(u|{b,c}) + chc(u|{a,b}). A cyclic binary word with p and q letters of the two kinds has at most 2 min(p, q) changes. So the increment is at most 2 [min(n_b, n_c) + min(n_a, n_b)] <= 2 min(2 n_b, n_a + n_c) = 2 min(2t, n - t) with t = n_b, and max_t min(2t, n - t) = floor(2n/3). Attainment for every n >= 3: n = 3q, u = (abc)^q, giving 2q + 2q; n = 3q + 1, u = (abc)^q a, giving 2q + 2q; n = 3q + 2, u = (abc)^q ab, giving 2q + (2q + 2). The rate 2 floor(2n/3)/n equals 4/3 exactly when 3 divides n, and is smaller otherwise. The exhaustive maxima for n <= 12 are 4, 4, 6, 8, 8, 10, 12, 12, 14, 16 for n = 3, ..., 12, as the formula gives (check.out). Tribonacci, u = abc, is extremal among all periodic ternary Arnoux-Rauzy directive words.

*k >= 4.* chc(u|{>1}) <= |u|{>1}| = n - n_1 <= n - 1, and similarly for the other term, so the increment is at most 2n - 2. Attainment for every n >= k: u = 1 v k, where v is a word over the middle letters 2, ..., k-1 that contains each of them and has no two adjacent equal letters. Such a v of any length n - 2 >= k - 2 exists because there are at least two middle letters. Then u|{>1} = v k and u|{<k} = 1 v have no cyclically adjacent equal letters, so each contributes n - 1. The rate 2 - 2/n tends to 2 but never reaches it in this regime. It does reach 2 outside it: if the extreme letters occur only in p or z, a period alternating two middle letters contributes 2 per letter (family (c) below).

The contrast between k = 3 and k >= 4 is structural. With three letters, the middle letter is the only one that can carry both shells (S4), so every change in either restriction is a change to or from b. From four letters on, two middle letters can alternate with each other inside both restrictions.

## R5. The largest run count over directive words of length m

*Upper bound for every k.* By S2 each stage adds at most 2 runs, and the innermost stage x_m adds at most 1, because its only later letter is z, which lies on one side of it. So r <= 1 + 1 + 2(m - 1) = 2m for m >= 1.

*k >= 4: the bound 2m is attained* by delta = v a with v alternating two middle letters (length m - 1), and z the largest letter. Every letter of v has a and z after it, below and above, so Lw = v and Rw = a v^R. Then Lw z Rw = v z a v^R has all adjacent letters distinct, and r = 2(m - 1) + 2 = 2m.

*k = 2:* r <= 2 by the binary case of R1.

*k = 3: max r = floor(4(m+1)/3).* Let S = Lw z Rw and C = r - 1 = ch(S). By R2 (order reversal) and relabelling, take a < b < c with z in {b, c}. (z = a is the reversal of z = c.)

(i) Counting entries: |S| - 1 = |Lw| + |Rw|. An occurrence of a is never in Lw and an occurrence of c never in Rw, so each a or c of delta gives at most one entry, each b at most two, and x_m at most one. So C <= m + n_b - e_1, where e_1 >= 1 if x_m = b, or if x_m = c and z = c (then c has no later letter below it and gives no entry).

(ii) Counting changes at non-b entries: every change involves a or c, because b–b is not a change. Each a or c in S has at most two neighbours, the a or c entries come from distinct occurrences in delta plus possibly z, and an a–c adjacency is counted from both sides. So C <= 2(n_a + n_c + [z = c]) - e_2 = 2(m - n_b) + 2[z = c] - e_2, where e_2 counts the a–c adjacencies and the a or c entries at an end of S.

If z = b, then C <= min(m + t, 2(m - t)) <= floor(4m/3) for t = n_b. If z = c, then C <= min(m + t - e_1, 2(m - t) + 2 - e_2), and e_1 + e_2 >= 1: either x_m is b or c, which gives e_1 >= 1, or x_m = a. In that case a < c = z puts x_m first in Rw, so S contains the adjacency c a and e_2 >= 1. Maximising over the integer t gives C <= floor((4m + 2)/3), with equality possible only when both bounds are tight at t = (m+2)/3. When 3 divides 4m + 2, i.e. m ≡ 1 (mod 3), that equality would need e_1 = e_2 = 0, which is impossible, so C <= (4m - 1)/3 there. In all three residues this is C <= floor((4m + 1)/3), i.e. r <= floor(4(m+1)/3).

*Attainment* with seed c, order a < b < c: delta = (bac)^q ba for m = 3q + 2; a (bac)^{q-1} ba for m = 3q (q >= 1); a (bac)^{q-1} bab for m = 3q + 1 (q >= 1); a for m = 1. These give r = floor(4(m+1)/3) for m = 0..300 by R1, and by naive BWT for m <= 14 (extra.out (b)). The exhaustive maxima over all directive words, seeds and orders are 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18 for m = 0..13 (check.out, extra.out (e)). ∎

So over three letters a standard episturmian word built from m directive letters never has more than about 4m/3 BWT runs, and from four letters on it can have 2m.

## Relation to the derived-BWT leads

Derivation by the first directive letter (S5) deletes x_1. By R1 this removes at most one entry from the front of Lw (x_1, if x_1 > lo_1) and one from the back of Rw (x_1, if x_1 < hi_1), and leaves every other membership unchanged, because suffixes are untouched. Removing an end entry of a sequence never increases its runs, and lowers them by at most one. So r(T) - 2 <= r(D_{x_1} T) <= r(T): along the directive word, derivation never increases the BWT run count and lowers it by at most two per step. This complements S5's statement that this derivation preserves perfect clustering. It is an immediate corollary of R1; derive.py confirms it against a naive BWT on 701,280 cases (|delta| <= 8 over 3 letters, <= 6 over 4, all orders), 0 failures, with all three losses 0, 1, 2 occurring.

## Open

1. A closed form for the eventually periodic increment at N = 1 (the junction defect seen in R3's witness). Answered in [episturmian-bwt-run-count-closure](episturmian-bwt-run-count-closure.md) C1: a defect D in {-1, 0, 1}, nonzero only when u begins with an extreme letter absent from the rest of u, p and the seed.
2. The maximum of r for k >= 4 within the Arnoux-Rauzy regime at finite m (R5's extremal family leaves the extreme letters to the end). Answered there, C2: 2m - 1 for k >= 4; floor(4(m+1)/3) unchanged for k = 3.
3. R1 for seeds of length > 1, where BWT(s) is not a single run and the junction terms depend on its first and last letters. Answered there, C3: r = r(Lw . BWT(s) . Rw) for every primitive seed.
