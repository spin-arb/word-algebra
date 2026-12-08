+++
id = "forbidden-word-automaton-minimality"
kind = "law"
notation = "A finite alphabet; L ⊆ A^* factorial; MF(L) its minimal forbidden words; A(L) the trimmed failure-completed trie of MF(L) (Construction 2 of library/constructions/avoidance-automaton-from-forbidden-words.md, possibly infinite); fut(w) = w^{-1}L; for nonempty w, w' is w without its first letter; S(L) = {ε} ∪ {w ∈ L \\ {ε} : fut(w) ≠ fut(w')}; for bi-extendable L, X^+ the right-infinite words all of whose factors lie in L, C(s) = {y : sy ∈ X^+}, LS∞ = {y ∈ X^+ : ay, by ∈ X^+ for two letters a ≠ b}, LS_n the left-special factors of length n, ℓ(v) the number of left extensions of v, s(n) = p(n+1) − p(n)"
standing = "Theorem A, Theorem B, Theorem C and the boundary examples: independently proved here, no second reader. Corollary 1 (finite words) is source-stated in Crochemore-Mignosi-Restivo 1998 Theorem 7 and re-derived here; Corollary 2 (primitive circular words) is source-stated in Fici-Restivo-Rizzo Theorem 4 and re-derived here as a case of Theorem B; Corollary 3 (aperiodic minimal subshifts with finitely many infinite left-special words) is ours. Whether Theorems A-C are published is unknown beyond the two papers read. Finite checks are computational evidence."
statement = "The states of A(L) are exactly the future-shrinking words S(L), and w ↦ fut(w) maps A(L) onto the minimal automaton of L; so A(L) is minimal iff fut is injective on S(L) (Theorem A). For bi-extendable L, injectivity holds whenever every follower set C(s) is strictly larger in cardinality than LS∞; then S(L) \\ {ε} is the set of left extensions cv of left-special factors v and |S(L) ∩ A^n| = Σ_{v ∈ LS_{n−1}} ℓ(v) (Theorems B, C). This covers finite words (CMR 1998), primitive circular words (FRR) and aperiodic minimal subshifts with finitely many infinite left-special words, and fails for finite sets of two or more words, for ^ω b a b^ω and for some subshifts of finite type."
hypotheses = ["Theorem A: L factorial, any alphabet size, MF(L) possibly infinite", "Theorems B, C: L factorial and bi-extendable (the language of a two-sided subshift)", "Corollary 3: X infinite and minimal, LS∞ countable (e.g. liminf s(n) finite)"]
sources = ["appcw, appcw-ms (sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825), ch. 2, manuscript pp. 144-147 (minimal forbidden words, ForbiddenWords) and p. 153 (Problems 2.7.3, 2.7.4, statements only), as recorded by library/constructions/avoidance-automaton-from-forbidden-words.md. Printed locators unknown.", "M. Crochemore, F. Mignosi, A. Restivo, Automata and forbidden words, Information Processing Letters 67(3) (1998) 111-117; author copy hal-00619578 (PDF sha256 5a8a69f0405fe2a9c382092b5747f7bbfdb0bf649c116579e0fe44f3a4b890aa, fetched 2026-12-08, not vendored): Theorem 3 (Lang A(M) = L(M)), Theorem 7 (minimality for F(v)), the example M = {aa, ba} after Theorem 7. Page numbers of the journal printing: unknown (author copy pp. 7-8).", "G. Fici, A. Restivo, L. Rizzo, Minimal forbidden factors of circular words, arXiv:1707.04450 (PDF sha256 288b180096ea7026ba704891d32f562c0e80cd1f08f6c7cb675927233ac3083b, fetched 2026-12-08, not vendored): Theorem 4 (minimality for primitive circular words).", "Theorems A-C, Corollary 3, the counterexamples and all checks: this record; research/construction-discovery/forbidden-word-automaton-minimality/"]
dependencies = ["library/constructions/avoidance-automaton-from-forbidden-words.md (Construction 2 and its invariant; Construction 3, Av(MF(L)) = L)"]
+++

