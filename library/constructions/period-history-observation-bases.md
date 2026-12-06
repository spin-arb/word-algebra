```toml
id = "period-history-observation-bases"
kind = "construction"
notation = "P_i(w) = positive periods of the length-i prefix; w starts with 0"
standing = "independently-proved; checked by a second reader (claude, research/factorisation-and-periodicity/period-history-second-reading/log.md, reviewed record sha256 3b2d58df…dec195a) with two clarifications folded in; the reviewer's forced-core proposition is independently-proved and not second-read"
statement = "Selected exact prefix-period sets admit an erasure decoder branching only at unobserved positions; deletion witnesses certify minimal observation bases, and observation k is forced into every basis exactly when flipping w_k changes no other prefix period set (so the last length always is). Every nontrivial prefix length is indispensable for a universal fixed schedule, although promised words 0^r1^(n−r) (at most two runs) admit optimal logarithmic adaptive sampling."
hypotheses = ["finite binary words of known length", "reconstruction up to exchange of the two letters", "observations are complete positive period sets at selected prefix lengths"]
sources = ["Independent arguments in this record; no assertion of literature novelty"]
dependencies = ["binary-period-transitions", "research/factorisation-and-periodicity/period-transition-fibres/README.md"]
review = "research/factorisation-and-periodicity/period-history-second-reading/log.md"
```

# Reconstructing after erasing prefix observations

For a length-$n$ binary word $w$, let $P_i(w)$ contain the positive periods of
$w_1\cdots w_i$, including $i$. Period zero, used in the
[period-set record](../structures/period-set/period-set.md), is omitted here.
Fix $w_1=0$ when $n>0$; this selects exactly one word from each orbit under
alphabet exchange. The empty word is a separate singleton. A partial observation
is a map $i\mapsto P_i$ on a set $S\subseteq\{1,\ldots,n\}$.

## The diagonal determines the letters

For $i\ge2$,
\[
 i-1\in P_i(w)\quad\Longleftrightarrow\quad w_i=w_1.
\]
The shift $i-1$ compares only the first and last letters. Thus a complete binary
history determines the normalized word, and it can forget every entry of every
period set except these $n-1$ membership bits. This is information-optimal among
fixed binary summaries: $2^{n-1}$ normalized words require at least $n-1$ bits.
For $n=0,1$ no bits are needed. The binary hypothesis matters: unequal-to-first
alone does not name a letter over a larger alphabet.

For partial observations, every $i\in S\setminus\{1\}$ already pins $w_i$ by
this rule. Put $E=\{2,\ldots,n\}\setminus S$ and $e=|E|$. Every completion
is determined by its letters at $E$, so the normalized fibre has at most $2^e$
members. In particular, one erased observation leaves at most two candidates.
The bound is attained when no nontrivial length is observed. This is an upper
bound, not a claim that arbitrary selected sets are globally compatible.

## A decoder whose branching parameter is the number of erasures

Read positions from left to right. Start with the empty prefix and empty period
set. At position 1 append 0. At a later observed position append the letter fixed
by its diagonal bit; at an unobserved position try both letters. For every append
use the [period-survival construction](binary-period-transitions/binary-period-transitions.md):
\[
 P_i=\{i\}\cup\{p\in P_{i-1}:w_{i-p}=w_i\}.
\]
At an observed length reject the branch unless this entire set equals the
prescribed set. Retain all remaining branches through length $n$.

Induction proves soundness: the maintained set is exactly the periods of the
constructed prefix. Conversely, any completion follows its own letters through
the branches, is never rejected, and appears once. Therefore the leaves give
existence, construction, exact counting, and uniqueness up to exchange. The
algorithm uses at most $O(n^2 2^e)$ elementary comparison work; a depth-first
implementation stores at most $O(n^2)$ prefix and period data, excluding emitted
words. An empty fibre is a complete rejection tree, not just a local transition
failure. Counting means counting leaves here; the signed-partition count in
[the transition-fibre construction](../../research/factorisation-and-periodicity/period-transition-fibres/README.md)
is a different useful operation.

## Exactly when a single flipped letter can be detected

