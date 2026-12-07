```toml
id = "suffix-index-operations"
kind = "operator"
notation = "y in A^*, n = |y|; positions 0-based; Fact(y); occ_y(x) the set of left positions of x in y; pos_y(x) = min occ_y(x), last-pos_y(x) = max occ_y(x), end-pos_y(x) = pos_y(x) + |x| - 1; R_y(x) = x^{-1} Suff(y) (right contexts), lc_y(x) = max{|z| : z in R_y(x)}, sc_y(x) = min{|z| : z in R_y(x)}; A(y) the suffix automaton with suffix link f and length table L; A_C(y) its compaction; for a state p, LC[p], SC[p], NB[p], CS[p] the four tables below; T(y) the transducer of positions"
standing = "source-stated operations and propositions (appcw-ms ch. 2, sections 2.6-2.7.1), each checked against a brute-force oracle over an exhaustive finite range; the 2k-2 traversal bound, the k = 1 lower example on A(y) and the factor reading of 'marker' are ours (independently proved or computational evidence as marked)"
statement = "Index queries on a fixed text y reduce to one walk from the initial state of A(y) or A_C(y) plus a per-state table computed by one bottom-up pass: first position = n - LC[p] - |xw|, last position = n - SC[p] - |xw|, number of occurrences = NB[p], number of factors beginning with x = CS[p], where p = end(x) and w is the overshoot inside a compact edge. Listing the k occurrences from end(x) explores at most 2k - 2 edges of A_C(y) but can explore n - 1 edges of A(y) for k = 1. Adding outputs LC[p] - LC[q] - 1 to the edges of A(y) gives a sequential transducer whose output on reading x is pos_y(x). A deepest fork of A(y) labels a longest repeated factor, and a shallowest state with fewer than k accepting paths labels a shortest factor with fewer than k occurrences."
hypotheses = ["finite word y over a finite alphabet A, no end marker", "x in Fact(y) for the position, count and list operations; any x in A^* for membership", "A(y) is not completed; its terminal states are the classes meeting Suff(y), so the initial state is terminal", "A_C(y) keeps the initial state, the terminal states and the states of out-degree >= 2; an edge's length is the length of its label", "a fork of A(y) is a state of out-degree >= 2, or of out-degree >= 1 that is terminal"]
sources = ["appcw, appcw-ms (sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825), ch. 2, manuscript pp. 135-137 (section 2.6.1, the data kept with S(y), A(y), A_C(y)), 137-138 (the four operations), 138 (Prop. 2.6.1), 138-139 (pos = |y| - lc - |x|, last-pos = |y| - sc - |x|), 139-140 (Prop. 2.6.2 and the recurrences for LC, SC, NB; CS and Card Fact(y)), 140-141 (Prop. 2.6.3 and the shortcut remark), 141-143 (section 2.6.3, Figure 2.21, Prop. 2.6.4), 143-144 (longest repetition, Prop. 2.7.1; marker, Prop. 2.7.2), 153 (Problems 2.7.1, 2.7.2). Printed locators unknown.", "2k - 2 bound, A(y) lower example, marker reading: this record; exhaustive computation research/transformations-and-realisations/appcw2-index-operations/"]
dependencies = ["suffix-index-structures", "suffix-automaton-size-bounds"]
evidence = ["research/transformations-and-realisations/appcw2-index-operations/LOG.md", "research/transformations-and-realisations/appcw2-index-operations/ops.py", "research/transformations-and-realisations/appcw2-index-operations/check.py", "research/transformations-and-realisations/appcw2-index-operations/check_listcost.py", "research/transformations-and-realisations/appcw2-index-operations/check_figures.py", "research/transformations-and-realisations/appcw2-index-operations/runs/"]
```

# Index operations on suffix structures

Source: Lothaire, *Applied Combinatorics on Words*, chapter 2 (Crochemore,
Hancart: *Structures for indexes*), pinned manuscript `appcw-ms`, sections
2.6 and 2.7.1. Locators are manuscript pages; printed pages are unknown. The
structures $A(y)$, $A_C(y)$, $S(y)$ are defined in
[suffix-index-structures](../structures/suffix-index-structures.md); their
linear size is in [suffix-automaton-size-bounds](../laws/suffix-automaton-size-bounds.md).
Arguments are restated independently.

## Domain and operands

An *index* on a fixed text $y$ is a data type whose carrier is
$\mathrm{Fact}(y)$, with four queries for a word $x$ (pp. 137-138):

| query | input | answer |
|---|---|---|
| membership | any $x\in A^*$ | the longest prefix of $x$ in $\mathrm{Fact}(y)$ |
| position | $x\in\mathrm{Fact}(y)$ | $\mathrm{pos}_y(x)$ or $\mathrm{last\text{-}pos}_y(x)$ |
| number of occurrences | $x\in\mathrm{Fact}(y)$ | $\mathrm{Card}\,\mathrm{occ}_y(x)$ |
| list of positions | $x\in\mathrm{Fact}(y)$ | $\mathrm{occ}_y(x)$ |

Occurrences may overlap, and $\varepsilon$ occurs at every one of the $n+1$
cut points.

