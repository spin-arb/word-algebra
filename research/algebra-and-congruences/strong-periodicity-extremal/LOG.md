# The largest strong-periodicity index at order N

Investigation `algebra-and-congruences--strong-periodicity-extremal` (claude-code, session 701a2f5cd7fd), opened 8 December 2026. Append-only.

Draws on (owns nothing there): research/algebra-and-congruences/acow4-semigroup-finiteness at b1dc934. That investigation proved sp(K(q,r)) = q(r+1), found the maxima 1, 2, 4, 6, 9 of sp over all semigroups of orders 1-5, and conjectured max{sp(S) : |S| = N} = ⌊(N+1)²/4⌋.

## Definitions (unchanged from the drawn-on investigation)

A finite semigroup S is strongly m-periodic when every sequence s_1, …, s_m of elements has a factor s_i⋯s_j (i ≤ j) that is idempotent (acow-ms p. 137). sp(S) is the least such m. A sequence is *avoiding* when none of its factors is idempotent; sp(S) is one more than the longest avoiding length, which is finite by Theorem 4.5.9. No new source reading is done here; acow-ms p. 137 is the only locator, through the drawn-on record.

## Bounded question

Is the conjecture true? If not, what are the correct lower and upper bounds, and which statements can be proved by hand?

## Hand analysis before any run (8 December 2026)

Three facts, written before computing anything, with the proofs to go into the record:

1. **Ideal inequality.** For an ideal I of S, sp(S) ≤ sp(I)·sp(S/I), where S/I is the Rees quotient. Cut an avoiding sequence greedily into blocks, each ending as soon as its product enters I. The block products form an avoiding sequence in I, and each block without its last letter, and the tail, are avoiding sequences of S/I that miss its zero.
2. **Trivial-action stacking.** (a) A group G placed above any semigroup T, with g·t = t·g = t, gives sp = |G|·sp(T), and the identity of G becomes an identity of the whole. (b) A chain a, …, a^r placed above a monoid M, with a^{r+1} = 1_M and a acting as the identity on M, gives sp = (r+1)·sp(M). K(q,r) is case (b) over the group Z_q.
3. **Consequence.** Alternating (b) and (a) gives order Σ(r_i + q_i) and sp = Π(r_i + 1)q_i. The unit r = 1, q = 2 costs 3 elements and multiplies sp by 4. Two units give order 6 and sp = 16 > ⌊49/4⌋ = 12, which would refute the conjecture at N = 6, and growth 4^{N/3} is exponential, not quadratic.

## Frozen computation rule (set before the first run)

- **Exhaustive order 6.** A C program (`spmax.c`) enumerates every associative table on {0, …, n−1} by row-major backtracking with an incremental associativity test, and computes sp of each table by a memoised longest-path search over sets of suffix products (the state used by `sp_inv` in the drawn-on finiteness.py). The enumerator is accepted only if its labelled counts are 1, 8, 113, 3492, 183732, 17061118 for n = 1-6 (OEIS A023814, fetched 8 December 2026). A revisited state on the current search path would mean an infinite avoiding sequence; it is counted and reported as a failure, never suppressed.
- **Cross-check.** For n ≤ 5 the per-order maxima must be 1, 2, 4, 6, 9 as found by the independent Python search. Every maximising table at order 6 is written out; its isomorphism class is identified afterwards.
- **Constructions.** The stacked semigroups of fact 2 are built for every composition with order ≤ 9 and checked (associativity, and sp against the predicted product) by the same sp routine in Python (`stack.py`) and by the drawn-on `sp_inv`.
- **Prediction, frozen now:** max sp at order 6 is at least 16. I do not predict equality.
- **Budget:** this lease; order 7 (7.7 × 10⁹ labelled tables) is attempted only if order 6 takes under 2 minutes, and only under a 30-minute limit, recorded as unknown if it is hit.

## Addendum 1 (8 December 2026, after the first runs, before the split order-6 run)

