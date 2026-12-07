```toml
id = "suffix-index-structures"
kind = "structure"
notation = "y in A^*, n = |y|; Fact(y), Suff(y), Pref(y); R_y(u) = u^{-1} Suff(y) (right context); u ==_y v iff R_y(u) = R_y(v); T(y) suffix trie; S(y) compact suffix tree; A(y) suffix automaton; A_C(y) compact suffix automaton; F(y) factor automaton; I(y) minimal forbidden words; s_y suffix function; f_y suffix link on states"
standing = "source-stated (definitions and numbered results, appcw-ms ch. 2); the left-special description of states is independently-proved here with computational evidence"
statement = "The four index structures of a word are one construction seen through two operations: compaction (delete non-terminal states of out-degree 1) and minimisation (identify states with equal right language). T(y) compacts to S(y) and minimises to A(y); A(y) compacts, and S(y) minimises, to the same A_C(y). The states of A(y) are the classes of the right-context congruence ==_y on Fact(y); each class is a suffix-interval of its longest member, and the longest members are exactly the prefixes of y together with the left-special factors of y."
hypotheses = ["finite word y over an arbitrary alphabet A (no end marker)", "automata are not completed: the class of non-factors (empty right context) is not a state", "a fork is a state of out-degree >= 2, or of out-degree 1 that is terminal (appcw-ms p. 103, p. 132)"]
sources = ["appcw, appcw-ms (sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825), ch. 2, manuscript pp. 101-103 (intro; T(y), fork), 105 (suffix link s_y on the trie), 107-108 (position tree remark; S(y) as compaction), 110 (Prop. 2.2.3, Lemma 2.2.4), 116-121 (section 2.3: ==_y, end-pos, Lemmas 2.3.1-2.3.9, Theorem 2.3.10, Corollaries 2.3.11-2.3.12; A(y)), 124-125 (f_y, lg_y, solid edges, Prop. 2.4.5, Cor. 2.4.6), 132 (A_C(y), Prop. 2.5.1), 144-146 (I(y), Prop. 2.7.3), 147-148 (l_i, Theorem 2.8.1), 152 (Problem 2.3.1). Printed locators unknown.", "Left-special description of the states: independent argument in this record; exhaustive check research/transformations-and-realisations/appcw-index-structures/check_ls.py"]
dependencies = ["suffix-automaton-size-bounds"]
evidence = ["research/transformations-and-realisations/appcw-index-structures/LOG.md", "research/transformations-and-realisations/appcw-index-structures/runs/check_figures.txt", "research/transformations-and-realisations/appcw-index-structures/runs/check_ls.txt", "research/transformations-and-realisations/appcw-index-structures/runs/check_lengths.txt"]
```

# Suffix index structures: trie, tree, automaton and their compact forms

Source: Lothaire, *Applied Combinatorics on Words*, chapter 2 (Crochemore,
Hancart: *Structures for indexes*), pinned manuscript `appcw-ms`. Locators
are manuscript pages; printed pages are unknown. Arguments below are restated
independently.

## Formation

Fix $y\in A^*$, $n=|y|$. Every structure below is a deterministic automaton
whose language is $\mathrm{Suff}(y)$ (or $\mathrm{Fact}(y)$ for $F(y)$) and
whose initial state is the class of the empty word.

| structure | states | edges | terminals | locator |
|---|---|---|---|---|
| suffix trie $T(y)$ | $\mathrm{Fact}(y)$ | $u\xrightarrow{a}ua$ when $ua\in\mathrm{Fact}(y)$ | $\mathrm{Suff}(y)$, each with output its position | p. 103 |
| suffix tree $S(y)$ | forks and terminal nodes of $T(y)$ | maximal unary paths, labelled by nonempty words | $\mathrm{Suff}(y)$ | p. 108 |
| suffix automaton $A(y)$ | classes of $\equiv_y$ on $\mathrm{Fact}(y)$ | $[u]\xrightarrow{a}[ua]$ | classes meeting $\mathrm{Suff}(y)$ | pp. 116, 121 |
| compact suffix automaton $A_C(y)$ | forks, terminal states and the initial state of $A(y)$ | maximal unary paths | as in $A(y)$ | p. 132 |
| factor automaton $F(y)$ | classes of $u\mapsto u^{-1}\mathrm{Fact}(y)$ | as for $A(y)$ | all states | p. 152 (Problems 2.3.1-2.3.2) |

The edge rule of $A(y)$ is well defined because $\equiv_y$ is a right
congruence: $R_y(ua)=a^{-1}R_y(u)$.

Labels of $S(y)$ and $A_C(y)$ are stored as pairs (position, length) into
$y$, which must be kept with the structure (pp. 109, 133). Without that
convention the label total can be quadratic (distinct letters, p. 109).

