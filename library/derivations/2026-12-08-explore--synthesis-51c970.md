```toml
id = "synthesis-2026-12-08-forward-backward-fibre-prefixes"
kind = "derivation"
notation = "w a word of length n over a totally ordered alphabet; rows 0..n-1 are its rotations sorted lexicographically, ties by starting index; F and L the first and last columns; T = LF the stable LF map (row of the rotation starting one position earlier), a permutation of the rows; F_c the block of rows with first letter c; r the number of runs of L. B = [lo, hi) a base row interval. For b in B its excursion is b, T b, ..., T^t b with t >= 1 least such that T^t b is in B; its return word, read text-forward, is L[T^{t-1} b] ... L[T b] L[b]. An exterior row y = T^j b (0 < j < t) has past(y) = L[T^{j-1} b] ... L[b] (length j) and future(y) = L[T^{t-1} b] ... L[y]. A past class C_u is the set of exterior rows with past u; a future class likewise. Sub-pieces: the row intervals of the forward wavefront of lmmx/mibz2 docs/journal/2026-12-08-forward-fibre-evaluation (an interval inside one run of L, reached from consecutive base rows)."
standing = "Lemma 1, Theorem 2 (forward exactness), Lemma 3 (backward preimages), Theorem 4 (past classes are row intervals), Theorem 5 (leaf bound) and Proposition 6 (letter-block base): proved here, no second reader; Lemma 1 is the standard LF-mapping property and novelty is not claimed for it or for Theorem 5, the discrete form of the standard s + 2 bound for induced interval exchanges. Non-convexity of future classes and non-injectivity of sub-pieces on the trie: proved by the exhibited counterexamples. Literature identifications: bibliographic, from the cited abstracts and secondary descriptions; no theorem or page numbers were read. Evidence: research/explore/synthesis-51c970/ (check.out, check2.out, mutants.out), every gated check 0 failures, all mutants caught."
statement = "The forward/backward asymmetry of monoid-valued prefixes over the LF fibre filtration has no single established name, but it is exactly the left-but-not-right compatibility of lexicographic order with concatenation (cu < cv iff u < v), which is the LF-mapping or backward-search property of the FM-index (Ferragina-Manzini 2000), and the reason a BWT supports only left extension of a pattern by interval arithmetic while right extension needs the bidirectional BWT (Lam et al. 2009). Dynamically, LF is a discrete interval exchange whose pieces are the runs of L (Ferenczi-Zamboni 2013); the forward wavefront builds the Kakutani-Rokhlin towers of its first-return map to B, and the monoid payload is the induced cocycle along each tower. Proved here: (Thm 2) one payload per sub-piece is exact under P' = h(c) P; (Lemma 3) the LF-preimage of an interval inside F_c is a union of as many maximal row intervals as runs of c it meets, so future classes are not intervals in general (aaabab, B = [3, 6)); (Thm 4) every past class C_u is a single interval of all rows, by an injectivity squeeze, so the trie of return-word prefixes is realised by row intervals and the payload count can be reduced from sub-pieces to trie nodes (sub-pieces map onto trie nodes non-injectively, aaabab, B = [0, 3); 4.6% excess over 330,922 small cases); (Thm 5) the returning sub-pieces, hence the distinct return words, number at most (r - 1) + [lo > 0] + [hi < n] + 1 <= r + 2, attained (abab, B = [0, 3)); (Prop 6) for B = F_a the return words are the cyclic factors a u_i between consecutive occurrences of a, the setting of library/laws/multi-letter-local-cyclic-compatibility.md Law 1, whose Law 2 is the depth-one case of Theorem 4's induction."
hypotheses = ["Finite words, primitive or not; with ties by starting index the stable LF map is the permutation used throughout", "B is a contiguous row interval; rows whose T-cycle avoids B are never visited and play no role", "The payload h takes values in an arbitrary monoid; the free monoid (return words themselves) is the general case", "Statements about speed, physical cost or the mibz2 corpus are outside this record; the 8.9% and 4.6% excess figures are for the stated small ranges only and the corpus figure is unknown"]
sources = [
  "lmmx/mibz2 docs/journal/2026-12-08-forward-fibre-evaluation/README.md and fibre_prefix_check.py at mibz2 db77c3a (the construction and its 59,842-case check; owner's repository)",
  "P. Ferragina and G. Manzini, Opportunistic data structures with applications, FOCS 2000 (bibliographic; backward search and the LF-mapping property)",
  "T.-W. Lam, R. Li, A. Tam, S. Wong, E. Wu and S. M. Yiu, High throughput short read alignment via bi-directional BWT, IEEE BIBM 2009, 31-36 (bibliographic via dblp; motivation: the BWT supports only backward search)",
  "T. Schnattinger, E. Ohlebusch and S. Gog, Bidirectional search in a string with wavelet trees, CPM 2010 (bibliographic, known only through J. Pockrandt, M. Ehrhardt, K. Reinert, arXiv:1608.02413)",
  "S. Ferenczi and L. Q. Zamboni, Clustering words and interval exchanges, J. Integer Sequences 16 (2013); arXiv:1204.1541 (abstract: the conjugate array of the BWT is a discrete interval exchange sending the first column to the last)",
  "S. Ferenczi and L. Q. Zamboni, Clustering, order conditions, and languages of interval exchanges, arXiv:2507.17370 (abstract: a primitive word clusters for a pair of orders iff it is a return word in the natural coding of a generalised interval exchange)",
  "Induced interval exchange on a subinterval has at most s + 2 intervals and its towers have interval levels: standard; seen in lecture notes https://www-users.mat.umk.pl/~mlem/files/msri08.pdf (secondary; original locator unknown)",
  "T. Nishimoto and Y. Tabei, Optimal-time queries on BWT-runs compressed indexes, ICALP 2021 (bibliographic; the move structure splits the runs so that every input interval's LF image meets O(1) output intervals in O(r) intervals)",
  "F. Durand, A characterization of substitutive sequences using return words, Discrete Math. 179 (1998) (bibliographic; return words and derived sequences)",
  "Synthesis evidence: research/explore/synthesis-51c970/ (LOG.md, check.py, check2.py, check.out, check2.out, mutants.out, findings.tsv)"
]
dependencies = ["library/laws/multi-letter-local-cyclic-compatibility.md", "library/operators/guarded-first-return-pullback.md", "library/laws/ebwt-multi-necklace-first-return.md"]
```

