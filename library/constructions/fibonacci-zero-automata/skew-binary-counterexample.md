# The minimal-polynomial hypothesis cannot be dropped: skew binary (canonical system of beta = 2)

```toml
id = "skew-binary-zero-language-counterexample"
kind = "counterexample"
notation = "w_n = 2^{n+1} - 1 (1, 3, 7, 15, ...); U(d_k...d_0) = sum d_i w_i; Z(U,c) words over {-c..c} of value 0"
standing = "independently-proved (theorem); computational-evidence (checks); conjecture (normalisation)"
statement = "U = (2^{n+1}-1) is the canonical numeration system of the Pisot number 2 and L(U) is recognisable, but its characteristic polynomial (X-1)(X-2) is not the minimal polynomial of 2, and Z(U,2) is not recognisable (while Z(U,1) = 0*)."
hypotheses = "none beyond the definitions"
sources = ["acow / acow-ms, section 7.3: Theorem 7.3.8 (canonical system recurrence), Theorem 7.3.9 and Proposition 7.3.11 (hypothesis: characteristic polynomial equal to the minimal polynomial of a Pisot number), Proposition 7.3.10"]
dependencies = ["library/laws/fibonacci-zero-automaton-states.md", "library/constructions/numeration-zero-automata.md (delimiting counterexamples u_n = n+1 and u_n = 2F_n - 1)"]
evidence = ["research/equations-and-constraints/fibonacci-zero-automata/fibzero.py (checks 8 and 9)"]
```

## Relation to #32

[construction:linear-numeration-zero-automaton](../numeration-zero-automata.md) already shows the hypothesis of
Prop 7.3.11 cannot be dropped, with u_n = n + 1 and u_n = 2F_n - 1, where Z(U,1) is not recognisable. The
example here adds two features. First, U is the *canonical* system U_beta of a Pisot number (ACW Thm 7.3.8),
so canonicity together with a Pisot dominant root does not rescue recognisability. Second, the failure depends
on the digit bound: Z(U,1) is recognisable (it is 0*), while Z(U,2) is not. The mechanism is the same as
there: the root 1 carries an undamped digit-sum counter.

## Why this system

ACW Theorem 7.3.8 (source-stated) says the canonical system U_beta satisfies
`u_n = d_1 u_{n-1} + ... + d_n u_0 + 1` where d_beta(1) = d_1 d_2 .... For beta = 2, d_2(1) = 2 (ACW 7.2.1,
source-stated), so u_n = 2 u_{n-1} + 1 with u_0 = 1, i.e. **u_n = 2^{n+1} - 1**. Its minimal homogeneous
recurrence is u_n = 3u_{n-1} - 2u_{n-2}, characteristic polynomial (X - 1)(X - 2); the minimal polynomial
of beta = 2 is X - 2. So the system is canonical for a Pisot number but violates the extra hypothesis of
ACW Theorem 7.3.9 / Proposition 7.3.11.

Its normal representations (computational-evidence, N < 4000): words over {0,1,2} without leading 0 in
which a 2 can occur only as the last nonzero digit (the "skew binary" language; bibliographic lead
E. W. Myers 1983, contents not consulted). This language is recognisable, so of the two hypotheses of
ACW Proposition 7.3.10 it is exactly the zero language that fails.

## Theorem — independently-proved

1. Z(U,1) = 0*.
2. Z(U,2) has infinitely many Nerode classes, hence is not recognisable by a finite automaton.

*State of a prefix.* For f with binary value A = sum d_i 2^i and digit sum s,
`U(f 0^n) = 2^{n+1} A - s`, and `U(fh) = U(f 0^{|h|}) + U(h)`.

*(1)* If w over {-1,0,1} has a nonzero digit, write w = 0^p a v with a = ±1 and |v| = r. Then
`|U(v)| <= w_0 + ... + w_{r-1} = 2^{r+1} - 2 - r < w_r`, so `U(w) = a w_r + U(v) ≠ 0`.

*(2)* Completeness lemma: for digits {0,1,2} and length r the values are all integers in
`[0, 2(2^{r+1} - 2 - r)]`, by induction, since `w_i <= 1 + 2(w_0 + ... + w_{i-1})` (w_0 = 1, w_1 = 3 = 1 + 2,
and 2^{i+1} - 1 <= 1 + 2(2^{i+1} - 2 - i) for i >= 2).
Let `p_m = (-1) 1^m`, m >= 1: A = -2^m + (2^m - 1) = -1 and s = m - 1. A suffix q of length r completes p_m
iff `U(q) = 2^{r+1} + m - 1`; by the lemma such q over {0,1,2} exists once
`2^{r+1} + m - 1 <= 2^{r+2} - 4 - 2r`, i.e. for every large r. For m ≠ m' and q completing p_m,
`U(p_{m'} q) = -2^{r+1} - (m' - 1) + U(q) = m - m' ≠ 0`. So the p_m are pairwise Nerode-inequivalent.

The proof uses only one negative digit; it shows that the window phenomenon of the Fibonacci law fails
because the root 1 of the characteristic polynomial contributes an undamped "digit-sum counter" s to the
state, which suffixes can compensate without bound.

## Checks (computational-evidence)

- Z(U,1) = 0* on all words of length <= 14.
- For m < 40 an explicit completion q of p_m over {0,1,2} is constructed (greedy, top digit first) and
  U(p_m q) = 0 verified.

## Conjecture

Normalisation on {0,1,2} in this system (i.e. addition of skew binary numbers, digit by digit) is not a
rational function. Evidence only: the normal form of 2^k (value 2(2^{k+1} - 2 - k)) is 1^{k+1-t} followed by
a tail of length t growing roughly like log k that encodes k (examples in the investigation log scratch:
k = 10 -> 11111111000, k = 11 -> 111111110200, k = 26 -> 111111111111111111111102000). Non-recognisability
of Z(U,2) alone does not imply it, because ACW Proposition 7.3.10 is only a sufficient condition.