## Positions as right-context lengths

An occurrence of $x$ at $i$ leaves the right context $y[i+|x|..n-1]$ of length
$n-i-|x|$. Position is therefore a decreasing affine function of
right-context length, and (p. 138-139)

$$\mathrm{pos}_y(x)=n-\mathrm{lc}_y(x)-|x|,\qquad
\mathrm{last\text{-}pos}_y(x)=n-\mathrm{sc}_y(x)-|x|.$$

Both $\mathrm{lc}_y$ and $\mathrm{sc}_y$ depend only on $R_y(x)$, so they are
constant on the states of $A(y)$ (the source cites its Lemma 2.3.1).

## The four state tables (Prop. 2.6.2, pp. 139-140)

For a state $p$ with out-edges $(p,v,q)$, write $\ell=|v|$ ($\ell=1$ in
$A(y)$). The right language of $p$ is $R_y(u)$ for any $u$ reaching $p$, and
accepting paths from $p$ are in bijection with it. Reading off maxima, minima
and counts of that finite set gives

| table | meaning at $p=\delta(u)$ | recurrence |
|---|---|---|
| $LC$ | $\mathrm{lc}_y(u)$ | $0$ if $p$ has no out-edge, else $\max(\ell+LC[q])$ |
| $SC$ | $\mathrm{sc}_y(u)$ | $0$ if $p$ terminal, else $\min(\ell+SC[q])$ |
| $NB$ | $\mathrm{Card}\,R_y(u)=\mathrm{Card}\,\mathrm{occ}_y(u)$ | $[p\text{ terminal}]+\sum NB[q]$ |
| $CS$ | number of factors with prefix $u$ | $1$ if no out-edge, else $1+\sum(\ell-1+CS[q])$ |

$NB$ counts occurrences because $z\mapsto$ (the occurrence of $u$ followed by
right context $z$) is a bijection $R_y(u)\to\mathrm{occ}_y(u)$. $CS$ counts the
words $uz\in\mathrm{Fact}(y)$: one for $z=\varepsilon$, and through an edge of
length $\ell$ the $\ell-1$ words ending inside the edge plus those counted at
its target. In particular $\mathrm{Card}\,\mathrm{Fact}(y)=CS[\text{initial}]$
(p. 140). Each table is one post-order pass over a structure of linear size
(the source says $O(|y|)$ independently of the alphabet).

In a compact structure the walk for $x$ may stop inside an edge. Then
$\mathrm{end}(x)=p$ is the edge's target, $xw$ labels the path to it, and every
formula above uses $|xw|$ in place of $|x|$ (p. 139-140). Membership is the
same walk, stopped at the first mismatch (Prop. 2.6.1, p. 138); with
successor lists it costs $O(|u|\log\mathrm{Card}A)$ for the answer $u$.

**Evidence.** For every word over exactly $K$ letters up to renaming
($K=1$: lengths $\le 30$; $K=2$: $\le 16$; $K=3$: $\le 10$; $K=4$: $\le 8$) and
every factor $x$, the four tables on both $A(y)$ and $A_C(y)$ give exactly the
first and last positions, the occurrence count and the prefix-factor count of
the brute-force oracle; membership agrees for every query word over the
alphabet of $y$ plus one absent letter up to length $\min(n+1,5)$
(`check.py`, `runs/check_k*_N*.txt`). Standing: source-stated; computational
evidence over that range.

## Listing occurrences (Prop. 2.6.3, pp. 140-141)

From $p=\mathrm{end}(x)$, explore every path, carrying its label length
$\ell$. Each visit to a terminal state at length $\ell$ yields the occurrence
$n-\ell-|xw|$, and distinct paths yield distinct occurrences.

**Sharpened cost on $A_C(y)$ (ours).** If $x$ has $k$ occurrences, the
traversal explores at most $2k-2$ edges. *Argument.* Unfold the exploration
into a tree rooted at $p$. Every leaf is a state without out-edges, hence
terminal (the only such state is the one reached by $y$). Every non-terminal
node of $A_C(y)$ other than the initial state has out-degree at least $2$, and
$p$, if non-terminal, is such a node (the initial state is terminal). So every
non-terminal node of the tree has at least two children. The terminal nodes
number exactly $k$. A rooted tree whose internal non-terminal nodes have at
least two children and whose leaves are all among $k$ marked nodes has at most
$k-1$ unmarked nodes, so at most $2k-1$ nodes and $2k-2$ edges. Standing:
independently proved; no query exceeded it over the range above, and it is
attained for every $3\le n\le 12$ in the binary range
(`check_listcost.py`, `runs/check_listcost_k2_N12.txt`,
`runs/check_listcost_k3_N8.txt`).

**Why $A(y)$ needs shortcuts (the remark on p. 141).** On the uncompacted
$A(y)$ the same traversal for $y=ab^{n-1}$, $x=a$ ($k=1$) walks the whole
path $b^{n-1}$: $n-1$ edges for one occurrence. In the binary range this is
the maximum for $k=1$ at every length $2\le n\le 12$. The ratio of explored
edges to $k$ therefore grows linearly on $A(y)$ and stays below $2$ on
$A_C(y)$ (`check.py` reports both maxima by length). Standing: the example
is proved by inspection; maximality is computational evidence.

