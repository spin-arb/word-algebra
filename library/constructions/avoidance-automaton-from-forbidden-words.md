```toml
id = "avoidance-automaton-from-forbidden-words"
kind = "construction"
notation = "A a finite alphabet; Fact(y) the factors of y in A^*; I(y) = (A Fact(y)) ∩ (Fact(y) A) \\ Fact(y), the minimal forbidden words of y over A; for a finite I ⊆ A^+, Av(I) the words with no factor in I; Trie(I) the trie of I (its states are the prefixes of words of I); A(y) the suffix automaton with suffix link f; F(y) the minimal deterministic (non-completed) automaton of Fact(y)"
standing = "ForbiddenWords and Prop. 2.7.3 are source-stated (appcw-ms ch. 2, section 2.7.2) and computationally verified; the solutions of Problems 2.7.3 and 2.7.4 are ours: the avoidance automaton and the identity Av(I(y)) = Fact(y) are independently proved; minimality of the trimmed avoidance automaton of I(y) is computational evidence only (superseded 2026-12-08: it is Crochemore-Mignosi-Restivo 1998 Theorem 7, re-derived in library/laws/forbidden-word-automaton-minimality.md)"
statement = "A factorial language is determined by its minimal forbidden words. ForbiddenWords reads the trie of I(y) off A(y) and its suffix link in one breadth-first pass. Conversely, for any finite I, completing Trie(I) with failure transitions and deleting the states whose word has a suffix in I gives a deterministic automaton with at most ||I|| + 1 states accepting Av(I) (Problem 2.7.3). Applied to I = I(y) it accepts exactly Fact(y) (Problem 2.7.4), and on every word of the computed range its trimmed form has exactly as many states as F(y)."
hypotheses = ["finite word y; the ambient alphabet A may contain letters absent from y", "I finite and not containing the empty word (if it did, Av(I) would be empty)", "automata are not completed: transitions into a forbidden state are deleted"]
sources = ["appcw, appcw-ms (sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825), ch. 2, manuscript pp. 144-146 (definition of I(y), its characterisation, algorithm ForbiddenWords, Figure 2.22, Prop. 2.7.3), 146-147 (Prop. 2.7.4), 151 (notes: forbidden words in the DCA compression method), 153 (Problems 2.7.3 and 2.7.4, statements only). Printed locators unknown.", "Solutions of Problems 2.7.3 and 2.7.4 and the minimality observation: this record; exhaustive computation research/transformations-and-realisations/appcw2-index-operations/"]
dependencies = ["suffix-index-structures", "suffix-automaton-size-bounds", "suffix-index-operations"]
evidence = ["research/transformations-and-realisations/appcw2-index-operations/LOG.md", "research/transformations-and-realisations/appcw2-index-operations/ops.py", "research/transformations-and-realisations/appcw2-index-operations/check.py", "research/transformations-and-realisations/appcw2-index-operations/check_avoid.py", "research/transformations-and-realisations/appcw2-index-operations/check_figures.py", "research/transformations-and-realisations/appcw2-index-operations/runs/"]
```

# From a word to its forbidden words and back

Source: Lothaire, *Applied Combinatorics on Words*, chapter 2 (Crochemore,
Hancart: *Structures for indexes*), pinned manuscript `appcw-ms`, section
2.7.2 and Problems 2.7.3-2.7.4. Locators are manuscript pages; printed pages
are unknown. The structures are defined in
[suffix-index-structures](../structures/suffix-index-structures.md), the
count bound on $I(y)$ is in
[suffix-automaton-size-bounds](../laws/suffix-automaton-size-bounds.md), and
the tables used below in
[suffix-index-operations](../operators/suffix-index-operations.md).
Arguments are restated independently.

## Minimal forbidden words

A word is *forbidden* in $y$ if it is not a factor, and *minimal forbidden*
if moreover all its proper factors are factors (p. 144). Since factors are
closed under taking factors, it suffices that the two maximal proper factors
are factors: $w=a u b$ (or $w$ a single letter) is minimal forbidden iff
$au,ub\in\mathrm{Fact}(y)$ and $aub\notin\mathrm{Fact}(y)$. Hence

