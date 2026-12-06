# Fibonacci normaliser: explicit letter-to-letter transducer, fibre series and non-sequentiality

```toml
id = "fibonacci-normaliser"
kind = "construction"
notation = "as in fibonacci-zero-automaton-states; nu_K: {0..K}^n -> {0,1}^n same-length normalisation; R_K(g) = number of f in {0..K}^{|g|} with U(f) = U(g)"
standing = "independently-proved (construction correctness, functionality, non-sequentiality, Hankel-rank dimension of R_1); computational-evidence (state counts and agreement with brute force on finite ranges)"
statement = "The pairs (f, nu_K(f)) are recognised by the trim product of the zero automaton Z(F,K) with the two-state automaton of words without 11; it is deterministic on pair letters, so fibre sizes form an N-rational series; nu_1 is neither left- nor right-sequential."
hypotheses = "K >= 1; inputs padded on the left with enough zeros that the normal form fits in the input length"
sources = ["acow / acow-ms, section 7.3.3: Theorem 7.3.9, Proposition 7.3.10, Corollary 7.3.12, Figure 7.4 (manuscript p. 226); section 7.1.1: Lemma 7.1.1 and Proposition 7.1.3 (contrast with integer bases)"]
dependencies = ["library/laws/fibonacci-zero-automaton-states.md"]
evidence = ["research/equations-and-constraints/fibonacci-zero-automata/fibzero.py", "research/equations-and-constraints/fibonacci-zero-automata/run-full.txt"]
```

## Source position

ACW Proposition 7.3.10 (source-stated) obtains the normalisation as the projection of an intersection of
rational relations, so it proves existence of a finite transducer without exhibiting one; Figure 7.4
(source-stated, manuscript p. 226) draws a four-state transducer for the normalisation on {0,1},
"assuming that input and output words have the same length". For integer bases ACW Proposition 7.1.3
(source-stated) gives normalisation as a right subsequential function; the Fibonacci case below shows
that this sequential behaviour does not survive.

## Construction (independently-proved)

States are pairs `(sigma, l)` with sigma a state of the zero automaton of Z(F,K) (window W_K of
[the law](../../laws/fibonacci-zero-automaton-states.md)) and l in {0,1} the last output digit
(initially 0). On input digit f in {0..K} and output digit g in {0,1}:

```
(sigma, l) --f/g--> (sigma . (f - g), g)    allowed iff  not (l = 1 and g = 1)  and  sigma . (f - g) in W_K,
```

accepting iff sigma = (0, y). Trim (accessible and co-accessible).

*Correctness.* A path labelled (f, g), |f| = |g| = n, is accepting iff g has no factor 11 and the
digitwise difference f - g (digits in [-1, K] ⊆ [-K, K]) lies in Z(F,K), i.e. U(f) = U(g). Words over
{0,1} without 11 (leading zeros allowed) represent each integer at most once: after deleting leading
zeros such a word satisfies the criterion of ACW Lemma 7.3.3 (source-stated: d_k...d_0 is normal iff
d_i u_i + ... + d_0 u_0 < u_{i+1} for every i), because the largest value of a suffix d_i...d_0 without 11 is
u_i + u_{i-2} + u_{i-4} + ... = u_{i+1} - 1 by the identities in the non-sequentiality section; and the normal
representation is unique. So the transducer is
functional and outputs exactly the left-padded normal form whenever it fits in n digits, and nothing
otherwise.

*Determinism on pairs.* From a state, the pair (f, g) determines the next state; so the trim product is
a deterministic automaton over the pair alphabet (checked in code; immediate from the formula).

*Inverse map.* The inverse relation is the fibre: for a normal word g, the inputs f with nu_K(f) = g are
the labels of accepting paths whose output projection is g. The value map U (a sum) inverts nu_K on its
image: U(nu_K(f)) = U(f).

## Sizes (computational-evidence)