## The compaction/minimisation square

```
        compact
 T(y) ---------> S(y)
   |               |
   | minimise      | minimise
   v               v
 A(y) ---------> A_C(y)
        compact
```

*Standing: source-stated* (p. 102 for minimise of $T$; p. 132 for both routes
to $A_C$). Why the square commutes: a state of $T(y)$ is a fork iff every
member of its $\equiv_y$-class is, because out-degree and terminality are
functions of the right context. Hence the classes kept by compacting $A(y)$
are exactly the classes of the nodes kept by compacting $T(y)$. Each
compacted edge is determined by its source class and first letter.
*Computational evidence:* the two routes give identical state and edge
counts for every word in the exhaustive range of
[suffix-automaton-size-bounds](../laws/suffix-automaton-size-bounds.md)
(route 1: compact the on-line $A(y)$; route 2: quotient the nodes of $S(y)$
by right context).

## The right-context congruence (section 2.3)

Write $\mathrm{endpos}(u)$ for the set of end positions of occurrences of
$u$. For factors, $u\equiv_y v$ iff $\mathrm{endpos}(u)=\mathrm{endpos}(v)$.
That equivalence is the computational definition used in the evidence.

* **Nesting** (Lemma 2.3.1, p. 117). If $u$ is a suffix of $v$, then
  $R_y(v)\subseteq R_y(u)$. Equal contexts force a common first end position
  and force the shorter word to be a suffix of the longer.
* **Intervals** (Lemma 2.3.2, p. 117). A class is a set of suffixes of its
  longest member $\mathrm{long}(C)$, closed under the intermediate suffixes.
  Its lengths therefore form an interval $(\,|s_y(\mathrm{long}\,C)|,\ |\mathrm{long}\,C|\,]$.
* **Laminarity** (Corollary 2.3.3, p. 117). Two right contexts are nested or
  disjoint. The contexts therefore form a tree under inclusion. Its parent
  map is the suffix link.
* **Suffix function** (p. 118). $s_y(v)$ is the longest suffix of $v$ not
  equivalent to $v$. It is constant on classes (Lemma 2.3.4) and lands on
  the longest member of its class (Lemma 2.3.6). $s_y(y)$ is the longest
  suffix of $y$ occurring at least twice (Lemma 2.3.5). The induced map on
  states is $f_y$, with $\mathrm{lg}(f_y(p))<\mathrm{lg}(p)$ (p. 125).
* **Terminal states** (Prop. 2.4.5, Cor. 2.4.6, p. 125). The terminal states
  are exactly the suffix path $\mathrm{last}, f_y(\mathrm{last}),\dots$ of
  the state of $y$. *Computational evidence:* checked on every word of the
  range (`sweep.py`).
* **Solid edges** (p. 124). The longest-path spanning tree consists of the
  edges with $\mathrm{lg}(q)=\mathrm{lg}(p)+1$.

### Left-special description of the states (independently proved)

**Law.** Let $\mathrm{LS}(y)$ be the set of factors $u$ for which $au$ and
$bu$ are factors for two distinct letters $a\ne b$. The map
$C\mapsto\mathrm{long}(C)$ is a bijection from the states of $A(y)$ onto
$\mathrm{Pref}(y)\cup\mathrm{LS}(y)$. Consequently
$$\mathrm{st}(y)=(n+1)+\bigl|\mathrm{LS}(y)\setminus\mathrm{Pref}(y)\bigr|.$$

*Argument.* By the interval property each class has a unique longest member.
Take a factor $u$ that is neither a prefix nor left special. Every
occurrence of $u$ starts at a position $\ge1$ and is preceded by the same
letter $a$. Then $\mathrm{endpos}(au)=\mathrm{endpos}(u)$, so $u$ is not
longest. Conversely, suppose $u$ is not longest, and let $a$ be the letter
before $u$ in a longer equivalent word. By intervals,
$\mathrm{endpos}(au)=\mathrm{endpos}(u)$. So every occurrence of $u$ is
preceded by $a$: $u$ is not a prefix (an occurrence at 0 has no predecessor)
and not left special. The empty word is a prefix and is alone in its class,
since only it ends at cut 0. The $n+1$ prefixes lie in distinct classes
because their first end positions differ.

*Standing:* independently-proved (above). *Computational evidence:* the
identity holds for all 31 685 words checked over 2, 3 and 4 letters, up to
lengths 14, 9 and 7 (`check_ls.py`, `runs/check_ls.txt`). Source location
of this formulation in the trilogy: unknown. The chapter's own
lower-bound argument (p. 122) is the special case "the prefix path has $n+1$
distinct states".

**Consequences.**

