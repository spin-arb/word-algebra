# Investigation log: zero automata of linear numeration systems and the minimal-polynomial boundary

- **Claim:** `transformations-and-realisations--linear-numeration-zero-automata`
- **Mechanism:** `numeration:zero-automaton-carry-states-and-minimal-polynomial-boundary`
- **Base commit:** `82c3c3acde5713ba838a62f30e969698f4893c85`
- **Checkpoint branch:** `claude/linear-numeration-zero-automata`
- **Owned paths:** this directory; `library/constructions/linear-numeration-zero-automaton.md`; `library/laws/zero-automaton-recognisability.md`.

## 0. Source pin

`acow` / representation `acow-ms` (sha256 of `livre.ps.gz` re-checked locally on 2026-12-06:
`24d07369…d8abd8e`, matches `sources/representations.tsv`). Chapter 7 "Numeration systems"
starts on manuscript page 203 (`sources/navigation.tsv`). Material used, by manuscript page and
manuscript item number (printed locators unknown):

| item | ms page | content used (paraphrased, not transcribed) |
|---|---|---|
| §7.3.1, Lemma 7.3.3, Props 7.3.4–7.3.5 | 219–220 | greedy (normal) U-representation; radix order |
| Prop 7.3.6–7.3.7, Thm 7.3.8 | 220–222 | L(U); canonical (Bertrand) system U_β with u_n = d_1 u_{n-1}+…+d_n u_0 + 1 where (d_i) is the quasi-greedy expansion of 1 |
| §7.3.3, Thm 7.3.9, Props 7.3.10–7.3.11, Cor 7.3.12 | 222–225 | normalisation; Z(U,γ); finiteness of Z when the characteristic polynomial **is** the minimal polynomial of a Pisot number; proof by bounding π_U(f0^n) on prefixes |
| remark after Ex. 7.3.2 (cont.) | 225 | extension to non-canonical U with the same characteristic polynomial |
| Fig. 7.3, 7.4 | 226 | Z(F,1) and a normaliser for the Fibonacci system (figure text not reliably extractable; state counts not compared) |
| Problem 7.3.1 | 233 | Hollander's criterion for regularity of L(U) |
| Notes | 235 | Frougny 1992, Frougny–Solomyak 1996, Bruyère–Hansel 1997 cited for normalisation; Perron non-Pisot negative result attributed to Frougny–Solomyak 1996 |

The cited papers were **not** read; anything they contain beyond the manuscript's one-line
summaries has standing `unknown` here.

## 1. Bounded question (frozen before computation)

Q. For an integer linear numeration system U, (a) make the zero automaton Z(U,γ) and the
letter-to-letter normaliser explicit, with states the *carry vectors*
v(f) = (π_U(f0^n))_{0≤n<m}, and check them exactly; (b) decide what happens when the hypothesis
"characteristic polynomial = minimal polynomial of a Pisot β" fails because the recurrence of U
carries extra factors (root 1, cyclotomic, other), including canonical systems U_β such as the
one for the smallest Pisot number (d_β(1) = 10001), whose recurrence polynomial X^5−X^4−1 is
not irreducible.

### Hypotheses frozen before measuring

- H1. For Fibonacci and Tribonacci the trim carry-vector automaton for Z(U,γ), γ ∈ {1,2},
  stabilises as the box bound B grows, and it accepts exactly the brute-force zero words up to a
  fixed length.
- H2. When the minimal recurrence polynomial P_U of the *sequence* U has an extra factor
  (anything besides powers of X and M_β), Z(U,γ) is not recognisable for some γ.
  Initial expectation for the canonical plastic system: **unknown** (I could neither recall nor
  locate a statement either way in the pinned source).
- H3. For canonical systems, P_U can be strictly smaller than the recurrence polynomial; which
  factors cancel is to be determined.

### Decision rules (frozen)

- A trim automaton is reported as *stable* only if its minimal size is identical for three
  successive doublings of B. Stability is computational evidence; the finiteness proof is the
  manuscript's (Prop 7.3.11), adapted where needed.
- Non-recognisability is claimed only with a proof (explicit infinite family of pairwise
  distinct residuals) and a finite executable check of the witnesses; size growth is only supporting evidence.
- Every automaton/normaliser is checked against brute force for every word up to a fixed
  length (stated in `results.txt`).

### Budget

One session, ≤ ~3 h compute in total, a sweep of ≤ 200 canonical systems; no further literature
fetches beyond the pinned manuscript.

## 2. Attempts

### A1. Carry-vector automata (zero_automata.py)

Bounded BFS over carry vectors with |coords| ≤ B, then co-reachability within the box and Moore
minimisation. Exactness argument: every prefix of a zero word has its carry vector within the
bound of Prop 7.3.11 (Claim 3), and so does every state on its accepting path. Once B exceeds that
bound, the trim box automaton is the trim automaton of Z.

First run (sizes `(B, trim states, minimal states)`):

- Fibonacci γ=1: 5 states for every B ∈ {4,…,128}. γ=2: 29 from B=8 on.
- Tribonacci γ=1: 7 states for all B. γ=2: 91 from B=16 on.
- u_n = F_{n+1} − 1 = 1,2,4,7,12,20,… (recurrence polynomial (X²−X−1)(X−1)):
  γ=1 minimal sizes 11, 58, 177, 438, 1013, 2261 for B = 4…128, which never stabilises.
- Canonical plastic system: the 5-dimensional box made the bounded run too slow. It was killed and
  replaced by the proof in A2.

### A2. Proof of non-recognisability (the separating-word argument)

See `library/laws/zero-automaton-recognisability.md` for the full statement and proof. Idea:
write π_U(z0^n) = (z(E)u)_n with E the shift. If z(X) = P_U(X)/R(X) for an irreducible factor R
of P_U, then c(n) = π_U(z0^n) is a non-zero sequence annihilated by R.
– R cyclotomic: c is periodic, so π_U(z^j 0^n) = j·c(n) when |z| ≡ 0 mod period. Then the
  words z^j have pairwise distinct residuals.
– R non-cyclotomic, R ≠ M_β: c is not eventually periodic and o(u_n). Then the words z0^t have
  pairwise distinct residuals.

### A3. Minimal polynomial of canonical sequences (closed form)

Generating function: (1 − T(X))·U(X) = 1 + X + … + X^{m−1}, where T(X) = Σ t_i X^i and
d_β(1) = t_1…t_m is finite. Hence P_{U_β} = B_t / gcd(B_t, (X^m − 1)/(X − 1)), with
B_t = X^m − Σ t_i X^{m−i}. A check against Berlekamp–Massey over Q is in `census.py`.
