```toml
id = "return-boundary-prefix-thresholds"
kind = "law"
notation = "P = common prefix of two distinct rotations, b(e) = longest proper border length of P[:e], h(e) = length of its longest internally repeated prefix"
standing = "source-stated for the located border algorithm and code results; independently proved for the threshold, witness and derived-LCP identities; computational evidence, no independent review"
statement = "For two distinct rotations beginning with w, their derived rotations share exactly as many initial return labels as there are positive starts of w wholly inside their common prefix. All these counts for prefixes of a fixed P, and first-return witnesses when defined, follow in linear time from the ordinary border array."
hypotheses = ["Finite words, equality of letters, positive occurrence offsets with overlaps allowed", "For the derived-rotation statement, the text is a primitive necklace and return labels distinguish distinct spellings for a fixed nonempty context"]
sources = ["appcw-ms, §1.2.2, manuscript pp. 7–9, (1.2.1) and Algorithm Border", "acow-ms, §1.2, manuscript p. 3 and §1.3.1, manuscript p. 11 preceding Example 1.3.1", "cow-ch1-ms, §1.2, manuscript p. 5, Proposition 1.2.1 and following paragraph", "lmmx/mibz2 ee1c8875379c7429a69cdbd2eb4474914e88ea0d, return-boundaries-and-the-implicit-context-family.md, The theorem"]
dependencies = ["period-set", "research/word-structures/return-boundary-prefix-thresholds/log.md"]
```

# Common prefixes of derived rotations

Let two different positions of a primitive cyclic text begin with a nonempty word
$w$. Read the text periodically from each position. Replace each successive
excursion from the start of one occurrence of $w$ to the start of the next by
its spelling, treated as one letter. A common injective relabelling of these
spellings gives the usual derived alphabet. Let $P$ be the longest common
prefix of the original two readings. Its length is less than the text length
by primitivity. Occurrences may overlap.

**Derived LCP.** The longest common prefix of the two derived readings has
length $|\operatorname{Occ}(w,P)|-1$, counting starts whose entire copy of $w$
lies in $P$. Indeed, the two readings share their first $q$ excursions exactly
when $P$ contains $q$ positive starts of $w$ or more. In the forward direction,
concatenating the common $q$ excursion spellings and the next marker $w$
gives a common prefix containing the starting marker and all $q$ following
markers. Conversely, as far as the last complete marker inside $P$, both
readings see exactly the same positions of every marker. Cutting at these
positions gives identical excursions. This also covers $q=0$.

For example, the readings at positions 0 and 1 of the necklace `aaaab` have
common prefix `aaa`. Their derived readings for `a` agree for two letters.
For `aa` they agree for one letter, certified by the overlapping second
occurrence. For `aaa` the first letters already differ.

## All marker lengths on one common prefix

Use half-open, zero-based slices. For any finite word $P$ let $b(e)$ be the
length of the longest proper border of $P[:e]$ for $1\le e\le m=|P|$.
Equivalently $e-b(e)$ is the least positive period of this prefix. The
equivalence follows by writing the period comparisons as an equality between
the prefix and suffix of length $e-p$.

Give each vertex $e>0$ parent $b(e)$, with root 0. For $1\le k\le m$ the
proper descendants of $k$ are exactly the endpoints $e$ of occurrences of
$P[:k]$ at positive offsets $e-k$. In fact the suffix of length $k$ at endpoint
$e$ equals the prefix precisely when $k$ is a border length. All shorter
borders are borders of the longest proper border, by taking the same short
prefix and suffix. Iteration lists all and only proper borders. The vertex
$e=k$ corresponds to the initial occurrence and is excluded.

It follows that the derived LCP at marker $P[:k]$ is the subtree size of $k$
minus one. Build subtree sizes by putting one at each vertex and adding each
vertex's accumulated size to its parent in decreasing order of length. The
campaign link $H(P)$ is $P[:k]$ at the greatest $k$ whose subtree has at
least two vertices, or the empty word if no such $k$ exists. More generally
the deepest marker sharing at least $q\ge1$ excursions is the longest prefix
whose subtree size exceeds $q$, with the same empty default. Truncating a
marker preserves each positive start, so these counts decrease weakly in
marker length.