* $\mathrm{st}(y)=n+1$ iff every left-special factor of $y$ is a prefix of
  $y$. This holds for $a^n$, the case named in the source (p. 122). It also
  holds for every prefix of length $\le 2000$ of the Fibonacci word
  (computational evidence, `runs/extremal.txt`). The mechanism there is
  that the left-special factors of a characteristic Sturmian word are its
  prefixes. That fact is not located or recorded in this library yet, so
  the extension to all characteristic Sturmian prefixes is a conditional
  consequence here, not a recorded law.
* Each appended letter adds one state (the new prefix) and at most one
  more. A new left-special non-prefix factor can arise only as the clone
  of the class split in Theorem 2.3.10. This matches the source's
  increment of at most two (proof of Prop. 2.4.1, p. 122). *Computational
  evidence:* the increment lies in $\{1,2\}$ throughout the range.

## Evolution under appending a letter (Theorem 2.3.10, p. 120)

$\equiv_{wa}$ refines $\equiv_w$ (Lemma 2.3.7, p. 119). Let $z$ be the
longest suffix of $wa$ occurring in $w$. Apart from the new class of $wa$,
the only $\equiv_w$-class that can split is the class of $z$. It splits at
length $|z|$, and only when $z$ is not the longest member of its class
(Corollary 2.3.11, p. 121). If $a$ is new, nothing splits (Corollary
2.3.12). This is the cloning step of the on-line construction. That
construction is correct (Theorem 2.4.7, p. 128) and runs in
$O(n\log\mathrm{Card}A)$ time and $O(n)$ space (Theorem 2.4.8, p. 131).
*Standing: source-stated.*

## Forks and suffix links

The suffix link of a nonempty fork is a fork: in the trie (Prop. 2.2.3,
p. 110) and in $A(y)$ (Prop. 2.5.1, p. 132). Two right extensions $aub$,
$auc$ give $ub$, $uc$, and terminality of $au$ gives terminality of $u$.
This is what lets suffix links survive compaction. In $S(y)$ the link of a
fork reached by edge $(p,q)$ is found by re-reading that edge's label from
$s_y(p)$, dropping its first letter when $p$ is the root (Lemma 2.2.4,
p. 110). *Standing: source-stated.*

## Derived structures

* **Minimal forbidden words** (pp. 144-146). $I(y)=(A\,\mathrm{Fact}(y))\cap(\mathrm{Fact}(y)\,A)\cap(A^*\setminus\mathrm{Fact}(y))$
  is finite. Its trie is read off $A(y)$ breadth-first: an edge $p\xrightarrow{a}$
  is missing in $A(y)$ while $f_y(p)\xrightarrow{a}$ exists (Prop. 2.7.3).
  *Computational evidence:* Figure 2.22's examples (`c`, `babba` in
  $I(aabbabb)$ over $\{a,b,c\}$) are reproduced. The full set is
  `c, aaa, aba, baa, bbb, babba` (`runs/check_figures.txt`).
* **Matching statistics** (pp. 147-148). $\ell_i$ is the length of the
  longest factor of $x$ ending at position $i$ of $y$. It is computed by
  walking $A(x)$ with $f_x$ as failure function and resetting
  $\ell\leftarrow\mathrm{lg}(p)+1$ after a failure. That reset is correct
  by Lemma 2.3.6. The walk uses fewer than $2|y|$ moves (Theorem 2.8.1).
  *Computational evidence:* Figure 2.23's row is reproduced. Brute force
  agrees on all 259 842 binary pairs with $|x|\le6$ and $|y|\le10$. Moves
  were counted as edge moves plus suffix-link moves (this record's reading
  of "transitions"); their maximum was $1.9|y|$ (`runs/check_lengths.txt`).
* **Factor automaton** (Problem 2.3.1, p. 152, an exercise statement). If
  the last letter of $y$ occurs nowhere else, $F(y)$ has the same states and
  edges as $A(y)$. *Computational evidence only:* this held for every
  qualifying word in the sweep range.

## Boundary cases

* $y=\varepsilon$: $T,S,A,A_C$ each have the single initial terminal state
  and no edges. $I(\varepsilon)=A$ (p. 147).
* The empty word's class is $\{\varepsilon\}$ because only it ends at cut
  0. So the initial state of $A(y)$ is never merged.
* No end marker is used. Suffixes that are prefixes of other suffixes stay
  as terminal internal nodes, which is why $S(y)$ has $n+1$ terminal nodes
  but possibly fewer than $n$ leaves.

## Not covered here

Index operations (section 2.6: membership, first/last position, occurrence
counts, position lists, the position transducer, Props. 2.6.1-2.6.4) and the
conjugate search (Prop. 2.8.3, p. 151) are recorded only by locator. The
algorithms' code and their complexity proofs are not restated. Position-tree
and suffix-array material is mentioned in the source only in passing (p. 107,
p. 154).
