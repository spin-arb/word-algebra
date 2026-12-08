# Which monoids attain the largest strong periodicity? (with a second reading of the semigroup classification)

Investigation `algebra-and-congruences--sp-monoid-maximisers`, opened 8 December 2026 (run 20261208T133013Z-98ca0d). Draws on library/laws/strong-periodicity-maximisers.md and research/algebra-and-congruences/sp-maximiser-classification/ at c0c494a1. Source: acow (Lothaire II), acow-ms manuscript pp. 137-138 (sec. 4.5.2, strongly m-periodic); only the notion sp comes from the source. g(N) and its maximisers are proved in the library, not in the source.

## Frozen before any run (8 December 2026, before writing code)

**Questions.**
(Q1) Second reading of Steps 0-6 of the sp-maximiser classification (LOG.md of the drawn-on investigation): re-derive every step from the stated lemmas, and record each gap, repair or agreement.
(Q2) Let M(N) = max sp over monoids of order N. The drawn-on record proves M(N) = max_{1<=u<=N} u g(N-u) (g(0) := 1) and computed the closed form 3*4^(k-1), 18*4^(k-2), 2*4^k at N = 3k, 3k+1, 3k+2 (N >= 5) to N = 1000. Prove the closed form for all N >= 5.
(Q3) Which monoids attain M(N)?

**Hypothesis C (Q3), stated before any computation.** For N >= 5 the group of units of a maximising monoid has order u in U(N) = {2, 3} (N = 0 or 1 mod 3), {2} (N = 2 mod 3), and the monoid is Z_u placed with trivial action on top of a semigroup maximiser of order N - u (law.strong-periodicity-maximisers). Predicted numbers of isomorphism classes: 2k - 1 at N = 3k; 2(k-1) + (k-1) + 2(k-1)(k-2) = (k-1)(2k-1) at N = 3k+1; 1 at N = 3k+2 (k >= 2 in the first two forms, k >= 1 in the last). Small cases N <= 4 to be read off the enumeration.

**Method.** (1) Written proofs (Q1-Q3), only steps re-derived here count. (2) An enumerator written for this investigation (`menum.c`), independent of enum2.c and complete.c: every labelled monoid table on {0..N-1} with 0 the identity, for N <= 7 (N = 7 only if its run finishes within the budget), with sp computed by a longest-path search over suffix-product sets, and maximisers reduced up to isomorphism. (3) Python cross-check (`check.py`): an independent naive sp on every reported maximiser, the closed form against the recursion for N <= 3000, and Hypothesis C's stacks built and measured for N <= 15.

**Decision rules.** Enumeration is accepted only if its labelled monoid counts for N <= 5 equal the counts of labelled tables with an identity at 0 derived from enum2.c output (all tables with some identity, re-labelled; computed independently in check.py). Any monoid with sp > M(N), or with sp = M(N) not isomorphic to a predicted stack, refutes C at that order and is recorded, not filtered. Agreement is computational evidence for that order only.

**Budget.** This lease (to 16:33Z). No web sources (the questions are not in the source).

## Q1. Second reading of the classification proof (Steps 0-6), 8 December 2026

Read against research/algebra-and-congruences/sp-maximiser-classification/LOG.md at c0c494a1. Every step was re-derived here from the stacking lemmas, the ideal inequality and the J-class bound of law.semigroup-finiteness-conditions. **Verdict: the proof stands; no step fails and no correction to the record's statement is needed.** Notes, each a clarification rather than a repair:

- **Step 0.** "A part 2 next to 4 loses strictly" is true by re-splitting 2 + 4 as 3 + 3 (16 > 12), not by merging (f(6) = 12 = 2 f(4)). The exchange list is otherwise exact. Check K2 enumerates every composition multiset for 3 <= N <= 30 and finds exactly the predicted optimal ones. The step "r + s is a part of an optimal composition" uses g(m) = the value of an optimal composition of m, with g(0) = 1, g(1) = f(1), g(2) = f(2); m in {1, 2} is then excluded because it would put a part 1 or 2 into an optimal composition of N >= 3.
- **Step 1.** (1a) re-derived: T ⊋ T^2 ⊋ ... ⊋ T^(r+1) = 0 with |T| = r + 1 forces |T^i \ T^(i+1)| = 1, and T^i \ T^(i+1) = {a^i} follows by induction from T = {a} ∪ T^2. (1b) needs, in addition to the J-class bound, that K = I \ J is an ideal of S: if x in K and s x in J for some s in S^1, then J <=_J x with x in I, and maximality of J in I puts x in J. The record uses this silently; it holds. J contains an idempotent because every element of I lies J-below an idempotent of I and J is maximal. (1d) re-derived from the greedy block proof of the ideal inequality: if a factor x_i...x_j lies in the ideal, so does the prefix x_1...x_j, so each block minus its last letter is an avoiding sequence of the Rees quotient; tightness forces every block to have full length and the last letter of each block to lie in K (a G-letter after G-letters stays in G).
- **Step 2.** "Every maximal avoiding sequence of K begins and ends with b" is the same block argument at the top of K: the first and last blocks consist of r' letters outside the lower ideal whose exponents sum to at most r', so each is b. Agreed.
- **Step 3.** Agreed. c_0 != e because T_0 is a non-empty avoiding run (s - 1 >= 1); primality of s (s in {2, 3}) makes c_0 a generator.
- **Step 4.** Agreed. The parenthetical "(if c were in K, ...)" is not needed: c = c e = a^r alpha = alpha^(r+1) holds directly because c lies in I and e is the identity of I.
- **Step 5.** Lemma H re-derived: positions in different G-separated stretches have distinct prefix values, and within a stretch a value repeats only at exponent gaps that are positive multiples of o and at most r, so it occurs at most floor(r/o) + 1 times. For o >= 2 and r >= 1, floor(r/o) < r, so the bound is strict. The factorisation sp(S) <= sp(K) sp(H) holds with sp(K) := 1 when K is empty. Check K6 rebuilds H(r, s, alpha) independently for 1 <= r <= 6, 1 <= s <= 7 and finds the bound and the equality case exactly.
- **Step 6 and counts.** Agreed; the layer sequence is recovered from intrinsic data (I, J, K). Check K3 builds every predicted stack for N <= 12 with its own builders and sp routine and finds sp = g(N).

