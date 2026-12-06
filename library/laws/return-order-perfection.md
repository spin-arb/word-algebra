```toml
id = "return-order-perfection"
kind = "law"
notation = "T primitive necklace, w cyclic factor, r first-return spelling, L cyclic BWT, pi source block order"
standing = "independently-proved"
statement = "On a clustering source the return dictionary determines the derived BWT block permutation, and its multiplicities determine the whole column. On a perfectly clustering source, perfection survives exactly when forward complete-return order agrees with ordinary colexicographic order of the return spellings."
hypotheses = ["finite nonempty primitive necklace over a totally ordered alphabet", "each used symbol forms one nonempty block in the source BWT", "occurrences in the periodic extension, including overlaps"]
sources = ["Independent finite-word argument below, prompted by derived-BWT campaign lead 13; no source theorem or printed locator claimed."]
dependencies = ["return-derivation-branching-bwt, L1 and L3 (conventions and previous closure statement)"]
```

# The two dictionary orders of a derived BWT

Order the rotations of a primitive necklace lexicographically. Each row corresponds to a cut immediately before its first letter. Its BWT entry is the letter before that cut. Assume each letter forms a single BWT block, and call the left-to-right order of these letters $\pi$. The source is *perfectly clustering* when $\pi$ lists the used letters in decreasing alphabet order.

Fix a factor $w$. At each occurrence cut read the nonempty string $r$ up to, but excluding, the next occurrence cut. The full return is $rw$, even when the occurrences overlap. Let $R$ be the set of distinct such $r$, and $m(r)$ the number of occurrences with this gap. Label $R$ by the increasing lexicographic order of $rw$ in the source alphabet, starting at zero. Reading these labels around the source gives the derived necklace $D_w(T)$.

**Dictionary formula.** Sort $R$ by the reversals $r^{\mathrm{rev}}$, comparing letters in the order $\pi$. Write the label of each $r$ exactly $m(r)$ times in that order. The result is the entire BWT of $D_w(T)$. Thus the unweighted dictionary and the two source orders determine the run permutation.

**Proof.** No full return can properly prefix another, since its terminal $w$ would start strictly between the two occurrence cuts of the longer return. No full return can properly suffix another either, since its initial $w$ would start strictly between those cuts. In particular, the reversed gaps form a prefix code: reversing the full returns gives the common prefix $w^{\mathrm{rev}}$ followed by the reversed gaps. For empty $w$ take a cut at every position, so all gaps have length one.

Restrict the sorted source rows to the $w$-cuts. Their order is precisely that of the derived rotations. Indeed, equal successive gap labels cancel equal source spellings, and the first different labels expose two prefix-incomparable full returns starting at the two remaining cuts. Such a mismatch always occurs for distinct cuts. Otherwise spelling their infinite gap sequences gives identical source rotations, contradicting primitivity. The BWT entry of a restricted row in the derived alphabet is the label of its *preceding* gap.

For two rows with equal preceding letter, moving both cuts back one letter preserves their order: the shifted infinite rotations have prepended the same letter. If the preceding letters differ, the relative row order is exactly the order of their BWT blocks, $\pi$. Thus two cuts with different preceding gaps are ordered by the first mismatch in the reversed gaps using $\pi$. Prefix incomparability makes this mismatch visible inside both gaps. Every occurrence of a gap ends at one cut, so its label has exactly the stated multiplicity. This proves the formula.

**Criterion for a perfectly clustering source.** The derived word is perfectly clustering if and only if sorting $r$ by $rw$ gives the same list as sorting $r$ by $r^{\mathrm{rev}}$ in the ordinary alphabet. Indeed, reversing the alphabet comparison reverses every comparison of prefix-incomparable reversed gaps. The derived BWT is decreasing exactly when its block order reverses its label order. One discordant pair certifies failure, and testing consecutive pairs in forward order suffices. In particular, when $w$ and all its full returns are palindromes the criterion holds: $rw=w^{\mathrm{rev}}r^{\mathrm{rev}}$ with a common prefix on the right.

**Calculation.** For the cyclic source `010110102`, with BWT `211110000`, the cuts for `10` are at zero-based positions 1, 4, 6. Their successive gaps are `101`, `10`, `1020`, giving the cyclic label sequence `102`. In increasing full-return order the gaps are `10`, `101`, `1020`. Their reversals are `01`, `101`, `0201`, in that label order. The last two disagree with ascending order. Ranking the reversals under $2<_{\pi}1<_{\pi}0$ gives labels `1,2,0`, so the derived BWT is `120`. This recovers the previously reported obstruction directly from its dictionary.

**Cost and boundaries.** For a fixed alphabet, two ordered tries on the full returns and reversed gaps compute the two orders in $O(\sum_{r\in R} (|r|+|w|))$ time and space from explicit spellings. The block representation has $|R|$ entries. Expanding it costs another $\sum_r m(r)$ symbol writes. These bounds start from the dictionary, multiplicities and source block order. The formula handles a unique return type, and rotation of the source changes neither order. A factor at least one primitive period long singles out exactly one cut, so its derived column has length one.

The existing [return-derivation law](return-derivation-branching-bwt.md) supplies the earlier closure result. The proof here has no second-reader check. The [finite verification](../../research/transformations-and-realisations/return-order-perfection/log.md) compares the weighted formula to direct rotation sorting.