# When the trie of minimal forbidden words is a minimal automaton

The avoidance-automaton record turns the trie of a set of forbidden words
into a deterministic automaton (its Construction 2), and applied to the
minimal forbidden words $\mathrm{MF}(L)$ of a factorial language $L$ this
automaton accepts $L$ (its Construction 3). That record observed, on finite
ranges, that for the factors of one finite word the result is the minimal
automaton, and left the non-suffix case of a proof open. The case is a
published theorem (Crochemore, Mignosi and Restivo 1998, Theorem 7, read in
the author copy cited above), and so is its analogue for circular words
(Fici, Restivo and Rizzo, Theorem 4). This record places both inside one
criterion and extends them.

## Notation

$L\subseteq A^*$ is factorial: closed under taking factors. For $w\in L$,
$\mathrm{fut}(w)=\{z: wz\in L\}$, the right language. Deleting the first
letter of a nonempty $w$ gives $w'$. Because $L$ is factorial,
$\mathrm{fut}(w)\subseteq\mathrm{fut}(w')$ always. Call $w$
*future-shrinking* when the inclusion is strict, and let
$S(L)=\{\varepsilon\}\cup\{w\ne\varepsilon \text{ future-shrinking}\}$.

$\mathcal A(L)$ is Construction 2 applied to $I=\mathrm{MF}(L)$: the trie of
$\mathrm{MF}(L)$, completed by failure transitions, with the bad states
deleted. When $\mathrm{MF}(L)$ is infinite the construction still defines a
deterministic automaton, with infinitely many states; the invariant of
Construction 2 (the state reached by $w$ is the longest suffix of $w$ that is
a trie node) uses only that failures are longest proper suffixes, so it holds
unchanged.

## Theorem A (states and the quotient onto the minimal automaton)

**(A1)** The states of $\mathcal A(L)$ are exactly the words of $S(L)$.

**(A2)** The right language of the state $s$ is $\mathrm{fut}(s)$, every
right language $\mathrm{fut}(w)$, $w\in L$, is that of the state
$s(w)$ = the longest suffix of $w$ in $S(L)$, and
$s\mapsto\mathrm{fut}(s)$ is a surjective automaton morphism onto the minimal
(partial) automaton of $L$. Hence $\mathcal A(L)$ is minimal iff
$\mathrm{fut}$ is injective on $S(L)$, and the number of its states that the
minimal automaton merges is $|S(L)|-|\{\mathrm{fut}(w):w\in L\}|$.

*Proof of A1.* Every proper prefix $p$ of a word of $\mathrm{MF}(L)$ is a
factor of a word all of whose proper factors are in $L$, so $p\in L$ and no
suffix of $p$ is forbidden; such nodes are good. The words of $\mathrm{MF}(L)$
are bad. So the states are $\{\varepsilon\}$ together with the proper
prefixes of minimal forbidden words; each is reachable, by reading itself.
It remains to show that a nonempty $p\in L$ is a proper prefix of a minimal
forbidden word iff it is future-shrinking.

($\Rightarrow$) Let $px\in\mathrm{MF}(L)$, $x\ne\varepsilon$. The proper
suffix $p'x$ of $px$ is in $L$, and $px$ is not, so
$x\in\mathrm{fut}(p')\setminus\mathrm{fut}(p)$.

($\Leftarrow$) Let $z$ be a shortest word of
$\mathrm{fut}(p')\setminus\mathrm{fut}(p)$. It is nonempty since
$\varepsilon$ is in both; write $z=xc$ with $c$ a letter. Then $x\in
\mathrm{fut}(p')$ (factorial), and by minimality of $z$, $x\in
\mathrm{fut}(p)$. So $px\in L$, $p'xc\in L$, $pxc\notin L$. Every proper
factor of $pxc$ is a factor of $px$ or of $p'xc$, hence in $L$. So
$pxc\in\mathrm{MF}(L)$ and $p$ is a proper prefix of it. $\square$

*Proof of A2.* Construction 3 gives
$\mathrm{Lang}\,\mathcal A(L)=\mathrm{Av}(\mathrm{MF}(L))=L$; the automaton is
deterministic and the state $s$ is reached by reading $s$, so its right
language is $s^{-1}L=\mathrm{fut}(s)$. For $w\in L$ the state reached is the
longest suffix of $w$ that is a node, which by A1 is the longest suffix
$s(w)$ lying in $S(L)$; directly, going from $w$ to $s(w)$ deletes first
letters only from words that are not future-shrinking, so
$\mathrm{fut}(w)=\mathrm{fut}(s(w))$. The minimal automaton of $L$ is the
automaton of right languages; a deterministic automaton whose states are all
reachable and co-reachable is minimal iff distinct states have distinct right
languages, and the map to right languages commutes with transitions because
$\mathrm{fut}(sa)=a^{-1}\mathrm{fut}(s)$. $\square$

**Lemma (suffix case).** If $u\in S(L)$ and $v$ is a proper suffix of $u$,
then $\mathrm{fut}(u)\ne\mathrm{fut}(v)$. *Proof.* Take $ux\in\mathrm{MF}(L)$
(A1). The word $vx$ is a suffix of the proper suffix $u'x$, so $vx\in L$,
while $ux\notin L$. $\square$

So injectivity can only fail between two states neither of which is a
suffix of the other. This is case (ii) of the 1998 proof, stated for any
factorial language.

## Corollary 1 (finite words; Crochemore-Mignosi-Restivo 1998, Theorem 7)

For $L=\mathrm{Fact}(y)$, $y$ finite, $\mathcal A(L)$ is the minimal factor
automaton $F(y)$, and $|F(y)|$ equals the number of proper prefixes of
minimal forbidden words of $y$ (counting $\varepsilon$).

*Proof (the 1998 argument, in the notation here).* Let $s\ne t$ in $S(L)$
with equal futures. The longest word of $\mathrm{fut}(s)$ is
$y[e+1..|y|]$ where $e$ is the end of the first occurrence of $s$; equal
futures force equal first ends $e$. Then $s$ and $t$ are both suffixes of
$y[1..e]$, so one is a suffix of the other, contradicting the Lemma.
$\square$

## Theorem B (bi-extendable languages: follower sets against left-special infinite words)

Let $L$ be factorial and bi-extendable, i.e. the language of a two-sided
subshift $X$. Suppose

$$(\ast)\qquad |C(s)|>|LS_\infty|\quad\text{for every } s\in L$$

(cardinalities, possibly infinite). Then:

- **(B1)** $\mathrm{fut}$ is injective on $S(L)$, so $\mathcal A(L)$ is the
  minimal automaton of $L$;
- **(B2)** for every left-special $v$ and distinct left extensions $a,b$ of
  $v$, $\mathrm{fut}(av)\not\subseteq\mathrm{fut}(bv)$.

*Proof.* $y\in C(s)$ iff every prefix of $y$ lies in $\mathrm{fut}(s)$, so
equal futures give equal follower sets. (B1) Let $s\ne t$ in $S(L)$ with
$\mathrm{fut}(s)=\mathrm{fut}(t)$. By the Lemma neither is a suffix of the
other, so they have a longest common suffix $u$ and $au$, $bu$ are suffixes
of $s$, $t$ with letters $a\ne b$. For $y\in C(s)=C(t)$ both $sy$ and $ty$ lie
in $X^+$, hence so do their suffixes $auy$ and $buy$, and $uy\in LS_\infty$.
Since $y\mapsto uy$ is injective, $|C(s)|\le|LS_\infty|$, against $(\ast)$.
(B2) If $\mathrm{fut}(av)\subseteq\mathrm{fut}(bv)$ then
$C(av)\subseteq C(bv)$, so for $y\in C(av)$ both $avy$ and $bvy$ are in
$X^+$ and $vy\in LS_\infty$; again $|C(av)|\le|LS_\infty|$. $\square$

$(\ast)$ is sufficient, not necessary: for the full shift
$\mathrm{MF}(L)=\emptyset$, $\mathcal A(L)$ has one state, and $(\ast)$ fails.

## Theorem C (the states of a bi-extendable language, level by level)

Let $L$ be bi-extendable. Then
$S(L)\setminus\{\varepsilon\}\subseteq\{cv: v\in LS, cv\in L\}$, so
$|S(L)\cap A^n|\le\sum_{v\in LS_{n-1}}\ell(v)=s(n-1)+|LS_{n-1}|$, with
equality at every $n$ under $(\ast)$. Under $(\ast)$, therefore, the minimal
automaton of $L$ has exactly $p(n)+\sum_{m<n}|LS_m|$ states of depth
(word length) at most $n$; for a binary language,
$\sum_{v\in LS_{n-1}}\ell(v)=2s(n-1)$.

*Proof.* Bi-extendability gives $\mathrm{fut}(v)=\bigcup_c\mathrm{fut}(cv)$
over the left extensions $c$ of $v$: every $z$ with $vz\in L$ has some $c$
with $cvz\in L$. If $v$ has one left extension $c$ then
$\mathrm{fut}(cv)=\mathrm{fut}(v)$ and $cv\notin S(L)$. Under $(\ast)$, (B2)
says no $\mathrm{fut}(cv)$ contains another, so each is a proper subset of
the union, and every $cv$ with $v$ left-special is future-shrinking. The
count: $\sum_{v\in L_{n-1}}(\ell(v)-1)=p(n)-p(n-1)$ for bi-extendable
languages, and summing $s(m)+|LS_m|$ over $m<n$ gives
$p(n)-1+\sum_{m<n}|LS_m|$ states of positive length at most $n$. $\square$

For a Sturmian language this gives exactly two states of each positive
length, $2n+1$ of length at most $n$.

## Corollary 2 (primitive circular words; Fici-Restivo-Rizzo, Theorem 4)

Let $X$ be the orbit of $w^{\mathbb Z}$ with $w$ primitive (so $L$ is the
factor language of the circular word $[w]$). Every $y\in X^+$ is a shift of
$w^\omega$; if $ay$ and $by$ are both shifts of $w^\omega$, say
$\sigma^i(w^\omega)$ and $\sigma^j(w^\omega)$, then
$\sigma^{i+1}(w^\omega)=\sigma^{j+1}(w^\omega)$, so $i\equiv j$ mod $|w|$ by
primitivity and $a=b$. So $LS_\infty=\emptyset$, $(\ast)$ holds because each
$C(s)$ is nonempty, and $\mathcal A(L)$ is minimal. Theorem C adds that its
states are $\varepsilon$ and the left extensions of the left-special
factors, all of length at most the length at which left-special factors
stop.

## Corollary 3 (aperiodic minimal subshifts; ours)

Let $X$ be infinite and minimal with $LS_\infty$ countable; this holds when
$\liminf_n s(n)<\infty$, since $k$ distinct words of $LS_\infty$ have $k$
distinct left-special prefixes of each large length, each contributing at
least 1 to $s(n)=\sum_{v\in L_n}(\ell(v)-1)$. An infinite minimal one-sided
subshift has no isolated points, so each cylinder $[s]^+$ is uncountable, and
$y\mapsto sy$ is a bijection $C(s)\to[s]^+$. So $(\ast)$ holds:
$\mathcal A(L)$ is the (infinite) minimal automaton of $L$, with the level
counts of Theorem C. This covers Sturmian and Arnoux-Rauzy words, and all
uniformly recurrent words of linear complexity, whose first differences are
bounded (Cassaigne 1996, a pointer only, not read here).

## Boundary: where minimality fails

Each case is exact.

- **Two or more words.** $L=\mathrm{Fact}\{a,b\}=\{\varepsilon,a,b\}$: the states
  $a$, $b$ both have future $\{\varepsilon\}$. Among the 1891 pairs of
  distinct words of length 1 to 5 over $\{a,b\}$, $\mathcal A$ of the factor
  language is non-minimal for 1443 (`check.py`, tag X). The first-end
  argument of Corollary 1 has nothing to pin.
- **Not bi-extendable.** $M=\{aa,ba\}$, $L=b^*+ab^*$ (the factors of
  $ab^\omega$; the 1998 example): the states $a$ and $b$ have future $b^*$.
- **$(\ast)$ is sharp in kind.** Let $X$ be the orbit closure of
  ${}^\omega b\,a\,b^\omega$, so $L=b^*\cup b^*ab^*$ and
  $\mathrm{MF}(L)=\{ab^ka:k\ge0\}$. The right languages are $L$ (for
  $\varepsilon$ and every $b^k$) and $b^*$ (for every word containing $a$),
  so the minimal automaton has 2 states, while every $ab^k$ is a state of
  $\mathcal A(L)$ with future $b^*$: infinitely many states merge into one.
  Here $C(ab^k)=\{b^\omega\}=LS_\infty$, so $(\ast)$ fails by exactly one
  element. (By hand from the definitions.)
- **Subshifts of finite type.** $M=\{acb,bcb\}$ over $\{a,b,c\}$: $L=\mathrm{Av}(M)$
  is a bi-extendable SFT, and the states $ac$, $bc$ have the same future
  (words avoiding $M$ that do not begin with $b$), as do $a$ and $b$; 5
  states, minimal automaton 3 (`check.py`, tag R, Moore refinement). Here
  $LS_\infty$ is uncountable. Of the 615 antifactorial sets of one or two
  words of length 2 or 3 over $\{a,b,c\}$, 81 give a non-minimal
  $\mathcal A(M)$; the golden-mean set $\{bb\}$ and $\{aa,bb\}$ give minimal
  ones.

## What this adds to the source and to the 1998 paper

- Problem 2.7.4 of appcw ch. 2 asks for the factor automaton from the trie of
  $I(y)$; the minimality the avoidance-automaton record observed is
  Corollary 1, now attributed and proved.
- The 1998 paper remarks that minimality "seems to be exceptional"
  (author copy p. 7). Theorem A says exactly when it holds (injectivity of
  the future on future-shrinking words), and Theorem B gives a structural
  reason covering finite, circular and aperiodic minimal cases at once: a
  merge of two incomparable states would make every common follower a
  left-special infinite word.
- Theorem C identifies the states of the minimal automaton of a
  linear-complexity minimal subshift with the left extensions of its
  left-special factors.

## Evidence

`research/construction-discovery/forbidden-word-automaton-minimality/`:

- `check.py` (`runs/check.txt`): all words over exactly 1, 2, 3, 4 letters up
  to renaming, lengths $\le$ 18, 14, 10, 8 (ambient alphabet
  $\mathrm{alph}(y)$): A1 (trie proper prefixes $=S$), language, state count
  $=|S|=$ number of futures $=$ Moore classes; no failure. Pairs of words
  (tag X) and antifactorial sets (tag R) as above; A2 (minimal iff injective
  on $S$) never fails.
- `check_infinite.py` (`runs/check_infinite.txt`, M = 64;
  `runs/check_infinite_M160.txt`, M = 160): Fibonacci, Thue-Morse,
  period-doubling, Tribonacci, regular paperfolding, Chacon, $(aab)^\omega$,
  $ab^\omega$, factor sets saturated. For every word except $ab^\omega$
  (not bi-extendable): no two states of length $\le 12$ without a
  distinguishing witness, $S\cap A^n$ equals the set of left extensions of
  $LS_{n-1}$ for $n\le12$, no nested pair (B2). Differences found are exact
  certificates; the absence of merges beyond the checked lengths is
  Corollary 3, not the computation. $ab^\omega$ shows the merge $a\sim b$.