What this second reading does not do: re-run the constrained completion search (`complete.c`), or check the order-6 uniqueness beyond the first reading's search.

## Q2. Proof of the monoid closed form (written here, 8 December 2026)

M(N) = max_(1 <= u <= N) u g(N - u), g(0) := 1 (drawn-on record, Corollaries; re-derived in Q3 below).

**Lemma G.** g(n + 3) >= 4 g(n) for all n >= 0, with equality iff n = 0 or n >= 3. *Proof.* g(3) = 4, g(4) = 6 > 4, g(5) = 9 > 8, and for n >= 3 the closed form of g (law.semigroup-finiteness-conditions, proved in the second reading) gives g(n + 3) = 4 g(n). ∎

**Step A (u <= 4).** For 5 <= u <= N, (u - 3) g(N - u + 3) >= 4 (u - 3) g(N - u) > u g(N - u), since 4(u - 3) > u iff u > 4. So no u >= 5 attains the maximum. Also 4 g(N - 4) <= g(N - 1) for N >= 4 by Lemma G, so u = 4 never beats u = 1.

**Step B (compare u = 1, 2, 3).** N = 5: the values for u = 1..5 are 6, 8, 6, 4, 5, so M(5) = 8 = 2·4, attained only at u = 2. For N >= 6, N - 3 >= 3 and the closed form of g applies to g(N - 1), g(N - 2), g(N - 3):

| N | u = 1 | u = 2 | u = 3 | max |
|---|---|---|---|---|
| 3k (k >= 2) | g(3k-1) = 9·4^(k-2) | 2 g(3k-2) = 12·4^(k-2) | 3 g(3k-3) = 12·4^(k-2) | 3·4^(k-1), at u in {2, 3} |
| 3k+1 (k >= 2) | g(3k) = 16·4^(k-2) | 2 g(3k-1) = 18·4^(k-2) | 3 g(3k-2) = 18·4^(k-2) | 18·4^(k-2), at u in {2, 3} |
| 3k+2 (k >= 2) | g(3k+1) = 24·4^(k-2) | 2 g(3k) = 32·4^(k-2) | 3 g(3k-1) = 27·4^(k-2) | 2·4^k, at u = 2 only |

u = 4 is at most the u = 1 value, which is strictly below the maximum in every row. ∎

**Theorem M (closed form, proved).** For N >= 5, M(N) = 3·4^(k-1), 18·4^(k-2), 2·4^k at N = 3k, 3k+1, 3k+2, and the units group of any maximiser has order u in U(N) = {2, 3} (N = 0, 1 mod 3) or {2} (N = 2 mod 3). For N <= 4, M(N) = 1, 2, 3, 4 with u in {1}, {2}, {3}, {1, 2, 4}. Hence M(N)/g(N) = 3/4 at N = 0, 1 mod 3 and 8/9 at N = 2 mod 3 (N >= 6).

## Q3. Which monoids attain M(N) (written here, 8 December 2026)

**Bound (re-derived).** S a monoid of order N with group of units U, |U| = u. In a finite monoid xy in U forces x, y in U, so S \ U is an ideal (empty iff S = U), and S / (S \ U) = U^0. sp(U^0) = u: an avoiding sequence of U^0 avoids 0 and has distinct prefix products in U other than 1, so it has length <= u - 1, and listing the elements of U as prefix products attains u - 1. The ideal inequality gives sp(S) <= u sp(S \ U) <= u g(N - u) <= M(N). Lemma (a) (U on top of a semigroup maximiser of order N - u, trivial action) has sp = u g(N - u), so M(N) is attained.

**Theorem C (proved for N >= 5).** For N >= 5 a monoid S of order N has sp(S) = M(N) iff S is isomorphic to Z_u placed with trivial action on top of a semigroup maximiser K of order N - u (a trivial-action stack of optimal pairs, law.strong-periodicity-maximisers), with u in U(N).

