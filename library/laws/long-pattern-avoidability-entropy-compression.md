+++
id = "law.long-pattern-avoidability-entropy-compression"
kind = "law"
notation = "A pattern p is a word over variables A, B, C, ...; an occurrence is h(p) for a non-erasing morphism h; mu(p) is the avoidability index; p is t-avoidable if mu(p) <= t. p is doubled if every variable occurs at least twice, balanced if doubled and every variable occurs in both the prefix and the suffix of length floor(|p|/2). l_{nk} is the least l such that every pattern on n variables of length >= l is k-avoidable (acow sec. 3.3.4). q(k) = 3 * 2^{k-1}. phi_d(x) = 1 + x^d/(1-x); gamma_d = phi_d(tau)/tau at the root tau in (0,1) of phi_d - x phi_d'. h_k(l) is the number of (k-1)-sets {L_1 < ... < L_{k-1}} of prefix sums of variable lengths that an occurrence of length l can have; g_k(l) = h_k(l)^{1/l}."
standing = "independently-proved modulo source-stated lemmas: the reduction (Claim 1), the 3-avoidability argument and the entropy-compression count are re-derived here, every printed numerical constant the conclusion uses is recomputed exactly, and the k = 3 case of Theorem 2(a) is reproduced from master's index records; Bell-Goh's Lemma 3, Esperet-Parreau's Lemmas 5-6 and the k = 3 case of Theorem 2(b) (221 patterns of length 12 not covered by master's records) are source-stated; ABCCBADD's 2-unavoidability is an exact finite computation; no second reader"
statement = "(a) Every pattern on k variables of length >= 2^k is 3-avoidable; (b) every pattern on k variables of length >= 3 * 2^{k-1} is 2-avoidable (Ochem-Pinlou, Theorem 2). With the Zimin patterns Z_k (length 2^k - 1, unavoidable) and R_k = R_{k-1} x_k R_{k-1}, R_1 = AA (length 3 * 2^{k-1} - 1, 2-unavoidable), this answers acow Problem 3.3.2 positively: l_{n2} = 3 * 2^{n-1} and l_{nk} = 2^n for every k >= 3 and n >= 1. It supersedes the exponential bound of acow Theorem 3.3.5 (l_{n2} < 200 * 5^n). Also: ABCCBADD is 2-unavoidable (longest binary avoider 93), so mu(ABCCBADD) = 3 and no k <= 4 makes every doubled pattern on >= k variables 2-avoidable."
hypotheses = ["finite alphabets, non-erasing morphisms, patterns up to renaming", "H1 (source-stated): every doubled pattern with at least 6 variables is 3-avoidable (Bell-Goh 2007, as the source's Lemma 3)", "H2-H3 (source-stated): Esperet-Parreau's bounds on partial Dyck words with all descents >= d, C_{t,r,d} <= C_{t+d-1,d} and C_{t,d} <= c_d gamma_d^t t^{-3/2}", "H4 (source-stated in part): the k <= 3 base cases; for (b) at k = 3, 221 three-variable patterns of length 12 have no factor recorded 2-avoidable on master and rest on Cassaigne 1994 and Ochem 2006 as cited by the source"]
sources = [
  "P. Ochem, A. Pinlou, Application of entropy compression in pattern avoidance, arXiv:1301.1873v1 [cs.DM], 9 January 2013, https://arxiv.org/pdf/1301.1873 , 159,126 bytes, sha256 3b0d24c9c15ea9078eb6bb2062c11402a0768fba674faa629b806790181729f8; arXiv v1 pp. 2-3 (Theorems 1-2, tightness families, k <= 3 base cases), p. 3 (Claim 1), pp. 3-4 (sec. 3, Lemma 3), pp. 4-7 (secs. 4.1-4.2, Algorithm AvoidPattern, the record, the k = 3 example, Lemma 4), pp. 7-10 (sec. 4.3, Lemmas 5-6, the gamma_d, g_k and OGF bounds; sec. 4.4), p. 10 (sec. 5, ABCCBADD). Published as Electron. J. Combin. 21(2) (2014) #P2.7 (bibliographic only; differences from v1 unknown)",
  "acow; acow-ms; manuscript p. 111; ch. 3, sec. 3.3.4; definition of l_{nk} (as read by library/laws/binary-pattern-avoidability.md)",
  "acow; acow-ms; manuscript p. 117; ch. 3, Problems 3.3.1-3.3.2 (as located by library/laws/avoidability-index-bounds.md)",
]
dependencies = ["library/laws/avoidability-index-bounds.md", "library/laws/binary-pattern-avoidability.md", "library/laws/ternary-pattern-avoidability-index.md", "library/laws/ternary-pattern-residual-indices.md", "library/constructions/zimin-reduction.md"]
evidence = ["research/equations-and-constraints/acow3-long-pattern-entropy-compression/LOG.md", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/findings.tsv", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/runs/", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/constants.py", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/basecases.py", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/handoff.py", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/avoid.c", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/crosscheck.py", "research/equations-and-constraints/acow3-long-pattern-entropy-compression/r7.py"]
relates = "answers acow Problem 3.3.2, left 'external source-stated, not read' by law.avoidability-index-bounds (that record is not edited); its lower bounds are the R_n family of law.binary-pattern-avoidability and the Zimin patterns"
+++

# Long patterns are 3-avoidable from 2^k and 2-avoidable from 3 * 2^{k-1}

acow sec. 3.3 gives exponential upper bounds for l_{nk}, the length from which every pattern on n variables is k-avoidable, and Problem 3.3.2 asks whether the true values are l_{n2} = 3 * 2^{n-1} and l_{nk} = 2^n for k >= 3. The lower bounds are on master already: the Zimin pattern Z_n has length 2^n - 1 and is unavoidable, and R_n has length 3 * 2^{n-1} - 1 and is 2-unavoidable ([binary-pattern-avoidability](binary-pattern-avoidability.md)). Ochem and Pinlou proved the matching upper bounds. This record states their argument in its own terms, with what was checked here.

## Step 1: reduce to doubled patterns (Claim 1, re-derived)

**Claim.** For f >= 2, every pattern on at most k variables of length >= f * 2^{k-1} has a balanced (so doubled) factor on some k' >= 1 variables of length >= f * 2^{k'-1}.

