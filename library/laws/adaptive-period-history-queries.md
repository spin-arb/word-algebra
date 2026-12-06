```toml
id = "adaptive-period-history-queries"
kind = "law"
notation = "P_i(w) is the set of positive periods of the length-i prefix, including i"
standing = "independently-proved"
statement = "Exact adaptive reconstruction of a binary word up to exchange takes max(0,n-1) prefix-period queries in the worst case. For n >= 5 the unique normalized word on which every query is indispensable is 00 followed by n-2 ones."
hypotheses = ["known finite length n", "binary alphabet up to exchange", "one query returns the entire period set of any chosen prefix", "always-correct deterministic reconstruction"]
sources = ["Independent argument in this record"]
dependencies = ["period-history-observation-bases"]
```

# Adaptive prefix-period queries

Let a query at length $i$ reveal all shifts $1\le p\le i$ for which
$w_j=w_{j+p}$ whenever $1\le j\le i-p$. Normalize any nonempty word by
$w_1=0$. Call a length *indispensable for* $w$ if erasing that observation
from its complete history leaves a second normalized word with the same
remaining observations. Write $w^{(k)}$ for the word with letter $k$ flipped.

A query at $i\ge2$ identifies $w_i$, since $i-1$ is a period exactly when
$w_i=w_1$. Consequently the only possible rival when length $k$ is erased
is $w^{(k)}$. It is a rival exactly when all later prefixes have the same
period sets in the two words. Earlier prefixes are identical. This is the
forced-core criterion of the [observation-bases construction](../constructions/period-history-observation-bases.md).

## One word forces the entire query path

For $n\ge2$ take $c_n=00\,1^{n-2}$. Every length $2\le k\le n$ is
indispensable for $c_n$. To prove this, compare $c_n$ with $c_n^{(k)}$ on
prefixes of length $i>k$. A proper border of length $b$ is an equal nonempty
prefix and suffix with $b<i$, equivalent to period $i-b$.

* For $k=2$ or $3$, both length-$i$ prefixes consist of a nonempty zero run
  followed by a nonempty one run. Such a word has no proper border. A prefix
  ending in 1 contains the whole initial zero run, while a proper suffix
  contains fewer zeros.
* For $k\ge4$, both prefixes start with their only occurrence of $00$, and
  end in 1. A border of length one would have to end in 0. A longer border
  would supply another occurrence of $00$. Thus both period sets equal
  $\{i\}$.

At $k$ the diagonal period distinguishes the two words. Each flip therefore
has a different history only at its own coordinate.

Run any exact adaptive reconstruction algorithm on $c_n$. If it terminates
without querying $k$, it receives the same answers and makes the same choices
on $c_n^{(k)}$, so its output is wrong on one of the two. This single input
requires at least $n-1$ distinct queries. Querying every length from 2 through
$n$ attains the bound by the diagonal test. Lengths zero and one require no
queries. The lower bound also holds under the promise of **at most four
runs**, since the centre and all its one-letter rivals obey that promise.

## Classification of words with every length indispensable

The property passes to prefixes. If all flips in $w$ change only their own
history coordinate, truncation keeps this fact for every retained flip.
Conversely, to test an extension of a qualifying prefix it suffices to check
that flipping any earlier letter $k\ge2$ preserves the *final* period set.
The final letter is always indispensable.

The table starts at the empty word. At each row extend every survivor from
the preceding row by either letter (using 0 at the first position). The last
column gives each rejected word with an earlier flip $k$ and a shift $p$
whose period membership at the final prefix changes. Survival can be checked
by direct comparison at the remaining shifts. These finite base cases also
give the boundary classifications.

| Length | All surviving normalized words | Rejected extension $(w,k,p)$ |
| --- | --- | --- |
| 0 | empty word | |
| 1 | 0 | |
| 2 | 00, 01 | |
| 3 | 001, 011 | (000,2,1), (010,2,1) |
| 4 | 0011, 0110 | (0010,3,1), (0111,3,2) |
| 5 | 00111 | (00110,4,3), (01100,2,3), (01101,2,3) |

For $n\ge6$, assume the unique survivor at length $n-1$ is $c_{n-1}$.
Appending 1 gives $c_n$, already proved to qualify. The extension ending in
0 starts in $00$ and ends in $10$. Flipping its penultimate letter creates
a terminal $00$, hence a border of length two, changing the final period
$n-2$. Its penultimate query can therefore be omitted when all other
answers are known. This proves uniqueness by induction. Word exchange
restores the unnormalized classification.

For example, on 00111 the rivals at lengths 2, 3, 4 and 5 are respectively
01111, 00011, 00101 and 00110. Each supplies the same answers at the other
three lengths, regardless of the order of the queries.

The [verification](../../research/factorisation-and-periodicity/adaptive-period-history-star/check.py)
computes one-erasure fibres by grouping directly evaluated histories and
checks the explicit rivals on a separate range. The bounds concern the
number of queried prefixes. They place no restriction on the work used to
choose a query or decode its answer.