*Proof.* Equality forces u in U(N) (Theorem M), so u in {2, 3} is prime and U = Z_u; it forces sp(K) = g(N - u) with K = S \ U, and N - u >= 3 (N >= 5 and u = 3 only when N = 0, 1 mod 3, i.e. N >= 6). So K is a stack whose top layer is a chain b, ..., b^(r'), and Step 2 of the classification applies to K: b is the only element of K outside K^2, every k in K has the forms b k~ and k~' b with k~, k~' in K, and every maximal avoiding sequence of K begins and ends with b. The ideal inequality for K in S is tight, so by the block argument (Q1, Step 1 (1d)) some maximal avoiding sequence of S is T_0 k_1 T_1 ... with T_0 a run of u - 1 >= 1 unit letters with product c_0 != 1, and c_0 k_1 the first letter of a maximal sequence of K, hence c_0 k_1 = b. If k_1 != b, c_0 k_1 = (c_0 b) k~ lies in K^2, which misses b; so c_0 b = b. c_0 generates U (u prime), so x b = b for all x in U. The right-hand block form gives b x = b. Then x k = x b k~ = b k~ = k and k x = k for every k in K, x in U: S is lemma (a), U on top of K with trivial action. The converse is lemma (a). ∎

**Isomorphism classes.** U and K are intrinsic, so distinct (u, layer sequence of K) give non-isomorphic monoids. Counting with the class numbers of law.strong-periodicity-maximisers (1, 2j, j + 2j(j-1) at orders 3j, 3j+1, 3j+2):
- N = 3k (k >= 2): u = 2 over order 3(k-1)+1, 2(k-1) classes; u = 3 over order 3(k-1), 1 class; total 2k - 1.
- N = 3k+1 (k >= 2): u = 2 over order 3(k-1)+2, (k-1) + 2(k-1)(k-2) classes; u = 3 over order 3(k-1)+1, 2(k-1) classes; total (k-1)(2k-1).
- N = 3k+2 (k >= 1): u = 2 over order 3k, 1 class. So the maximising monoid is unique at N = 2 mod 3.
Values N = 5..16: 1, 3, 3, 1, 5, 10, 1, 7, 21, 1, 9, 36 (check K4).

**Corollaries.** Every maximising monoid of order N >= 5 is commutative, its idempotents are the identities of its group layers and form a chain, and it is not a group. For N <= 4 (by enumeration, K5, not by this proof) the maximisers are again exactly "any group of order u in argmax on top of a semigroup maximiser of order N - u": the trivial monoid; Z_2; Z_3; and at N = 4 five classes, Z_4, Z_2 × Z_2, Z_2 over Z_2, Z_2 over the null semigroup {a, 0}, and K(2,1) with an identity adjoined.

**What this leaves open.** Whether the uniform statement (any group U of order u in argmax M on top of a semigroup maximiser) has a single proof for all N; for N >= 5 the groups are forced cyclic of prime order by arithmetic, which is what the proof uses.

## Runs (8 December 2026, after the freeze)

- `menum N M(N)` for N = 1..6 (runs/mN.txt, runs/mN.err): labelled monoid counts 1, 2, 11, 156, 4122, 208672; maxima 1, 2, 3, 4, 8, 12 = M(N). The acceptance rule is met: for N <= 5 the counts equal the identity-at-0 tables among enum2.c's output (1, 2, 11, 156, 4122, computed in a one-off script over enum2's tables).
- `check.py runs` (runs/check-output.txt): K1-K6 pass. K5: N = 5, 6 maximisers up to isomorphism are exactly Hypothesis C's 1 and 3 classes. For N <= 4 the frozen rule was only "read off"; after seeing 1, 1, 1, 5 classes, a prediction "any group of order u in argmax on top of a semigroup maximiser of order N - u" was added to K5 and matches all four orders. That small-order comparison was written after the counts were seen.
- Order 7, 8 December 13:59-15:50Z: `menum 7 18 j 4`, j = 0..3 (job split on the first three cells, added after the freeze for speed; the N = 6 split counts 43165 + 34518 + 75751 + 55238 = 208672 reproduce the serial count). The full run did not finish within the time allotted to it. **Reduction used (written after the freeze, stated here):** a transposition of two labels v, w not in {0, 1} maps the labelled monoids with t[1][1] = v bijectively onto those with t[1][1] = w, preserving sp and isomorphism class. So the monoids with t[1][1] in {0, 1, 2} already contain every isomorphism class and every sp value. At 15:47Z all four jobs were inside t[1][1] = 4, so the regions t[1][1] in {0, 1, 2, 3} were complete; stdout was flushed through the debugger and the lines with t[1][1] < 4 saved as runs/m7.txt (486 tables with sp >= 18: 60, 150, 138, 138 in the four regions; the partial region 4 also showed 138). No table had sp > 18. check.py K5: the 486 maximisers fall into exactly the 3 predicted isomorphism classes (Z_2 over K(2,3); Z_3 over K(1,3); Z_3 over K(2,2), in the layer notation chain r over Z_s). The implied total of labelled maximisers is 60 + 150 + 5·138 = 900, which equals 6!/|Aut| summed over the three predicted classes (360 + 180 + 360).