**Argument.** Induct on k. For k = 1 the pattern is A^m with m >= 2, balanced. Otherwise, if p is not balanced, some variable is missing from one of its halves of length floor(|p|/2): a variable occurring once lies in at most one half (the middle letter of an odd-length pattern lies in neither), and one occurring in only one half is missing from the other. That half has at most k - 1 variables and length >= f * 2^{k-2}, so the induction applies to it.

Since mu is monotone under taking factors (an avoider of a factor avoids the pattern), (a) and (b) need only be proved for doubled patterns with length >= 2^k, respectively >= 3 * 2^{k-1}. Checked exhaustively for k <= 3 and f = 2, 3 (88,574 patterns at length 12, no exception).

## Step 2: 3-avoidability, from many variables

Let p be doubled of length >= 16 (the k >= 4 case). If a variable X occurs at least 4 times, rename two of its occurrences to a new variable: the result is still doubled, of the same length, and every occurrence of p is an occurrence of the new pattern, so mu does not decrease. Repeating, every variable ends with 2 or 3 occurrences, so there are at least ceil(16/3) = 6 variables, and **H1** (Bell-Goh: doubled with >= 6 variables implies 3-avoidable) finishes. For k <= 3: AA (Thue), every binary pattern of length >= 4 contains a square, and every 3-variable pattern of length 8 has a factor of index <= 3 — the last reproduced here from master's records: all 966 such patterns have one.

## Step 3: 2-avoidability by entropy compression (k >= 4)

Suppose a doubled p on k >= 4 variables with |p| >= q(k) = 3 * 2^{k-1} were not 2-avoidable; then (König) every binary word of some length n contains it. Run the following on an arbitrary input V in {0,1}^t: append letters one by one; whenever the current word w ends with an occurrence of p (it can only be a suffix, since w was free before), erase that occurrence. Keep a record R = (D, L, X):

- D gets 0 for each appended letter and 1^l for each erased occurrence of length l. D is a partial Dyck word whose every descent has length >= q(k).
- L gets the (k-1)-set of prefix sums of the variables' image lengths (in a fixed order of the variables); with l and p this determines every image length.
- X gets the concatenated images A_1 ... A_k padded to floor(l/2) letters; this fits because p is doubled.

**Decoding (Lemma 4).** From (R, final w) one recovers V by running backwards: a final 0 in D pops the last letter of w; a final 0 1^l rebuilds the erased occurrence from the last L and X entries, re-appends it to w less its last letter, and that letter is the input letter. So V -> (R, w) is injective. Executed here: the source's k = 3 worked example is reproduced exactly at steps 24-25, and decoding inverts the encoder on 480 random runs over 8 doubled patterns.

**Counting.** The final w has fewer than n letters, so there are at most 2^n of them, and

|{V}| = 2^t <= 2^n * (number of records).

Given D (which fixes every erased length l_i), the number of (L, X) is at most prod h_k(l_i) * 2^{sum floor(l_i/2)} <= c^t * 2^{t/2} whenever g_k(l) <= c for all l >= q(k), since sum l_i <= t. By **H2-H3** the number of D is at most a polynomial times gamma_{q(k)}^t. So the records number at most poly(t) * (gamma * c * sqrt 2)^t, and the contradiction 2^t <= 2^n * o(2^t) follows once gamma * c * sqrt 2 < 2.

The constants (each recomputed here in exact arithmetic):