# Forward and backward fibre prefixes: why the past is an interval and the future is not

## The question

The mibz2 journal entry of 8 December 2026 evaluates monoid values along the excursions of the LF
map of a BWT column from a base interval B. Evaluating **prefixes forward** needs one payload per
"sub-piece" and never fragments; evaluating **suffixes backward** fragments, and the fragmentation
compounds over floors. It asks whether this asymmetry ("rows of one piece share their past but not
their future") has a known name. The answer here is: not one name, but two well-established
mechanisms, and the lemma behind the forward side is stronger than the journal states.

## Lemma 1. Left concatenation is monotone (standard)

For each letter c, T restricted to the rows with L = c is an increasing bijection onto F_c. So if
L is constant on a row interval I, T(I) is an interval and T is a translation on I.

*Proof.* Rows are sorted by rotation, ties by index. The rotations reached from the c-rows begin
with c, and cv < cv' iff v < v' (index ties carry over because the indices shift by one together).
This is the stable sort that defines LF. ∎

In word terms this is the **left compatibility of lexicographic order**: u < v implies wu < wv,
while u < v does not imply uw < vw (take u a proper prefix of v). In indexing it is the
**LF-mapping property** behind FM-index **backward search** (Ferragina and Manzini 2000): the
rows prefixed by cP form an interval computed from those prefixed by P. That an FM-index extends a
pattern only to the left by interval arithmetic, and needs a second index for right extension, is
why the **bidirectional BWT** exists (Lam et al. 2009; Schnattinger, Ohlebusch and Gog 2010). The
mibz2 forward step is a backward-search step, done simultaneously for all prefixes of all
excursions.

## Theorem 2. Forward exactness (the journal's construction, proved)

Every sub-piece of the forward wavefront is a row interval on which every row has the same past,
and the payload rule P' = h(c) P, with c the run letter, gives the exact past value. Each returning
sub-piece maps its (consecutive) base rows onto consecutive return rows by a translation.

*Proof.* Induction on depth. A sub-piece lies inside one run, so Lemma 1 makes its image an
interval and T a translation on it; the image is then split at lo and hi. The letter at each level
is constant on the sub-piece by construction, so the past is constant. ∎

## Lemma 3. Backward preimages fragment by runs

Let J be an interval inside F_c. Then T^{-1}(J) is the set of c-rows of L whose c-rank lies in a
range, and it is a union of exactly as many maximal row intervals as runs of c it meets.

*Proof.* T^{-1} on F_c is the inverse of the increasing bijection of Lemma 1, so its image is a
rank range of c-rows. Two consecutive c-rows of the range are adjacent rows iff they lie in the
same run. ∎

So a future class (rows that will read the same suffix before returning) is convex only in the
order of c-ranks, not in row order, and the inverse map has the same number of continuity pieces as
T but adjacent pieces of T^{-1} carry the **same** letter. Splitting there separates rows whose
values agree, which is the fragmentation ChatGPT's backward sweep met. Witness: w = aaabab,
L = babaaa, B = [3, 6). The exterior rows 0, 1, 2 have futures b, ba, b, so the class of b is
{0, 2}, not an interval. Over 59,842 cases, 21,059 of 405,085 future classes are not intervals.

## Theorem 4. Every past class is one row interval

For every base interval B and every word u, the set C_u of exterior rows with past u is an
interval of **all** rows. No base row, unvisited row or row of another class lies between two of
its rows.

*Proof.* Write u = c_k ... c_1, with c_1 the first letter read. Let D_i be the rows x with
L[T^s x] = c_{s+1} for s < i, and phi_i = T^i on D_i. Then J_i = phi_i(D_i) is an interval and
phi_i : D_i -> J_i is an increasing bijection. For i = 1 this is Lemma 1. For the step, the
c_{i+1}-rows inside the interval J_i form a rank range of c_{i+1}-rows, which T maps onto an
interval by Lemma 1.

Let y1 < y < y2 with y1 = phi_k(b1) and y2 = phi_k(b2) in C_u. Then b1 < b2 lie in B. Since y is in
J_k, y = phi_k(z) with b1 < z < b2, so z is in B. If no phi_i(z) with 1 <= i <= k lies in B, then
y is exterior with past u.

Otherwise let i be the least such index. Then phi_i(b1) and phi_i(b2) are not in B, because b1 and
b2 have not returned by step k >= i. But phi_i(z) lies in B and strictly between them, and B is an
interval, so phi_i(b1) < lo and phi_i(b2) >= hi. The interval [phi_i(b1), phi_i(b2)] then has at
least |B| + 2 rows. Inside J_i, phi_i^{-1} maps it injectively into [b1, b2], which is contained in
B. That is a contradiction. ∎

**Consequences.**

- *The trie of return-word prefixes is realised by row intervals.* Each node of the prefix trie is
  one interval, and a child is the T-image of the c-rows of its parent's interval, minus base rows.
- *Payloads can be counted by trie nodes.* The wavefront's sub-pieces can split one class.
  Siblings in different runs of the same letter re-glue after one step. Witness: aaabab with
  B = [0, 3). The base rows 0, 1, 2 lie in runs b | a | b, so the sub-pieces at rows 4 and 5 both
  carry past b, and Theorem 4 makes {4, 5} one interval. Merging such adjacent equal-past pieces
  leaves one payload per trie node. The merged interval's base rows are no longer consecutive,
  though. phi_k remains an increasing bijection from them, so the base association becomes a list
  of base intervals instead of one offset.
- On the checked ranges, sub-pieces exceed trie nodes by 8.9% (459,779 against 422,111 over 59,842
  cases) and by 4.6% (1,854,510 against 1,772,160 over 330,922 cases). The excess on the mibz2
  corpus is **unknown**.
- The journal's description of the payloads as "a trie of return words in which each excursion is
  one root-to-leaf path" is therefore exact for the merged form. The unmerged sub-pieces form a tree
  that maps onto that trie non-injectively.

**The asymmetry, stated once.** Past classes are pieces of right-context cylinders, because the
rows are sorted by right context and T prepends. They are intervals, by Theorem 4. Future classes
are left-context conditions, which the sort ignores. They are rank ranges inside letter classes,
by Lemma 3. This is the same left/right asymmetry as backward search against the bidirectional
BWT, and as Weiner links (left extension) against suffix links in a suffix tree.

## Theorem 5. Leaf bound: at most r + 2 returning pieces

The returning sub-pieces number at most (r - 1) + [lo > 0] + [hi < n] + 1 <= r + 2. Each distinct
return word labels at least one of them, so the same bound holds for distinct return words.

*Proof.* Consecutive base rows b and b + 1 share a sub-piece path until the first step j at which
one of three things happens:

- T^j b is the last row of a run that is not the last run;
- T^j(b + 1) = lo, so T^j b = lo - 1 and b has not returned;
- T^j b = hi - 1, so b returns and b + 1 does not.

Charge the separation of b and b + 1 to the row s = T^j b. The pair is determined by s. In the
first two cases b is the first base row on the backward T-orbit of s, and in the third case
b = T_B^{-1}(hi - 1). The third case cannot also be a run-end charge with j = 0, since b + 1 would
then be hi, which is not in B. So the number of separations is at most the number of these cut
rows, and the number of leaves is that plus one. ∎

This is the discrete form of the standard fact that an s-interval exchange induced on a
subinterval is an interval exchange on at most s + 2 intervals, with tower levels that are
intervals. Ferenczi and Zamboni (2013) identify the BWT conjugate array as a discrete interval
exchange. Here its pieces are the r runs of L, the base is B, the forward wavefront lays out the
**Kakutani-Rokhlin towers** of the induced map T_B, and the payload is the **induced cocycle** of h
along each tower. Durand's return words (1998) are the tower labels. The bound is attained: for
w = abab (L = bbaa, r = 2) and B = [0, 3), there are 3 leaves. A mutant using r as the bound is
violated 2,856 times.

## Proposition 6. Letter-block bases are the library's local return cycles

If B = F_a, the return words are exactly a u_i, where the u_i are the cyclic factors between
consecutive occurrences of a. T_B is then the local first-return cycle rho_a of
library/laws/multi-letter-local-cyclic-compatibility.md.

*Proof.* Starting from a row whose rotation begins with a, T reads the preceding letters back to
the previous a, then lands on that a's row, which is in F_a. ∎

That record's Law 1 orders these return words by u a. Its Law 2 says that
{x in B_a : sigma(x) in B_b} is contiguous and sigma is increasing on it. That is the depth-one
case of the induction in Theorem 4, read along the inverse map sigma = FL. Theorem 4 extends it from
letter blocks to arbitrary base intervals and arbitrary depth.

## Relation to other records

- library/operators/guarded-first-return-pullback.md records the operator
  U_B = P_B U (I - P_{B̄} U)^{-1} P_B. The backward evaluation is that pullback, which acts on
  functions of the future. The forward evaluation is its transpose, which pushes the base forward.
  Theorem 4 says the pushforward of an interval indicator stays a sum of interval indicators,
  graded by the trie. Lemma 3 says the pullback of one does not.
- Fragmentation of LF images in practice is controlled by the **move structure** of Nishimoto and
  Tabei (2021). It splits the runs into O(r) intervals so that every input interval's image meets
  O(1) output intervals. That is the direct literature answer to the journal's open problem of
  bounding backward fragmentation, if the backward route is ever revisited.

## Checks

These checks are in research/explore/synthesis-51c970/, with hypotheses frozen in LOG.md before
running.

- **check.py.** Every binary word to length 9 and ternary word to length 6, with every base
  interval, plus 2,000 random words of length 10 to 300 (59,842 cases):
  - wavefront against the direct LF walk: 0 mismatches;
  - Lemma 1 on every sub-piece: 0 failures;
  - Lemma 3 on every F-block rank range for words to length 7: 0 failures;
  - Theorem 5: 0 violations, with equality in 3,798 cases;
  - Proposition 6: 0 failures;
  - past classes not convex: 0 of 422,111;
  - future classes not convex: 21,059 of 405,085.
- **check2.py.** Theorem 4 in the order of all rows, on binary words to length 11, ternary to 7,
  quaternary to 5 and the random set (330,922 cases): 0 non-interval past classes.
- **mutants.out.** All three mutants are caught:
  - appended instead of prepended payload: 55,092 mismatches;
  - no split at run ends: 38,608;
  - bound r: 2,856 violations.

## Open

- Measure the sub-piece to trie-node excess, and the leaf count against r + 2, on real mibz2
  blocks. That measurement belongs to mibz2.
- Is there a monoid-free statement of Theorem 4 for generalised interval exchanges with departure
  and arrival orders (Ferenczi and Zamboni, arXiv:2507.17370)? There, which classes are intervals
  should depend on which of the two orders sorts the rows.
- The species-calculus half of the journal's question (species evaluated on a filtration) is not
  addressed here.
