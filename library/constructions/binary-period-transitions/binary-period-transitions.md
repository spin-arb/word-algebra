```toml
id = "binary-period-transitions"
kind = "construction"
notation = "Per(w) = P, Per(wc) = Q"
standing = "independently-proved"
statement = "A binary one-letter period transition exists exactly when the period classes of the predecessor admit a binary assignment obeying the append-letter pins and witnessing a mismatch for every omitted old period. Branching over the unpinned classes generates all witnesses or a covering family of obstructions."
hypotheses = ["P and Q are subsets of the respective period ranges containing 0 and the word length", "the alphabet has two distinct letters", "one letter is appended on the right"]
sources = ["acow, acow-ms manuscript pp. 242–245, Theorem 8.1.11 and its tail construction, used through binary-period-realisation; the transition construction and proof are independent"]
dependencies = ["period-set", "binary-period-realisation"]
evidence = ["research/factorisation-and-periodicity/period-set-transitions/transitions.py", "research/factorisation-and-periodicity/period-set-transitions/log.md"]
```

# Exact binary period sets before and after appending

Take $P\subseteq\{0,\ldots,n\}$ and $Q\subseteq\{0,\ldots,n+1\}$ with $0,n\in P$ and $0,n+1\in Q$. The output consists of the binary words $w$ and letters $c$ for which $\operatorname{Per}(w)=P$ and $\operatorname{Per}(wc)=Q$. One may fix $c$ in advance. Positions are zero-based. The [period-set record](../../structures/period-set/period-set.md) includes the two trivial periods.

## Which periods survive?

For $1\le p\le n$, the comparisons at shift $p$ in $wc$ are those in $w$ plus the comparison between positions $n-p$ and $n$. Therefore
$$
\operatorname{Per}(wc)=\{0,n+1\}\cup\{p\in P\setminus\{0\}:w[n-p]=c\}.
$$
In particular $Q\setminus\{n+1\}\subseteq P$ is necessary. The profile $p\mapsto w[n-p]$ on $P\setminus\{0\}$ determines the extension for either letter. Different profiles give different results for any fixed letter of a binary alphabet, since at a differing position exactly one of the two letters matches the fixed letter. The surviving sets of old positive periods for the two letters partition $P\setminus\{0\}$. For $n=0$ the profile is empty and both append choices yield $Q=\{0,1\}$.

The words `ab` and `ba` both have $P=\{0,2\}$. Appending `a` gives `aba` with $\{0,2,3\}$ and `baa` with $\{0,3\}$. Exact old periods alone cannot predict the result for an individual predecessor.

## Build the position classes

The [single-set realisation](../binary-period-realisation/binary-period-realisation.md) builds a word one border at a time. Here its two steps build position classes and postpone the choice of letters.

Write $P=\{0=p_0<p_1<\cdots<p_s=n\}$. Start with the empty sequence for the tail at $p_s$. In reverse order for $h=s,\ldots,1$, let $d=p_h-p_{h-1}$ and let $U$ be the class sequence for the suffix of length $k=n-p_h$.

- If $d>k$, take $U F U$ with $d-k$ fresh classes in $F$.
- If $d\le k$, identify the classes of $U[i]$ and $U[i+d]$ for all $0\le i<k-d$. Then take $U[:d]U$, using those identifications. For an admissible exact $P$, the single-set condition (4a) already requires $d$ to be a period of this tail. Applying the identifications explicitly also handles inputs whose mandatory periods force additional equalities.

At each step the output represents exactly all words having the required positive periods in the corresponding tail of $P$. To see this, a length-$d+k$ word has period $d$ precisely when its prefix and suffix of length $k$ agree. In the disjoint case the common word $U$ leaves an independent middle. In the overlap case the first $d$ positions must be $U[:d]$ and the overlapping comparisons require period $d$ inside $U$. Given period $d$, a larger shift $d+q$ is a period precisely when the common length-$k$ word has period $q$. Indeed, the original prefix and suffix of length $k-q$ are the prefix and suffix of that common word. This proves the construction by induction, including the empty tail. Every class occurs in the output, so assigning letters to the classes is a bijection onto the words satisfying the mandatory periods.

## Exact criterion and generator

Assume $Q\setminus\{n+1\}\subseteq P$. Label a class with bit $0$ when its letter equals $c$ and with bit $1$ when it equals the other binary letter. Then $P\to Q$ is realisable if and only if there is an assignment satisfying both rules below.

1. For every $p\in P\setminus\{0\}$, pin the class at position $n-p$ to bit $0$ if $p\in Q$ and to bit $1$ if $p\notin Q$.
2. For each $q\in\{1,\ldots,n-1\}\setminus P$, require at least one pair of positions $i,i+q$ in different classes with opposite assigned bits.

The first rule gives exactly $Q$ by the survival formula once the old set is exact. The second rule makes the old set exact, since all its members hold by construction and every omitted period has a mismatching pair. Conversely, every witness factors through the class construction and satisfies both rules. A satisfying assignment gives one witness per choice of $c$, by replacing its bits with the two letters in the indicated order. Distinct assignments give distinct words.

The generator first checks inclusion and the pins. It then branches on one unpinned class at a time, trying both bits. An omitted period gives a clause of candidate mismatches. Reject a partial assignment if a clause has no remaining pair that can mismatch. Valid leaves produce the words, and the generator can stream rejected branches as well. The search can take exponential time in the number of unpinned classes, with at most $O(n^2)$ stored candidate pairs.

## Obstructions and examples

A reported new old period $q\in Q\setminus(P\cup\{n+1\})$ certifies failure by restriction to the prefix. An opposite-pins obstruction names two old periods whose positions lie in the same class and require different bits. Each other rejected branch reports its assigned bits at representative positions and an omitted period that holds in every completion of those bits. When no witness is found, the two-way splits ensure that the rejected branches cover every assignment consistent with the pins. The first two types of obstruction apply to any alphabet, since they use just old equalities and the distinction between equality and inequality with $c$. The remaining branch certificates use the binary hypothesis.

- $P=\{0,1,2\}$ and $Q=\{0,2,3\}$ are realised separately by `aa` and `aba` and satisfy nesting. Period $1$ of the old word identifies positions $0$ and $1$. Retaining $2$ pins position $0$ to $c$, while dropping $1$ pins position $1$ to the other letter.
- $P=\{0,2,3\}$ and $Q=\{0,4\}$ are realised separately by `aba` and `aaab` and satisfy nesting. Dropping $2$ and $3$ makes positions $1$ and $0$ both different from $c$. Over a binary alphabet they are therefore equal. Period $2$ identifies positions $0$ and $2$, so the word gains the forbidden old period $1$. Over three letters, `aba` followed by `c` realises the same transition.

## Run the construction

```sh
python3 -I research/factorisation-and-periodicity/period-set-transitions/transitions.py 0,2 0,2,3 --append a --all
python3 -I research/factorisation-and-periodicity/period-set-transitions/transitions.py 0,2,3 0,4 --explain
```

The independent finite check compares complete outputs and obstruction coverage against direct scans of binary words for the bounds stated in the [investigation log](../../../research/factorisation-and-periodicity/period-set-transitions/log.md). The proof above is for arbitrary finite length.
