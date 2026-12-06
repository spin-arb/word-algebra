```toml
id = "adaptive-period-history-queries"
kind = "law"
notation = "Q_r(n) is the optimal worst-case number of complete prefix-period queries on normalized binary words of length n with at most r runs"
standing = "independently-proved"
statement = "For n >= 1, ceil(log2 n) <= Q_3(n) <= ceil(log2 n)+2, while Q_r(n) = n-1 for every r >= 4."
hypotheses = ["known finite length", "binary alphabet up to exchange", "the run promise is known to the decoder", "queries may adapt and must reconstruct exactly"]
sources = ["Independent run-promise argument in this record"]
dependencies = ["period-history-observation-bases", "adaptive-period-history-witness"]
```

# The three-run threshold for adaptive prefix-period queries

A query at length $i$ returns all positive periods $p\le i$ of the prefix,
including $i$. A proper border of length $b$ gives exactly the period $i-b$.
Normalize a nonempty binary word by setting its first letter to 0. A
length-one border then means the last letter is 0. A period of 1 means the
whole prefix is constant.

## Recovering three runs

The empty word and the normalized singleton need no queries. For $n\ge2$,
query the full length $n$. A period of 1 identifies $0^n$. If the word ends
in 1, the promise of at most three runs forces the form $0^a1^{n-a}$.
Binary search for the last constant prefix recovers $a$ in at most
$\lceil\log_2(n-1)\rceil$ additional queries.

The remaining case is $0^a1^d0^c$, with $a,d,c\ge1$. Its positive proper
border lengths are exactly $1,\ldots,\min(a,c)$. A border containing a 1
would also contain the first transition from 0 to 1. The equal proper suffix
would have to place this transition strictly later in the word, which has
only one such transition. A border consisting entirely of zeros has length
at most $\min(a,c)$, and every such length occurs.

The first query therefore determines $b=\min(a,c)=n-\min P_n$. If
$n=2b+1$, both outer runs have length $b$. Otherwise query $b+1$.

* If that prefix is constant, then $a>b$ and $c=b$. Binary search for the
  last constant prefix among lengths $b+1,\ldots,n-b-1$.
* If that prefix is nonconstant, then $a=b$. To test whether $c\ge t$,
  query the prefix of length $i=n-t+1$ and test for period $i-1$. For
  $b\le t\le n-b-1$ this position lies strictly after the first zero run,
  so the test detects exactly the final zero run. Binary search for $c$
  in this interval.

Either branch recovers the remaining exponent as $d=n-a-c$. There are at
most $n-2b$ candidates in the search after the first two queries. Bisection
of an interval with $m$ candidates costs at most $\lceil\log_2 m\rceil$.
This proves $Q_3(n)\le 2+\lceil\log_2 n\rceil$.
The $n$ words $0^a1^{n-a}$ for $1\le a\le n$ already force
$\lceil\log_2 n\rceil$ queries. On this subfamily every query returns
either all shifts (the prefix is constant) or only its length (a two-run
prefix ending in 1 has no proper border). Hence a depth-$q$ tree has at most
$2^q$ distinguishable inputs. The exact additive constant for the three-run
promise is left open. [Two-run construction](../constructions/period-history-observation-bases.md)

For example, at $00001100$ the full period set is $\{6,7,8\}$, giving
$b=2$. The prefix at length 3 is constant, so the final zero run has length
2 and the initial zero run has length 3, 4 or 5. A constant prefix at 4
and a nonconstant prefix at 5 determine $a=4$.

## Four runs suffice to force every query

For $n\ge2$ put $u=00\,1^{n-2}$. The single-letter flip of $u$ at any
$k=2,\ldots,n$ has exactly the same period history except at $k$, by the
[adaptive witness theorem](adaptive-period-history-witness.md). Each rival
has at most four runs. Flipping in the initial zeros shortens the initial
run, and flipping a 1 can split the final run into at most three runs.
Consequently all $n-1$ rivals are legal under any promise $r\ge4$. On
input $u$, an algorithm omitting query $k$ gets identical answers on its
legal rival, so it cannot reconstruct both. Conversely, querying every
length $2,\ldots,n$ recovers the letters by testing whether $i-1$ is a
period. Thus $Q_r(n)=n-1$ for $r\ge4$ and $n\ge1$.

The [decoder](../../research/factorisation-and-periodicity/adaptive-period-history-star/three_runs.py)
takes a prefix-period oracle. Its [checker](../../research/factorisation-and-periodicity/adaptive-period-history-star/check.py)
reconstructs every promised word through length 48 with periods evaluated
by direct shifted substring comparison.
