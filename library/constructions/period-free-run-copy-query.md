+++
id = "construction.period-free-run-copy-query"
kind = "construction"
notation = "T[0,N) is a finite word with random-access letter equality; Q=T[j,j+L), 0<=j<N and 1<=L<=N-j. Positions are zero-based, intervals half-open, and earlier occurrences may overlap the query. A period p of X satisfies X[k]=X[k-p] for p<=k<|X|."
standing = "independently-proved (elementary query reduction and cost bound below; no second reader); computational-evidence (exhaustive binary texts through length 9 and the explicit Fibonacci example)"
statement = "From T,j,L alone, an internal least-period square followed by a period-breaking letter can be found by finite enumeration. If one exists, indexing its period's genuine run right boundaries and verifying candidates finds every earlier occurrence of Q. No earlier position, period, matching cut, slope or phrase boundary is an input. If no witness exists, the answer is uncertified, not an assertion that no earlier copy exists."
hypotheses = ["Finite explicit text T with letter equality and a supplied nonempty query interval (j,L)", "Completeness certificate: Q contains a suffix-square-and-break witness (p,delta), 1<=p, 2p<=delta<L, whose square Q[delta-2p,delta) has least period p and Q[delta]!=Q[delta-p]"]
sources = ["Internal precursor at commit 627d00f69f22e2adeeb2b7918bae509f80f9b3fc: library/constructions/fibonacci-run-boundary-copy-localisation.md, Theorem 2 and section 3. Its family-specific guarantee remains at its stated standing; this record proves a separate generic query reduction.", "library/laws/fine-wilf.md, periodicity lemma used only for the equivalence with maximal runs"]
dependencies = ["library/constructions/fibonacci-run-boundary-copy-localisation.md", "library/laws/fine-wilf.md"]
evidence = ["research/word-structures/period-free-run-copy-query/LOG.md", "research/word-structures/period-free-run-copy-query/check.py", "research/word-structures/period-free-run-copy-query/check.out"]
+++

# Finding the period and cut inside a supplied query

An existence theorem about an aligned cut does not by itself specify a search.
Here the *query occurrence* `(j,L)` is supplied, but its period, cut and earlier
matching occurrence are computed. The construction returns all starts `i<j`
with `T[i,i+L)=Q`, including overlapping occurrences, whenever its intrinsic
witness test succeeds. It makes no efficiency claim for compressed texts.

## The intrinsic witness and its run interpretation

Define

\[
 W(Q)=\{(p,\delta):1\le p,\quad 2p\le\delta<L,\quad
 \operatorname{per}(Q[\delta-2p,\delta))=p,\quad
 Q[\delta]\ne Q[\delta-p]\}.
\]

Here `per` denotes least period. In particular the square test requires exact
least period, not merely equality of two adjacent length-`p` blocks.

For an ambient text define `B_p(T)` by the same local test at each cut `r` with
`2p<=r<N`. Then `B_p(T)` is exactly the set of right endpoints below `N` of
maximal runs of least period `p` and length at least `2p`.

**Proof.** A tested square extends maximally left with period `p`. Its right
extension is blocked by the tested letter. The extended factor still has least
period `p`, since it contains the tested square. Conversely take such a run. Its
last `2p` letters form a square with period `p`. If that square had period
`d<p`, Fine–Wilf would give period `g=gcd(d,p)<p`, because its length is `2p`.
Since `g` divides `p`, the run's residue classes modulo `p` would repeat with
step `g`; the entire run would then have period `g`, a contradiction. Right
maximality supplies the mismatching letter. This argument also covers `p=1`
and left-truncated runs. The text's terminal cut `N` is deliberately excluded:
it has no observed mismatching letter. ∎

Thus `W(Q)` consists exactly of those run right boundaries of `Q` whose
supporting `2p`-square and breaking letter are both inside the query. Such a
witness survives arbitrary changes to the surrounding text. No classification
of the text as Fibonacci, Sturmian, Christoffel or episturmian is used.

## Finite discovery algorithm and completeness theorem

1. Enumerate `p=floor((L-1)/2),...,1`, then `delta=2p,...,L-1`.
   Test membership in `W(Q)` using letter comparisons and least-period tests.
   Select the first successful `(p,delta)`. If there is none, return
   **uncertified**.
2. Compute `B_p(T)` directly from its local predicate. Consider only endpoints
   `r<j+delta` with `r>=delta`; put `i=r-delta`.
3. Compare `T[i,i+L)` with `Q` and return exactly the matching starts.
   Equality can equivalently be checked by left and right common extensions
   from `(r,j+delta)`, requiring at least `delta` letters left and `L-delta`
   letters right. Full maximal extension is optional.