The following certificate avoids recomputing the period sets of the altered
word. Fix a position $k$, a prefix length $i\ge k$, and $1\le p<i$.
In the shift-$p$ comparison graph on $1,\ldots,i$, the neighbors of $k$ are
$k-p$ and $k+p$ when they lie in range. Flipping $w_k$ changes membership of
$p$ in $P_i$ **if and only if** all three conditions hold:

1. Position $k$ has at least one neighbor.
2. Every comparison edge not incident with $k$ has equal letters at its ends.
3. All neighbors of $k$ carry the same letter.

Indeed, nonincident comparisons do not change. If one already fails, the shift
is absent before and after. With no incident edge nothing changes. If the two
neighbors differ, one incident comparison fails both before and after the flip.
In every remaining case all neighbors agree, and exactly one choice of $w_k$
makes every incident comparison hold. This proves both directions.

Suppose the observed history is known to come from $w$ and only length $k\ge2$
is erased. All other letters remain pinned. The missing observation is
recoverable precisely when some observed prefix has a shift satisfying the
three conditions. Otherwise $w$ and the word obtained by flipping $w_k$ are
exactly the two normalized completions. If the data are not known to be
realisable, test both candidates with the decoder; there can also be zero.

A useful sufficient certificate is a later *present* period $p$ whose comparison
graph touches $k$: then flipping destroys it. If both flipped words have period
$p$ at length $i$, necessarily
\[
 p>\max(k-1,i-k).
\]
This says that their common border length $i-p$ is smaller than
$\min(k,i-k+1)$. The bound alone is not a full ambiguity criterion: a formerly
absent period can appear after a flip, which is why the three-condition test
also checks absent shifts.

## Minimal observation bases, with checkable rivals

An observation basis for $w$ is a set $S\subseteq\{2,\ldots,n\}$ whose
observed sets have only the completion $w$. It is *inclusion-minimal* when no
member can be deleted; this does not mean minimum cardinality.

Start with every nontrivial length. In any order, temporarily delete one length
$i$ and ask the decoder for another completion. If none exists, delete $i$
permanently. Otherwise retain $i$ and store the alternative word $v_i$.
After at most $n-1$ decoder calls, the retained set is a basis. Each stored
$v_i$ still agrees with $w$ on every other retained observation: subsequent
steps only remove observations. It disagrees at $i$, because the final set
uniquely reconstructs $w$. Thus the pairs $(i,v_i)$ certify that every retained
observation is indispensable. A reader verifies a certificate directly by
scanning the rival words, with no trust in the search procedure.

For example, `010011` has inclusion-minimal bases $\{5,6\}$ and
$\{2,4,6\}$. The first has deletion rivals `000001` and `010010`, respectively.
For the second, rivals at lengths 2, 4, 6 are `001011`, `010111`, `010010`.
These direct certificates show that minimal bases need not have equal size;
the increasing and decreasing deletion orders return the two bases above.
They are not all of them: exhaustive enumeration gives exactly three
inclusion-minimal bases, $\{2,4,6\}$, $\{3,4,6\}$ and $\{5,6\}$
(computational evidence, second reading).

For an exact abstract characterization, put
\[
 D(w,v)=\{i\in\{2,\ldots,n\}:P_i(w)\ne P_i(v)\}
\]
for each other normalized $v$. These sets are nonempty by the diagonal rule.
Then $S$ is a basis exactly when it intersects every $D(w,v)$; its
inclusion-minimal bases are precisely the minimal transversals of this family.
The deletion construction supplies a transversal and a private witness for
each of its members without first materializing the whole family. To specify
a universal observation schedule, use all pairs of distinct words instead of
one fixed target word.

### Observations forced into every basis

*Standing: independently-proved by the second reader; not itself second-read.*
For $n\ge2$, a length $k\in\{2,\ldots,n\}$ lies in every observation basis
of $w$ (the intersection of its inclusion-minimal bases) **if and only if**
flipping $w_k$ changes no $P_i$ with $i\ne k$, that is, no $i>k$ and $p<i$
satisfy the three conditions of the single-flip criterion below. In particular
**$n$ lies in every basis**.

