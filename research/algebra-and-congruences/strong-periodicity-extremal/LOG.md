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