$$I(y)=(A\cdot\mathrm{Fact}(y))\cap(\mathrm{Fact}(y)\cdot A)\setminus\mathrm{Fact}(y),$$

a finite set whose words have length at most $n+1$. It depends on the ambient
alphabet: every letter of $A$ absent from $y$ is a minimal forbidden word.
$I(y)$ is factor-free (no word of it is a proper factor of another), so its
trie has its terminal states exactly at the leaves.

## Construction 1: ForbiddenWords (Prop. 2.7.3, pp. 144-146)

Traverse $A(y)$ breadth-first from the initial state, copying the spanning
tree of first visits into a trie $M$; so the trie node copied from a state $p$
is labelled by the *shortest* word reaching $p$. At each visited state $p$
and letter $a$:

- if $\delta(p,a)$ is undefined and either $p$ is initial or
  $\delta(f(p),a)$ is defined, add a terminal leaf below $p$'s copy by $a$;
- if $\delta(p,a)$ is defined and not yet visited, add its copy and continue.

*Why it is exactly $I(y)$.* Let $u$ be the shortest word reaching $p$ and
$u=bv$. Since $v$ is shorter, it reaches a different state; as the longest
proper suffix of $u$, it reaches $f(p)$. So the test says: $ua$ is not a
factor, while $u$ and $va$ are, i.e. $ua\in I(y)$. Conversely, if $ua\in
I(y)$ with $u=bv$ nonempty, the state $p=\delta(u)$ differs from that of $v$
(they have different right contexts: $a$ extends $v$ but not $u$), so $u$ is
still the shortest word of $p$ (any shorter word of $p$ would be a suffix of
$u$, hence $v$ or a suffix of it, and every suffix of $v$ extends by $a$).
The test fires at $p$. For $u=\varepsilon$, $a\notin\mathrm{alph}(y)$ and
the initial-state clause fires. With successor lists the pass costs
$O(n\log\mathrm{Card}A)$ (the source's bound). Counting the leaves this
way gives Prop. 2.7.4.

The trie contains a copy of every state of $A(y)$. Copies with no terminal
leaf below them are useless and may be pruned (caption of Figure 2.22); after
pruning, the trie is $\mathrm{Trie}(I(y))$.

**Evidence.** On every word of the range below, with the ambient alphabet
the letters of $y$ plus one absent letter, the trie accepts exactly the
oracle's $I(y)$, with no duplicates (`check.py`, tag H6). Figure 2.22 is
reproduced: for $y=aabbabb$ over $\{a,b,c\}$,
$I(y)=\{c,aaa,aba,baa,bbb,babba\}$, and the useless copies are exactly those
of $aab$ and $aabb$, the spine states 3 and 4 named in the caption
(`check_figures.py`, `runs/check_figures.txt`). Removing the
"$p$ initial or $\delta(f(p),a)$ defined" test makes the check fail, as the
mutation test confirms.

## Construction 2: the avoidance automaton of a finite set (Problem 2.7.3)

The source states the problem only; this solution is ours. Let $I\subseteq
A^+$ be finite and $\|I\|$ its total length.

1. Build $\mathrm{Trie}(I)$: states are the prefixes of words of $I$.
2. In breadth-first order define for each state $s$ its failure $\phi(s)$,
   the longest proper suffix of $s$ that is a state, and the total
   transition $\Delta(s,a)$: the child $sa$ if it is a state, otherwise
   $\Delta(\phi(s),a)$ (and the root for the root).
3. Mark $s$ *bad* if $s\in I$ or $\phi(s)$ is bad.
4. Delete the bad states and every transition into them. All remaining
   states are accepting; the root is initial.

**Law.** The result is a deterministic automaton with at most $\|I\|+1$
states accepting $\mathrm{Av}(I)$, so $\mathrm{Av}(I)$ is regular.

*Argument.* By induction on $|w|$, $\Delta(\text{root},w)$ is the longest
suffix of $w$ that is a prefix of a word of $I$ (the usual invariant of
failure-function matchers). A suffix of $w$ in $I$ is a prefix of a word of
$I$, hence a suffix of that longest suffix; so some suffix of $w$ lies in $I$
iff the state reached is bad. A word has a factor in $I$ iff one of its
prefixes has a suffix in $I$, iff the run passes through a bad state. Deleting
bad states therefore rejects exactly the words with a factor in $I$.

**Evidence.** All 4525 sets of one to three nonempty words of length at most
4 over $\{a,b\}$, each compared with the definition on all 1023 words of
length at most 9: no disagreement; state count never above $\|I\|+1$
(`check_avoid.py`, `runs/check_avoid.txt`). Standing: independently proved;
computational evidence over that range.

## Construction 3: $F(y)$ from the trie of forbidden words (Problem 2.7.4)

The source states the problem only; this solution is ours.

**Law (independently proved).** For every factorial language $L$ with set
of minimal forbidden words $\mathrm{MF}(L)$, $\mathrm{Av}(\mathrm{MF}(L))=L$.
*Argument.* Words of $L$ have only factors in $L$, none forbidden. If
$w\notin L$, a shortest factor of $w$ outside $L$ has all its proper factors
in $L$, so it lies in $\mathrm{MF}(L)$ and $w$ does not avoid it. With
$L=\mathrm{Fact}(y)$ and $\mathrm{MF}(L)=I(y)$: Construction 2 applied to
the trie of $I(y)$ accepts exactly $\mathrm{Fact}(y)$. Composing with
Construction 1 gives $y\mapsto A(y)\mapsto\mathrm{Trie}(I(y))\mapsto$ an
automaton of $\mathrm{Fact}(y)$, i.e. a solution to Problem 2.7.4.

**Observation (computational evidence; conjectured before computing).** After
deleting unreachable states, the automaton of Construction 3 is the minimal
automaton $F(y)$: on every word of the range its state count equals the
number of distinct right languages $u^{-1}\mathrm{Fact}(y)$, $u\in
\mathrm{Fact}(y)$, and Moore refinement merges none of its states. So the
pruned trie of $I(y)$ yields an automaton that can be smaller than $A(y)$;
by Problem 2.3.1 the two have the same states when the last letter of $y$
occurs nowhere else in $y$. The step that would prove it in
general is to show that two distinct prefixes of words of $I(y)$ never have
the same right language in $\mathrm{Fact}(y)$; when one is a suffix of the
other this follows from minimality (if $v$ is a proper suffix of $u$ and
$ut\in I(y)$, then $vt\in\mathrm{Fact}(y)$ but $ut\notin$), but the
non-suffix case is open here. Whether this is a published theorem is
`unknown` to this record: the chapter's notes cite forbidden words only for
the DCA compression method (p. 151), and no other source was read.

**Evidence.** All words over exactly $K$ letters up to renaming
($K=1$: lengths $\le 30$; $K=2$: $\le 16$; $K=3$: $\le 10$; $K=4$: $\le 8$),
ambient alphabet one letter larger: the language of the trimmed automaton,
enumerated to length $n+1$, equals $\mathrm{Fact}(y)$, and its state count
equals that of $F(y)$ (`check.py`, tags H8; summary line
"H8 trimmed avoidance automaton of I(y) vs F(y)").

**Update (2026-12-08; the Observation above and its verdict are kept as
recorded).** The minimality is a published theorem: Crochemore, Mignosi and
Restivo, *Automata and forbidden words*, IPL 67 (1998), Theorem 7, whose
case (i) settles the non-suffix case by first-occurrence end positions. It
is re-derived, with a general criterion (the states are the
future-shrinking words, and minimality is injectivity of the right language
on them), its extension to circular words and aperiodic minimal subshifts,
and the cases where it fails, in
[forbidden-word-automaton-minimality](../laws/forbidden-word-automaton-minimality.md).
The pruned trie of $I(y)$ therefore has exactly $|F(y)|$ internal nodes.

## Boundaries and what is forgotten

- $I(y)$ forgets nothing: it determines $\mathrm{Fact}(y)$ (Construction 3),
  and $y$ is the unique word of maximal length in $\mathrm{Fact}(y)$, so the
  pair (ambient alphabet, $I(y)$) determines $y$.
- $I(y)$ depends on the ambient alphabet only through the letters absent from
  $y$, each contributing itself.
- Construction 2 is the classical failure-function matcher turned into an
  acceptor of the complement of $A^*IA^*$. It needs $I$ only as a set; when
  $I$ is not factor-free some trie states are bad on arrival.