*Proof.* If $D(w,v)=\{k\}$ for some $v$, every transversal contains $k$.
Otherwise every $D(w,v)$ has a member other than $k$, so
$\{2,\ldots,n\}\setminus\{k\}$ is a basis and a minimal basis inside it
omits $k$. By the diagonal rule $D(w,v)$ contains every position at which $v$
and $w$ differ, so $D(w,v)=\{k\}$ forces $v$ to be $w$ with $w_k$ flipped.
That word agrees with $w$ below $k$, so its set $D$ lies in $\{k,\ldots,n\}$
and equals $\{k\}$ exactly when no later prefix detects the flip. ∎

So the forced core is computable in polynomial time without search, it bounds
every basis size from below, and $w$ has a unique inclusion-minimal basis
exactly when the core is itself a basis. For `010011` the core is $\{6\}$.
Exhaustive checks through $n=9$ and an exploratory tally through $n=12$ are in
the [second reading](../../research/factorisation-and-periodicity/period-history-second-reading/log.md).

## No nontrivial length can be omitted universally

For every $2\le k\le n$, consider
\[
 u=0^{k-1}1^{n-k+1},\qquad v=0^k1^{n-k}.
\]
Their histories differ at exactly length $k$. Before $k$ both prefixes are
constant. At $k$, the prefix of $v$ is constant and that of $u$ contains both
runs. After $k$, both prefixes have a nonempty run of zeros followed by a
nonempty run of ones, and both are unbordered.

To verify the last assertion, a proper border of length $\ell$ would force the
first and last $\ell$ letters of $0^a1^b$ to agree. If $\ell\le a$, its
prefix is all zeros while its suffix ends in 1. If $\ell>a$, its prefix has
exactly $a$ zeros, whereas its suffix, being proper, has fewer than $a$ zeros.
Thus its only positive period is its length.

Consequently a fixed schedule reconstructs **every** length-$n$ binary word
if and only if it contains all lengths $2,\ldots,n$. Prefix 1 may always be
forgotten. Notice the distinction: full period sets have extensive redundant
entries, yet no entire nontrivial prefix observation can be erased uniformly.
This does not say that every individual word needs all those observations;
for instance, observing the constant word's final period set already fixes it.

## A promise makes adaptive sampling exponentially cheaper

Restrict the input family to the words with at most two runs
\[
 \mathcal T_n=\{0^r1^{n-r}:1\le r\le n\},\quad n\ge1
\]
(the one-run word $0^n$ is the case $r=n$).
A query at length $i\ge2$ returns all shifts $1,\ldots,i$ if $i\le r$, and
only $i$ if $i>r$. Thus it asks the threshold question $r\ge i$.
The adjacent pairs $r=k-1,k$ prove that a fixed schedule still needs every
length $2,\ldots,n$. For a particular promised word, the unique
inclusion-minimal certificate is $\{r,r+1\}$ when $1<r<n$, $\{2\}$ when
$r=1<n$, and $\{n\}$ when $r=n>1$; for $n=1$ it is empty. Each adjacent
competitor requires its boundary query, and the boundary answers then isolate
$r$.

An adaptive algorithm instead maintains an interval of possible values of $r$
and queries its middle threshold, producing two intervals whose sizes differ
by at most one. It recovers $r$ in at most $\lceil\log_2 n\rceil$ queries.
Every query has only two possible responses on this promised family, so a
binary decision tree identifying its $n$ members has depth at least
$\lceil\log_2 n\rceil$. The bound is exact. This is a statement under the
two-run promise; the optimal worst-case adaptive query cost for unrestricted
binary words is not determined here.

## Executable evidence

[`observations.py`](../../research/factorisation-and-periodicity/period-history-observation-bases/observations.py)
implements the decoder, minimal-basis certificates, single-flip separators and
promised adaptive search. The separate
[`check.py`](../../research/factorisation-and-periodicity/period-history-observation-bases/check.py)
compares with direct substring tests; the finite ranges and results are in the
[investigation log](../../research/factorisation-and-periodicity/period-history-observation-bases/log.md).
Finite checks support the implementation; the universal assertions above rest
on their proofs. A second reader accepted every proof and found no objection
([review log](../../research/factorisation-and-periodicity/period-history-second-reading/log.md),
with an independent checker sharing no code with the original). The promised
certificates are relative to $\mathcal T_n$: for $r=1<n$ the promised
certificate $\{2\}$ omits $n$, which every unrestricted basis contains.