## Earliest witness and its spelling

For $P[:e]$ let $h(e)=|H(P[:e])|$, with $h(0)=0$. Every repeated prefix ends
its later copy at some $t\le e$ and is then a proper border of $P[:t]$.
Conversely the longest proper border at $t$ has an occurrence at positive
offset $t-b(t)$ when $b(t)>0$. Therefore $h(e)=\max(\{0\}\cup
\{b(t):1\le t\le e\})$. The border of the final prefix alone is insufficient:
`aaab` is unbordered but its prefix `aa` recurs at offset one.

At the first endpoint $t$ where $h(t)$ reaches length $k>0$, its value and
$b(t)$ both equal $k$. Dropping the last symbol of any repeated prefix of
positive length shows that $h$ can increase by at most one per step. Thus the
first positive start of $P[:k]$ is $t-k$, and the shared outgoing excursion is
$P[:t-k]$. An earlier start would finish earlier. If $k>h(m)$ no common
outgoing excursion exists for those two rows. For the empty or singleton input
$P$, the height is zero and there are no positive-start witnesses.

The ordinary border array can be built in $O(m)$ letter comparisons. Record
each new maximum as it appears and make one descending pass for subtree sizes.
Total cost is $O(m)$ time and space for the counts and start indices at all
prefix lengths of a **single supplied** $P$. A spelling is returned as a slice
of $P$. Materializing every slice or repeating the construction on all
branches of a rotation trie can take quadratic space or time in the text length.

## Which code describes a return?

At consecutive starts distance $d$ apart, let $r$ be the $d$ letters between
starts and $s$ the $d$ letters between ends. Their complete return is
$r w=w s$, including when $d<|w|$. For fixed $w$ this identity converts each
spelling to the other uniquely. Consequently the LCP above applies to either
convention. The deterministic pattern automaton remembering the longest suffix
of the input that is a prefix of $w$ visits its full-match state exactly at
marker ends. Its first-return labels are the $s$ spellings and form a prefix
code. Reversing complete returns gives the suffix-code property of the $r$
spellings. The set of complete returns is bifix: each word contains exactly
two complete occurrences of $w$, at its ends, and a proper prefix or suffix
which was itself a complete return would give an internal occurrence.
These statements restrict to the return sets actually seen in a cyclic text.
For `aab` at marker `a`, start-to-start spellings are `a` and `ab`,
end-to-end spellings are `a` and `ba`, and complete returns are `aa` and
`aba`. Only the last convention gives a bifix set in this example.

## Source scope

- *Applied Combinatorics on Words*, manuscript §1.2.2, pp. 7–9, gives the longest-proper-border recurrence (1.2.1), Algorithm Border and its linear-time proof. The chapter 10 notes on manuscript p. 531 cite Durand (1998) on primitive substitutive sequences. The bibliography on p. 542 identifies the return-word paper. This is a bibliographic lead for derived sequences.
- *Algebraic Combinatorics on Words*, manuscript §1.2, p. 3 defines positive periods. Section 1.3.1, p. 11, immediately before Example 1.3.1, gives the code property of first returns to a state in an unambiguous automaton and the prefix-code property in a deterministic one.
- *Combinatorics on Words*, chapter 1 manuscript §1.2, p. 5, Proposition 1.2.1 and the following paragraph give the free-factorization criterion and the prefix-code implication. Chapters 2–11 are outside the registered readable representation.
- The campaign journal gives the one-excursion equivalence and $H(P)$. The multiple-excursion identity and border-tree certificate above are deductions. Direct trilogy locators for that identity, the campaign link itself, and a tree-set return-count theorem remain unknown. Manuscript digests and edition relations are in `sources/representations.tsv`. Printed page correspondences remain unknown.

[Campaign theorem](https://github.com/lmmx/mibz2/blob/ee1c8875379c7429a69cdbd2eb4474914e88ea0d/docs/journal/2026-12-05-algebra-of-computational-structures/return-boundaries-and-the-implicit-context-family.md) · [Executable check and source log](../../research/word-structures/return-boundary-prefix-thresholds/)
