```toml
id = "adaptive-period-history-query-complexity"
kind = "law"
notation = "P_i(w) is the set of positive periods of the length-i prefix"
standing = "independently-proved"
statement = "Exact adaptive reconstruction of a binary word up to letter exchange requires max(0,n-1) prefix-period queries in the worst case. The target 00 followed by ones forces every query even under a four-run promise."
hypotheses = ["known finite length n", "deterministic exact reconstruction", "a query returns the full period set of one chosen prefix", "binary words identified up to letter exchange"]
sources = ["Independent argument extending the observation-bases record at a42465b23380ff37c78b80634dc62f80ab0897be"]
dependencies = ["period-history-observation-bases"]
evidence = ["research/factorisation-and-periodicity/adaptive-worst-case/log.md", "research/factorisation-and-periodicity/adaptive-worst-case/check.py"]
```

# A word that forces every adaptive prefix query

Suppose an algorithm knows a binary word's length $n$ and can ask for the complete set $P_i$ of positive periods of any length-$i$ prefix. A period $p$ belongs to $P_i$ when $1\le p\le i$ and the letters $p$ places apart in that prefix always agree. Equivalently, a proper period $p<i$ corresponds to a nonempty proper border of length $i-p$, a prefix which also occurs as a suffix. Normalize the first letter to 0 by exchanging the two letters if necessary.

**Theorem.** For $n\ge2$, every exact adaptive reconstruction algorithm must query all the prefix lengths $2,\ldots,n$ when its input is $w=00\,1^{n-2}$. This remains true if every possible input is promised to have at most four runs. Consequently $n-1$ queries are optimal in both models. At $n=0,1$ the normalized word is unique and the optimal cost is zero.

**Proof.** For each $2\le k\le n$, flip just the letter at position $k$ of $w$ to get a rival $v_k$. Both words start with 0. We show that their answers disagree at length $k$ alone.

Earlier prefixes coincide. At length $k$, period $k-1$ compares only the first and last letters, so its membership changes. Every prefix of $w$ of length at least 3 is unbordered. Indeed, in any word $0^a1^b$ with $a,b>0$, a border ending in 1 would have to include the entire initial block of $a$ zeros. That block starts only at the first position and hence cannot begin a proper suffix.

It remains to check prefixes of $v_k$ of length $i>k$.

- If $k=2$, such a prefix is $0\,1^{i-1}$. If $k=3$, it is $000\,1^{i-3}$. Both are unbordered by the same argument.
- If $k\ge4$, such a prefix ends in 1 and has exactly one occurrence of the factor $00$, at its start. A border of length 1 would end in 0. A longer border would start with $00$ at a second position. Neither can occur.

Thus all later answers coincide as well. Each rival has at most four runs, including the cases where the flipped position is last. On the transcript for $w$, omitting query $k$ would give $v_k$ the very same transcript. Induction over the query sequence gives the same next decision at each step, including the final output, although the two normalized words differ. This forces every $k$ on a **single** input. Conversely, querying all $k=2,\ldots,n$ recovers each letter from membership of $k-1$ in $P_k$. This proves the bound.

For example, at length 7 the target is `0011111`. Its rival `0011011` differs at position 5. The length-5 prefix gains the border `0`, and both later prefixes remain unbordered. Although the target itself has two runs, its rivals may use four. Under a promise of at most two runs the known optimal cost is $\lceil\log_2 n\rceil$ for $n\ge1$. [Observation-bases construction](../constructions/period-history-observation-bases.md)

**Joint erasures.** For $n\ge4$, fix any set $E\subseteq\{4,\ldots,n\}$ of pairwise nonconsecutive positions and erase exactly those prefix queries on $w$. The normalized fibre has precisely $2^{|E|}$ members, even if every other prefix is observed. At each position outside $E$ the diagonal comparison fixes the letter, giving the upper bound. Independently choose any subset of $E$ and flip those letters to 0. The resulting word still has just one occurrence of $00$ since position 3 remains 1 and the flipped positions are separated. Every observed prefix of length at least 3 ends in 1, so the same border argument makes it unbordered. All $2^{|E|}$ choices therefore survive. This last count concerns unrestricted binary words.