| K | input alphabet | trim product states | minimal pair-DFA states (Moore) | brute-force agreement |
|---|---|---|---|---|
| 1 | {0,1} | 5 | 4 | all inputs of length <= 14 |
| 2 | {0,1,2} (addition, ACW Cor. 7.3.12) | 20 | 19 | all inputs of length <= 9 |
| 3 | {0,1,2,3} | 43 | 41 | all inputs of length <= 7 |

For K = 1 the minimal pair-DFA has four states, the same number as ACW Figure 7.4 (observed by
counting the figure's states; its edges were not matched one by one here).

## Fibre series (independently-proved form; computational check)

For a word g over {0,1}, let `R_K(g) = #{ f in {0..K}^{|g|} : U(f) = U(g) }` when g has no 11 factor.
Because the trim product is deterministic on pair letters, `R_K(g) = lambda mu(g_1) ... mu(g_n) gamma`
with `mu(g)[q][r] = #{ f : q --f/g--> r }`, lambda the indicator of the initial state and gamma of the
accepting states: R_K is an N-rational series of dimension at most the number of trim states (5 for
K = 1, 20 for K = 2). Checked equal to brute-force fibre sizes for all values representable in length
<= 15 (K = 1) and <= 9 (K = 2).

For K = 1 and g the normal form of N, R_1(g) is the number of ways to write N as a sum of distinct
terms of (u_n) (padding is harmless because u_{|g|} > N). This is the classical
"number of representations as sums of distinct Fibonacci numbers" (bibliographic leads: Klarner 1966;
J. Berstel, "An exercise on Fibonacci representations", 2001 — contents not consulted, relation to this
representation unknown). The Hankel matrix of R_1 over prefixes and suffixes of length <= 6 has rank 4;
since a representation of dimension 5 exists, rank is attained on words of length <= 4, so **the minimal
linear representation of R_1 over Q has dimension exactly 4** (standard reduction argument; Hankel
computation exact over Q).

## Theorem (non-sequentiality of nu_1) — independently-proved

nu_1 (same-length Fibonacci normalisation on {0,1}) is not computable by a sequential transducer reading
most significant digit first, nor by one reading least significant digit first.

*Identities.* `sum_{j=0}^{m} u_{2j+1} = u_{2m+2} - 1` and `sum_{j=0}^{m} u_{2j} = u_{2m+1} - 1` (induction).
Hence `(10)^{m+1}` is the normal form of u_{2m+2} - 1 and `(10)^m 1` that of u_{2m+1} - 1.

*Most significant first.* Let `a_m = 0 1 (01)^m 1` and `b_m = 0 1 (01)^m 0`, length n = 2m + 3. b_m has no
11, so nu_1(b_m) = b_m, starting with 0. Its 1s sit at odd indices 1, 3, ..., 2m+1, so
U(b_m) = u_{2m+2} - 1 and U(a_m) = u_{2m+2}, whose padded normal form is 1 0^{2m+2}, starting with 1.
A left sequential transducer reading the common prefix `0 1 (01)^m` (length 2m+2) can have emitted only a
common prefix of the two outputs, i.e. nothing; after one more letter it emits at most a bounded number
of letters (transition output plus final output), but must produce 2m + 3. Contradiction for large m.

*Least significant first.* Let `c_m = 0 0 1^{2m}` and `d_m = 0 1^{2m+1}` (length 2m + 2, common suffix
1^{2m}). U(1^k) = S_k = u_{k+1} - 2. For k = 2m: u_{2m+1} - 1 has normal form (10)^m 1, so
u_{2m+1} - 2 has normal form (10)^m 0, ending in 0. For k = 2m + 1: u_{2m+2} - 1 = (10)^{m+1}, so
u_{2m+2} - 2 has normal form (10)^m 01, ending in 1. A right sequential transducer reading the common
suffix 1^{2m} from the right must withhold every output digit (the outputs differ in their last digit),
then emit 2m + 2 digits after two more letters: contradiction as before.

Both families are checked by the reference code for m <= 11.

## Open

- Is nu_2 (addition) realised by a transducer with fewer than 19 states if outputs may be longer than
  inputs, or with a different alignment convention? Unknown.
- A closed form for the trim product size as a function of K (5, 20, 43 for K = 1, 2, 3): unknown.
