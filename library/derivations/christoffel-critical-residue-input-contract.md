```toml
id = "christoffel-critical-residue-input-contract"
kind = "derivation"
notation = "W[j] = floor((j+1)h/n)-floor(jh/n), j in Z; n >= 2, 0 < h < n, gcd(h,n)=1; q=h^-1 mod n; cut i is before W[i]; rho is the least positive half-length of a square centred at a cut of the bi-infinite word"
standing = "T1/T2 of synthesis-2026-12-08-christoffel-critical-residues independently second-read and confirmed here by a separate floor/ceiling proof; phase transport and input contract independently proved here; finite checks corroborate through n=60. No review verdict on that record's T3, C4 or O5, or on PRs 167, 169, 170, 171."
statement = "The critical residues of W are {0,n-q}; for R[j]=W[a+j] they are {-a,n-q-a} mod n. These formulas certify cuts of a supplied periodic model. Their inputs do not include an operation locating an earlier occurrence in an arbitrary text."
hypotheses = ["ordered binary alphabet 0<1; primitive lower Christoffel coding with coprime h,n", "phase transport uses the convention R[j]=W[a+j], and the coordinate of R[0] in a text must be known to emit absolute positions", "finite text uses need additional boundary protection; infinite-extension criticality alone does not assert finite-text local period"]
sources = ["627d00f69f22e2adeeb2b7918bae509f80f9b3fc:library/derivations/2026-12-08-explore--synthesis-98ca0d.md, T1/T2 (merged PR 158); original mathematical arguments, no external source assertion", "research/factorisation-and-periodicity/christoffel-residue-input-contract/LOG.md, check.py and check.out"]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-98ca0d.md"]
```

# Critical residues, phase data and copy search

This second reading confirms the two critical-residue statements used by the
copy-localisation investigations. It supplies a direct proof of criticality
without the original argument's appeal to a lower bound on critical cuts.
The reviewed statements concern a bi-infinite periodic word; locating an
earlier occurrence in a supplied text requires further work.

## Independent proof of the two residues

Write `w=W[0:n)`. Its number of ones is `h`. It is primitive: if `w` were a
proper power with exponent `k>1`, then `k` would divide both `n` and `h`.
Thus the least period of its bi-infinite extension is `n`. Period `n` gives
a centred square at every cut, so `rho(W,i)<=n`.

At cut zero, the numbers of ones in the two halves of length `p`, for
`1<=p<n`, are

```
sum W[-p:0) = ceil(ph/n),     sum W[0:p) = floor(ph/n).
```

They differ by one, because coprimality makes `ph/n` nonintegral. The two
halves cannot be equal, for any `p<n`; hence `rho(W,0)=n`.

Let `U[j]=ceil((j+1)h/n)-ceil(jh/n)`. The difference between ceiling and
floor is one except at multiples of `n`. Consequently `U` and `W` differ
only at residues `0` and `n-1`, where `01` is replaced by `10`. The shift
identity `(n-q)h=-1 mod n` gives exactly these same changes:

```
W[n-q+j] = U[j],             W[n-q:n-q+n) = 1 w[1:n-1) 0.
```

This proves #158 T2. At zero in `U`, the left and right half-counts are
respectively `floor(ph/n)` and `ceil(ph/n)`. They again differ for every
`p<n`, proving `rho(W,n-q)=n`.

To exclude any other critical residue, the rotation coding gives

```
W[j+q] != W[j]       iff j = -q or -q-1 (mod n),
W[j+n-q] != W[j]     iff j = 0 or -1 (mod n).
```

The first identity says that a square of half-length `q` fails at cut `i`
exactly on the cyclic interval `[-q,0]`. The second says that a square of
half-length `n-q` fails exactly on `[0,n-q]`. Their intersection consists
of the two endpoints `0,n-q`. Every other cut therefore has a square of
one of these half-lengths, strictly below `n`. This proves #158 T1. For
`n=2,h=q=1`, the two endpoints are all residues, and both are critical;
the exclusion statement is vacuous, as required.

## The precise input contract

The residue formula can be evaluated from integers `n,h` satisfying the
coprimality and range hypotheses. To apply it to a conjugate root
`r[j]=w[(a+j) mod n]` starting at text coordinate `s`, one also needs the
phase `a` with this sign convention. Its periodic-extension critical cuts
have relative residues `-a` and `n-q-a`, and absolute positions

```
t = s-a (mod n)     or     t = s+n-q-a (mod n).
```

If the full root `r` of length `n` is supplied, its Christoffel membership
and phase need not be assumed: count its ones to obtain `h`, check the
coprimality condition, generate `w`, and compare `r` to all `n` rotations
of `w`. Primitivity makes the successful phase unique. A direct
implementation uses `O(n^2)` character comparisons; this is a verification
procedure for a supplied root, not a claimed optimal algorithm. When only
`n,h` are given for an unphased occurrence, the absolute residues are
underdetermined. For example, rotating `00101` left by one changes its
critical residues from `{0,2}` to `{4,1}`.

The formula assumes that the supplied text segment follows this periodic
model. Finding maximal periodic runs, their least periods and endpoints,
or recognising a Christoffel root in raw text is additional preprocessing.
A period supplied as an arbitrary multiple is not the required primitive
period `n`. Nor does a known cut replace those inputs.

Most importantly, these are cuts of the **infinite extension**. A finite
factor can lose their local period through truncation. For `w=00101`, the
factor `W[4:6)=10` straddles the critical cut at residue zero, but its
free-boundary local period at its only cut is `2`, whereas the infinite
extension has local period `5`. Arbitrary flanking context also needs its
own protection theorem. T1/T2 alone do not provide one.

## Worked example and the additional search operation

Take `n=8,h=3,q=3`, giving `w=00100101` and critical residues `{0,5}`.
Choose phase `a=2` and a length-16 factor `u=W[2:18)`. Put two occurrences
in the text `T=110 || u || 111 || u || 0` at starts `x=3` and `y=22`.
Here `u=1001010010010100`. Its relative extension-critical cuts strictly
inside the factor are `3,6,11,14`, since these satisfy
`2+j=0 or 5 mod 8`. Their absolute pairs are

```
(6,25), (9,28), (14,33), (17,36).
```

All four pairs have displacement `19`. Direct comparison gives
`T[3:19)=T[22:38)=u`; neither side can be extended by one letter, since
the preceding characters are `0` and `1`, and the following characters
are `1` and `0`. Thus this is an exact maximal match of length 16.

The stated starts in this demonstration are witnesses, not outputs of
T1/T2. A complete brute-force search using supplied periodic segments can
enumerate their predicted cuts, compare every earlier/later candidate
pair, and extend equal characters left and right (or use an LCE index).
For this text the pair `(6,25)` extends three letters left and thirteen
right, yielding the two intervals above. That comparison is what verifies
the copy. Equal residue type alone only fixes phase modulo `n`; it neither
chooses the correct period translate nor proves equality outside the
periodic cores. No subquadratic search bound is claimed.

For a query factor and a raw text, a complete locator must additionally
specify how candidate periodic segments and periods are found, which cuts
are guaranteed to survive their finite boundaries, and how candidate pairs
are verified. Those are separate claims in the open follow-ups, not a
consequence silently supplied by #158.

## Review evidence

The proof above establishes T1/T2 at their stated generality. The frozen
checker independently compares literal centred squares for every coprime
`(h,n)` with `2<=n<=60`, all phases and cuts. It also checks the conjugate
identity, floor/ceiling counts, the worked intervals, and rejects an
unshifted-phase mutant. The exact finite counts are in `check.out`. This
review leaves #158's other theorem and observation standings unchanged.