## Transducer of positions (section 2.6.3, Prop. 2.6.4, pp. 141-143)

**Construction.** Keep the states and edges of $A(y)$. Give the edge
$(p,a,q)$ the output $LC[p]-LC[q]-1$ and the terminal state $p$ the output
$LC[p]$. Along a path, outputs add. Equivalently the edge output is
$\mathrm{end\text{-}pos}_y(q)-\mathrm{end\text{-}pos}_y(p)-1$ with
$\mathrm{end\text{-}pos}=n-1-LC$; the initial state has $LC=n$ and
$\mathrm{end\text{-}pos}=-1$.

**Law.** Reading $u\in\mathrm{Fact}(y)$ from the initial state outputs
$\mathrm{pos}_y(u)$. If the path ends at a terminal state with output $t$,
then $u$ is a suffix and $\mathrm{pos}_y(u)+t=n-|u|$, the position of that
suffix occurrence (which is the *last* occurrence).

*Argument.* The sum telescopes: reading $u$ through states
$p_0,\dots,p_m$ outputs $\sum(LC[p_{i-1}]-LC[p_i]-1)=LC[p_0]-LC[p_m]-m
=n-\mathrm{lc}_y(u)-|u|=\mathrm{pos}_y(u)$. At a terminal end,
$t=\mathrm{lc}_y(u)$ and the sum is $n-|u|$. The source proves the same by
induction on $|u|$. Outputs are non-negative because an edge $p\to q$
extends every path from $q$, so $LC[p]\ge LC[q]+1$.

The point of the construction is that the first position is computed
*sequentially*, in real time when transitions cost $O(1)$: no table look-up
after the walk.

**Evidence.** Over the whole range above, the transduced output equals
$\mathrm{pos}_y(u)$ for every factor; the terminal clause holds whenever
the end state is terminal, and the end state is terminal exactly when
$\mathrm{last\text{-}pos}_y(u)=n-|u|$ (`check.py`, tags H4). Figure 2.21
($y=aabbabb$) is reproduced: 11 states, the only nonzero edge outputs are 2
on $\varepsilon\xrightarrow{b}$, 1 on $a\xrightarrow{b}$ and 1 on
$b\xrightarrow{a}$ (states named by their shortest words), terminal outputs
$7,4,3,0$, and reading $abb$ outputs $1$ and ends at a terminal state with
output $3$, giving the suffix occurrence $4$ (`check_figures.py`,
`runs/check_figures.txt`).

## Regularities (section 2.7.1, pp. 143-144)

**Longest repeated factor (Prop. 2.7.1).** For $k\ge2$, a longest factor
with at least $k$ occurrences is the longest word $L[p]$ of a state with
$NB[p]\ge k$ of maximal $L[p]$. For $k=2$ the table is unnecessary: take a
deepest *fork*. *Argument for $k=2$.* A fork has two accepting paths (two
out-edges, or one out-edge and the empty path), so $NB\ge2$. Conversely, if
$u$ is a longest repeated factor, its state $p$ cannot be a non-terminal
state of out-degree 1, since then every occurrence of $u$ continues by the
same letter $a$ and $ua$ would be a longer repeated factor; and $p$ is not
the sink, which has $NB=1$. Both terminal clauses matter: dropping
"out-degree $\ge1$ and terminal" from the fork test makes the answer wrong
(for example on $aa$, whose state $a$ has one out-edge and is terminal), which
the mutation test of the run confirms.

**Marker (Prop. 2.7.2).** The automaton answer is a shortest word $u$ whose
state has fewer than $k$ accepting paths, found by breadth-first search from
the initial state; it need not be a fork. *Reading.* The source defines a
marker as a shortest word with fewer than $k$ occurrences, which literally
admits non-factors (zero occurrences). The automaton method returns a
shortest **factor** with $1\le$ occurrences $<k$. Under the literal reading the
answer is instead the shorter of that factor and a shortest minimal forbidden
word, and the two readings differ: for $y=(ab)^3$, $k=2$, the factor answer
has length $5$ while $aa$ has length $2$. Over the range the factor reading
agrees with the oracle everywhere, and the literal reading differs on the
counts reported in the run files. Standing: the reading is ours; the
agreement is computational evidence.

**Evidence.** For $k=2,3,4$ both methods agree with the oracle on every word
of the range (`check.py`, tags H5).

## Boundaries

- $y=\varepsilon$ is outside the computed range; then $A(y)$ is one terminal
  state, $\mathrm{Fact}(y)=\{\varepsilon\}$, every table is $0$ or $1$ and no
  factor repeats.
- Occurrences overlap freely. Non-overlapping repetition is a different
  question (Problem 2.7.2, p. 153), not treated here.
- Costs: the tables are built in time linear in the structure. Queries cost
  the walk, $O(|x|\log\mathrm{Card}A)$ with successor lists, plus $O(k)$ for
  the list on $A_C(y)$ or $S(y)$.