| quantity | source's bound | exact value here | used for |
|---|---|---|---|
| gamma_24 | <= 1.27575 | 1.2757405788 | k = 4 |
| gamma_48 | (printed as gamma_40) <= 1.15685 | 1.1568476214 | k >= 5 |
| gamma_40 | <= 1.15685 (printed) | **1.1819654518** (the printed bound is false; unused) | — |
| gamma_100 | <= 1.08603 | 1.0860268413 | unused |
| g_k(l), k >= 5, l >= q(k) | <= g_5(48) < 1.21973 | g_5(48) = 13824^{1/48} = 1.219729 | k >= 5 |
| g_4(l), l >= 100 | <= g_4(100) < 1.10456 | (125000/6)^{1/100} = 1.104555 | k = 4 |
| g_4(l), 24 <= l <= 99 | <= 84^{1/46} < 1.10112 | maximum at (2,2,2,18), l = 46, b = 84: 1.101114 | k = 4 |
| final product, k >= 5 | < 2 | 1.15685 * 1.21973 * sqrt 2 = 1.99552 | |
| final product, k = 4 | < 2 | 1.27575 * 1.10456 * sqrt 2 = 1.99283 | |

gamma_d is the minimum of phi_d(x)/x on (0,1), so evaluating phi_d at any rational gives a rigorous upper bound; the root equation phi_d - x phi_d' = 0 is (1-x)^2 + (1-d)x^d + (d-2)x^{d+1} = 0 after multiplying by (1-x)^2. For l >= 100 (k = 4) and l >= q(k) (k >= 5), h_k(l) <= C(floor(l/2), k-1) because L_{k-1} <= floor(l/2); the function (floor(l/2)^{k-1}/(k-1)!)^{1/l} is not literally monotone with the floor, but it is dominated by the continuous (x/2)^{(k-1)/x}((k-1)!)^{-1/x}, which decreases for x >= q(k) because q(k)/2 > e(k-1), and agrees with it at the even q(k). For 24 <= l <= 99 at k = 4, h_4(l) is the coefficient b_l of prod x^{a_i}/(1 - x^{a_i}) over the occurrence counts a_i >= 2 of the four variables; the maximum of b_l^{1/l} over all 3,179,669 admissible ordered tuples is the printed one and is unique. g_k(q(k)) <= g_5(48) for all k >= 5: exact for k <= 8, by 60-digit logarithms to k = 200, and by hand beyond k = 9 from ln g_k(q(k)) <= k(k-1)/(3 * 2^{k-1}).

The margins are thin: 0.2 % for k >= 5 and 0.4 % for k = 4.

## The base cases k <= 3 of (b)

AAA is 2-avoidable (Thue); every binary pattern of length >= 6 is 2-avoidable (Roth; Theorem 3.3.3 in [binary-pattern-avoidability](binary-pattern-avoidability.md)). For k = 3 the source cites Cassaigne and Ochem 2006. Against master's records: of the 86,526 patterns on exactly 3 variables of length 12, 86,305 contain a factor that master records as 2-avoidable; **221 do not** (their factors of length <= 7 are all of index 3 or unavoidable). For those, the k = 3 case rests on the literature here. A greedy cover of the 221 by nine length-8 factors (abbcbbab, abbcbbac, abacaaba, abaacaba, abccaccb, abbcabbc, abcbabbc, abbacaab, abcbabaa) is recorded in runs/handoff.out as the target list; whether those nine are 2-avoidable is unknown.

## ABCCBADD (sec. 5 of the source)

The source asks whether some finite k makes every doubled pattern on >= k variables 2-avoidable, and says k >= 5 because ABCCBADD (four variables, doubled) is not 2-avoidable. Confirmed exactly: exhaustive binary backtracking terminates, the longest binary word avoiding ABCCBADD has 93 letters (381,673 nodes), and the witness and both its one-letter extensions are re-checked by an independent matcher. Its square CC makes it 3-avoidable, so mu(ABCCBADD) = 3. The source's other question, whether every doubled pattern is 3-avoidable (open there for 4 and 5 variables), is not addressed here.

## Printed slips (arXiv v1)

1. p. 8: "gamma_40 <= 1.15685" is false (gamma_40 = 1.18197); the value is gamma_48, which is what the next sentence and the conclusion use. No effect on the proof.
2. p. 2: the k = 3 bullet says "binary pattern of length at least 12"; the context requires 3-variable patterns.

## Consequences

- l_{n2} = 3 * 2^{n-1} and l_{nk} = 2^n (k >= 3) for every n >= 1; the n = 1, 2 values agree with acow sec. 3.3.4 (l_{12} = 3, l_{22} = 6, l_{2k} = 4).
- acow Theorem 3.3.5's l_{n2} < 200 * 5^n, and its method limit 4.8473^n recorded in [avoidability-index-bounds](avoidability-index-bounds.md), are superseded by an exact formula.
- The entropy-compression count is a reusable template: any family of doubled patterns whose length forces descents >= d in D and whose occurrence-shape count h(l)^{1/l} is <= c is 2-avoidable once gamma_d * c * sqrt 2 < 2 (over s letters the same count compares gamma_d * c * s^{1/2} with s; this generalisation is stated here, not checked).