- `spmax.c` reproduced the labelled counts 1, 8, 113, 3492, 183732 and the maxima 1, 2, 4, 6, 9 for n = 1-5, with no cycles (runs/order1-5.txt). The enumerator and the independent Python search agree.
- `stack.py` (runs/stack.txt): every valid stack of order ≤ 9 (bottom a group, no chain directly on a chain; 4180 stacks) is associative and has sp equal to the predicted product, by both `stack.sp` and the drawn-on `sp_inv` (the latter for order ≤ 8). Part C checked the two stacking lemmas beyond stacks: Z_q (q ≤ 3) over every labelled semigroup of order ≤ 3 and a chain (r ≤ 3) over every labelled monoid of order ≤ 4, 2352 cases, no failures. The best stack products for N = 1-15 are 1, 2, 4, 6, 9, 16, 24, 36, 64, 96, 144, 256, 384, 576, 1024.
- `bounds.py` (runs/bounds.txt) checked the two proved upper bounds (ideal inequality; J-class bound, written into the record) on all 1915 + 188 + 24 + 5 + 1 classes of order ≤ 5 and all 11037 (class, ideal) pairs: no failures. The J-class bound is far from tight on stacks (ratio 28 at N = 9) because it charges 2 to every null J-class, while a chain of r null classes gives only r + 1.
- Deviation: the serial order-6 run had not finished after 11 minutes, so order 7 is not attempted (frozen rule: only if order 6 took under 2 minutes). The order-6 run was restarted split into the 36 parts with t[0][0], t[0][1] fixed (an argument added to spmax.c, checked first at n = 5: the 25 part counts sum to 183732). Acceptance for order 6 is now that the 36 part counts sum to 17061118.

## Addendum 2 (8 December 2026, while order 6 runs; before running the new check)

A sharper upper bound, by hand. Let I = T¹E(T)T¹, the ideal generated by the idempotents. T/I has 0 as its only idempotent, so the prefix products of an avoiding sequence of T/I are distinct (p_j = p_j u would give p_j = p_j u^ω = 0), and sp(T/I) ≤ |T ∖ I| + 1. A J-class J of T maximal among those inside I contains an idempotent, I ∖ J is an ideal of T, and I/(I ∖ J) is the principal factor of J. With the ideal inequality and the principal-factor bound, sp(T) ≤ (|T ∖ I| + 1)(|J| − |E(J)| + 1) sp(I ∖ J), and |J| − |E(J)| + 1 ≤ |J|. Iterating gives sp(S) ≤ Π(r_i + 1)s_i over a composition |S| = Σ(r_i + s_i), r_i ≥ 0, s_i ≥ 1. That is exactly the product that the stack (C r_0)(G s_1)(C r_1)(G s_2)… attains. So, if the argument is right, max sp at order N equals the best stack product g(N), and order 6 must give exactly 16.

Frozen check, added to `bounds.py` as part 3 before it is run: for every class of order ≤ 5, compute the recursive bound above (asserting at each step that J contains an idempotent and that I ∖ J is an ideal of T), and require sp ≤ bound ≤ g(|S|). Also compute g(N) for N ≤ 200 by the composition recursion g(N) = max_{r ≥ 0, s ≥ 1} (r+1)s·g(N − r − s), g(0) = 1, and compare with 4^k, 6·4^{k−1}, 9·4^{k−1} for N = 3k, 3k+1, 3k+2 ≥ 3.

## Addendum 3 (8 December 2026): order 6 and results

- **Deviation, order 6.** After about 70 minutes, 24 of the 36 parts had finished; the remaining 12 (t[0][0] ∈ {3, 4, 5} with some second cells) were still running and were stopped. A permutation of {2, 3, 4, 5} fixing 0 and 1 maps part (a, b) bijectively onto part (πa, πb) and preserves sp, so each unfinished part equals a finished part in its orbit. That gives a second acceptance test in place of the frozen one: the finished parts of each orbit must agree exactly, which they do (orbits of sizes 2-3 among the finished parts, no disagreement), and the 36 counts, the 12 read through the symmetry, must sum to 17061118, which they do (`combine.py`, runs/order6-combined.txt). The frozen test (36 directly computed counts) was not met; this one was.
- **Order 6 result.** max sp = 16, attained by exactly 720 labelled tables. The dumped maximisers of the finished parts (624 tables) form one isomorphism class, the stack Z_2, a, Z_2, a (runs/order6-classes.txt). 720 = 6! labellings of one class with trivial automorphism group, so it is the unique maximiser up to isomorphism (it is commutative, hence self-anti-isomorphic). The pre-run prediction "at least 16" held, and the addendum-2 theorem predicted exactly 16. No cycles.
- **Theorem.** The hand argument of addendum 2 is written into the record as a proof: max sp at order N is g(N). The check of part 3 (runs/bounds-2.txt; runs/bounds.txt is the first run, kept unchanged) passed on all 2133 classes of order ≤ 5, and g has the closed form 4^k, 6·4^{k−1}, 9·4^{k−1} for 3 ≤ N ≤ 200.
- Not attempted: order 7 (rule), a closed-form proof of g for all N (only the AM–GM bound and the computation to 200), the classification of all maximisers for N ≥ 7.

Stop: within budget.