**Theorem.** Whenever `W(Q)` is nonempty, this algorithm terminates and returns
every earlier occurrence, with no false positives.

**Proof.** Enumeration is finite and finds a witness precisely when one exists.
For any earlier equal occurrence at `i`, its letters at the witness are equal
to those of `Q`. Thus `r=i+delta` lies in `B_p(T)` and satisfies
`delta<=r<j+delta`; the candidate is considered and passes equality testing.
Conversely every returned candidate is an earlier valid start by construction
and equals `Q` by direct verification. Since `i<j` and `j+L<=N`, its right end
also lies within the text. Distinct endpoints give distinct starts, so there
are no duplicate outputs. No disjointness was used. ∎

The computed period is the period of a *witness square*, not necessarily the
least period of `Q`. The earlier start and aligned cut are outputs. In contrast,
a procedure given `(p,delta,i)` merely verifies an already proposed alignment.
The present construction still requires `(j,L)`; it does not magically select
an unknown query interval. Enumerating all intervals is another finite search
with additional cost.

**Explicit reference cost.** With unit-cost letter comparison, testing all
periods of a length-`2p` square naively costs `O(p^2)`. There are `O(L^2)`
possible query witnesses, giving `O(L^4)` worst-case witness construction.
For the selected `p`, constructing the ambient table costs `O(Np^2)` and
verifying at most `N` candidates costs `O(NL)`. Total cost is therefore
`O(L^4+Np^2+NL)`, bounded by `O(L^4+NL^2)`, with `O(N+L)` extra space for the
reference arrays and substrings. These deliberately loose bounds include
period/cut discovery. They are not a faster-than-literal-search claim: literal
matching already costs `O(NL)` in this model. The reduction exposes exactly
which additional indexing work a sparse-anchor implementation must pay for.
Selecting the largest witnessed period is deterministic; optimal candidate
count or anchor sparsity is not asserted.

## Worked example without a supplied period or earlier cut

Let `f` be generated by `s_0=a`, `s_1=ab`, `s_{n+1}=s_n s_{n-1}`. Take the
integrated precursor's explicit text

\[
 T=f[0,53)\;\texttt{bba}\;f[2,53),\qquad N=107,
 \qquad(j,L)=(56,51).
\]

The algorithm receives only this text and `(56,51)`. Descending period search
finds `(p,delta)=(13,30)`, so the query cut is `86`. The earlier right-boundary
candidates at period `13` are `32` and `54`, yielding candidate starts `2` and
`24`. Equality verification retains exactly `2`:

\[
 T[2,53)=T[56,107),\qquad |Q|=51.
\]

The second candidate demonstrates why an anchor alone is not a copy
certificate. The maximal extension is exactly those intervals: the left
letters `T[1]=b` and `T[55]=a` differ and the query ends at `N`.
The period `13` is discovered even though the precursor's guaranteed
Fibonacci scale for length `51` is `8`. Successful larger scales need not meet
the sufficient family threshold. The original phrase-mismatch comparison is
in the pinned precursor's section 3; this record independently verifies the
text, chosen witness, candidate starts and copy equality.

An overlapping example is `T=aabaabaab`, `(j,L)=(3,6)`: the search finds
`(p,delta)=(1,2)` and returns `i=0`. The occurrences overlap on `[3,6)`.

## Precise limits and conditional family guarantee

For `T=aaaaaa`, `(j,L)=(3,3)`, every possible square continues with its period,
so `W(Q)` is empty although starts `0,1,2` all match. For `T=abcabc`,
`(j,L)=(3,3)`, `Q=abc` has no square although start `0` matches. Both return
**uncertified**, never “no earlier occurrence.” A certified query with zero
returned starts, however, really has no earlier occurrence by the theorem.
Lengths `1` and `2` are always uncertified since `2p<=delta<L` is impossible.

Conditional on the integrated precursor's Theorem 2, every Fibonacci factor
of length `L>=14` has `W(Q)` nonempty. More generally its Sturmian hypotheses
give this guarantee when `L>=p_{n+1}+3p_n` at a valid convergent scale. The
algorithm does not require that directive or scale as input; the family theorem
is used only to guarantee that its search succeeds. This is a derived
consequence at the precursor's existing, not-yet-second-read standing, not an
independent review of its family theorem.

The reference checker compares the algorithm against literal earlier-occurrence
search for all nonempty queries in every binary text of length at most `9`:
`37,886` queries, `13,730` certified, zero mismatches. It also independently
compares `12,968` local boundary predicates with the maximal-interval definition
and reproduces both worked examples. These finite checks support the
implementation; the proof above establishes the stated general result.
