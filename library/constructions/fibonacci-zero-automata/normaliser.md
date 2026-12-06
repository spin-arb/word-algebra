# Fibonacci normalisation: minimal letter-to-letter normalisers, the source figures, and two-sided non-sequentiality

```toml
id = "fibonacci-normaliser-minimality-and-sequentiality"
kind = "construction"
notation = "as in construction:linear-numeration-zero-automaton; nu_K: {0..K}^n -> {0,1}^n same-length normalisation (inputs left-padded so the normal form fits); pair-DFA = the normaliser read as a deterministic automaton over letters (f,g)"
standing = "independently-proved (non-sequentiality in both reading directions; dimension bound); observed (figure comparisons on the rendered manuscript page); computational-evidence (minimal sizes)"
statement = "The trim normaliser of #32 is deterministic over pair letters; Moore-minimised it has 4, 19, 41 states for K = 1, 2, 3 (4 = ACW Figure 7.4), equal to the minimal dimensions of the representation-count series on no-11 words found in #32; nu_1 is neither left- nor right-sequential."
hypotheses = "K >= 1"
sources = ["acow / acow-ms, section 7.3.3: Theorem 7.3.9, Proposition 7.3.10, Corollary 7.3.12, Figures 7.3 and 7.4 (manuscript p. 226, inspected on a local 110-dpi rendering of PostScript page ordinal 236); section 7.1.1: Proposition 7.1.3 (integer bases: right subsequential)"]
dependencies = ["library/constructions/numeration-zero-automata.md (normaliser construction and correctness)", "library/laws/numeration-representation-counts.md (series and its minimal dimensions)", "library/laws/fibonacci-zero-automaton-states.md"]
evidence = ["research/equations-and-constraints/fibonacci-zero-automata/fibzero.py (checks 4-7, 10)", "research/equations-and-constraints/fibonacci-zero-automata/run-full.txt"]
```

## The source figures (observed)

The pinned text conversion garbles Figures 7.3 and 7.4, and #32 records their counts as unknown. A local
raster rendering of the pinned PostScript (manuscript p. 226) is legible:

- **Figure 7.3** (Z(F,1)) has five states. With the carry states of
  [the law](../../laws/fibonacci-zero-automaton-states.md) it is, edge for edge:
  (0,0) loops on 0; (0,0) -1-> (1,2) -(-1)-> (1,1); (1,1) -0-> (1,2); (1,1) -(-1)-> (0,0); and the mirror
  (0,0) -(-1)-> (-1,-2) -1-> (-1,-1) -0-> (-1,-2), (-1,-1) -1-> (0,0). The initial and final state is (0,0).
- **Figure 7.4** (normalisation on {0,1}, same-length convention) has four states. That is the number of
  states of the Moore-minimised pair-DFA below for K = 1. Its edge labels were not matched one by one.

## Minimal pair-DFAs (computational-evidence)

The normaliser of #32 (carry state x last output digit, trimmed) is deterministic over pair letters: the
next state is a function of (state, f, g). Moore minimisation over the pair alphabet gives:

| K | trim product states (agrees with #32) | minimal pair-DFA states | brute-force agreement of the transducer |
|---|---|---|---|
| 1 | 5 | 4 | all inputs of length <= 14 |
| 2 (addition) | 20 | 19 | all inputs of length <= 9 |
| 3 | 43 | 41 | all inputs of length <= 7 |

**Bound (independently-proved).** Summing a deterministic pair-DFA over the input letter gives a linear
representation of the fibre-count series g -> #{f : (f,g) accepted} whose dimension is the number of
states. So the minimal dimension of r_K restricted to no-11 words is at most the minimal pair-DFA size.
#32 computed those minimal dimensions as 4, 19, 41. Here the Hankel rank of the K = 1 series is
independently 4. So **the bound is attained for K = 1, 2, 3** (observation). Whether equality holds for
every K is unknown.

## Theorem (nu_1 is not sequential in either direction) — independently-proved

#32 states without proof that the normaliser is not left-sequential. The full statement with proof:
nu_1 is computed by no sequential transducer reading the most significant digit first, and by none
reading the least significant digit first. Contrast ACW Proposition 7.1.3: in an integer base,
normalisation is right subsequential.

*Identities.* `sum_{j=0}^{m} u_{2j+1} = u_{2m+2} - 1` and `sum_{j=0}^{m} u_{2j} = u_{2m+1} - 1` (induction).
Hence `(10)^{m+1}` is the normal form of u_{2m+2} - 1 and `(10)^m 1` that of u_{2m+1} - 1. A 0/1 word without
11 satisfies ACW Lemma 7.3.3, because its largest suffix value from a 1 at index i is
u_i + u_{i-2} + ... = u_{i+1} - 1. So such a word is the normal form of its value.

*Most significant digit first.* Let `a_m = 0 1 (01)^m 1` and `b_m = 0 1 (01)^m 0`, both of length
n = 2m + 3. b_m has no 11, so nu_1(b_m) = b_m starts with 0. Its 1s sit at the odd indices 1, ..., 2m+1,
so U(b_m) = u_{2m+2} - 1. Then U(a_m) = u_{2m+2}, whose padded normal form 1 0^{2m+2} starts with 1.

Suppose a left sequential transducer computes nu_1. After reading the common prefix `0 1 (01)^m` it can
have emitted only a common prefix of the two outputs, which is empty. One more letter yields at most a
bounded number of output letters (one transition output plus one final output), but n = 2m + 3 are
needed. This is a contradiction for large m.

*Least significant digit first.* Let `c_m = 0 0 1^{2m}` and `d_m = 0 1^{2m+1}`. Both have length 2m + 2 and
the common suffix 1^{2m}. Since U(1^k) = u_{k+1} - 2:

- k = 2m: u_{2m+1} - 2 has normal form (10)^m 0, ending in 0;
- k = 2m + 1: u_{2m+2} - 2 has normal form (10)^m 01, ending in 1.

A right sequential transducer reading 1^{2m} from the right must withhold all output, because the
two outputs already differ in their last digit. It must then produce 2m + 2 digits from two more
letters, a contradiction.

Both families are checked by `fibzero.py` for m <= 11.

*Consequence.* Fibonacci normalisation is rational (ACW Theorem 7.3.9) and letter-to-letter after
padding, but whichever direction it is read in, it needs a non-deterministic (unambiguous) transducer. A carry can travel arbitrarily far towards the most significant end (a_m), and the low
digits can depend on the far top (c_m, d_m).

## Open

- A closed form for the minimal pair-DFA size as a function of K (4, 19, 41 for K = 1, 2, 3).
- Whether equality with the minimal series dimension holds for every K.
