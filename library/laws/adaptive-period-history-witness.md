```toml
id = "adaptive-period-history-witness"
kind = "law"
notation = "P_i(w) denotes the complete positive period set of the length-i prefix; u_n is 00 followed by n-2 ones."
standing = "Independently proved here; not second-read."
statement = "The exact adaptive worst-case query count for reconstructing an unrestricted binary word from its prefix period sets up to letter exchange is max(0,n-1). For n>=5 the unique normalized word forcing every nontrivial query is 00 followed by n-2 ones."
hypotheses = ["known length n", "binary alphabet", "exact reconstruction", "one query reveals all positive periods of one prefix at a chosen length"]
dependencies = ["period-history-observation-bases"]
sources = ["Independent proof below", "research/factorisation-and-periodicity/adaptive-period-history-witness/log.md"]
```

# Adaptive reconstruction from prefix period sets

Let $P_i(w)$ be the set of positive periods of the prefix of length $i$,
including $i$. A query chooses $i$ and receives $P_i(w)$. It may depend on
earlier replies. The goal is to recover an arbitrary binary word of known length
$n$ up to exchanging the two letters. Normalize a nonempty word by $w_1=0$.

**Theorem.** Every exact strategy requires $n-1$ queries in the worst case
for $n\ge2$, and querying every length from $2$ to $n$ attains the bound.
Indeed, on the single input $u_n=00\,1^{n-2}$ each of those queries is
indispensable. For $n=0,1$ the sole normalized word needs no query.

**Proof.** The diagonal comparison $i-1\in P_i(w)$ tells whether $w_i=w_1$,
which gives the upper bound. For the lower bound, flip just the letter at any
position $k\in\{2,\ldots,n\}$ of $u_n$, obtaining $v$. The shorter prefixes
agree, and $P_k$ changes by the diagonal comparison. We show that $P_i$ agrees
for every $i>k$.

A border of length $b$, with $1\le b<i$, is equality of the first and last $b$
letters and corresponds to the period $i-b$. Every mixed prefix of $u_n$ is
unbordered. In general $0^a1^b$ is unbordered for $a,b>0$: a proper suffix
starts in the ones or has fewer initial zeros; a prefix ending in one starts
with all $a$ zeros. For $k=2$ and $k=3$ the changed prefixes at $i>k$ are also
of this form, starting with one and three zeros respectively. For $k\ge4$ a
changed prefix at $i>k$ ends in one, and its only pair of consecutive zeros is
the initial pair. A one-letter border would have to end in zero, and a longer
border would require a second occurrence of that pair. Thus both period sets
are $\{i\}$ for $i>k$.

If a strategy omits $k$ on the path for $u_n$, the complete adaptive transcript
on $v$ is identical by induction on its queries. Its answer cannot be right on
both words. The same input forces all $n-1$ lengths. In particular, even though
$u_n$ has at most two runs, the logarithmic strategy for the *promised* two-run
family cannot certify it among all binary words. $\square$

## Which words force every query?

Call a normalized word full-core if omission of any single length in
$\{2,\ldots,n\}$ leaves it ambiguous even when every other answer is known.
The diagonal comparison forces any rival for omission of $k$ to be exactly the
flip at $k$. Thus a word is full-core exactly when each such flip preserves
every later answer. Truncating a full-core word to a prefix preserves this
property, since the applicable comparisons form a subset of the original ones.

Here are all small full-core words. Each line follows by extending the preceding
line with each possible bit (the first bit is fixed) and retaining an extension
$x$ whenever $P_n(x)=P_n(\mathrm{flip}_k x)$ for every $2\le k<n$. These
finite computations use $p\in P_n(x)$ iff $x_1\cdots x_{n-p}=x_{p+1}\cdots x_n$.

| $n$ | Full-core words |
|---|---|
| 0 | empty word |
| 1 | 0 |
| 2 | 00, 01 |
| 3 | 001, 011 |
| 4 | 0011, 0110 |
| 5 | 00111 |

For $n\ge6$, induction from the length-five line leaves two candidates,
$u_{n-1}0$ and $u_{n-1}1$. The first ends in $10$. Flipping position $n-1$
creates a border of length two ($00$) at length $n$, exposing the flip at a
different query. The second candidate is $u_n$, already proved full-core.
Hence $u_n$ is the unique normalized full-core witness for every $n\ge5$.
The classification concerns inputs that force all queries in every exact
strategy. A particular strategy may also ask all queries on other inputs.

The direct enumeration groups words by their entire transcript after each
single erasure. It checks the classification through length 12 and checks
every flip witness on each full-core word. [Executable evidence](../../research/factorisation-and-periodicity/adaptive-period-history-witness/check.py)
