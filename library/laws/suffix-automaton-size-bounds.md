```toml
id = "suffix-automaton-size-bounds"
kind = "law"
notation = "n = |y|; st(y), ed(y): states and edges of A(y); ec(y), fc(y): states and edges of A_C(y); |S(y)|: nodes of the compact suffix tree; forks: forks of T(y); I(y): minimal forbidden words over the ambient alphabet A; alpha = Card alph(y)"
standing = "source-stated bounds (appcw-ms ch. 2), computationally verified over an exhaustive finite range; three boundary corrections and a sharpened tree bound are independently proved or computational evidence as marked"
statement = "For n >= 3: n+1 <= st <= 2n-1 (max only at ab^{n-1}); n <= ed <= 3n-4 (attained at ab^{n-2}c); 2 <= ec <= n+1 (max at a^n); fc <= 2(n-1) (attained at a^{n-1}b); n+1 <= |S(y)| <= 2n, and in fact |S(y)| <= 2n-1 for n >= 2; Card I(y) <= Card A + (2n-3)(alpha-1) for n >= 2. All are linear, so suffix automata, compact suffix automata and compact suffix trees of a word have size Theta(n)."
hypotheses = ["finite word y, no end marker", "labels of compact edges stored as (position, length) pairs into y", "automata not completed", "Card A is the ambient alphabet for I(y); alpha = number of distinct letters of y"]
sources = ["appcw, appcw-ms (sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825), ch. 2, manuscript pp. 109-110 (Props. 2.2.1-2.2.2), 121-124 (Prop. 2.4.1, Lemma 2.4.2, Prop. 2.4.3, Theorem 2.4.4, Figures 2.11-2.12), 133-134 (Props. 2.5.2-2.5.3), 146-147 (Prop. 2.7.4), 107 (position-tree remark), 152 (Problems 2.2.2, 2.3.2, exercise statements). Printed locators unknown.", "Boundary corrections and the 2n-1 tree bound: independent arguments in this record; exhaustive computation research/transformations-and-realisations/appcw-index-structures/"]
dependencies = ["suffix-index-structures"]
evidence = ["research/transformations-and-realisations/appcw-index-structures/sweep.py", "research/transformations-and-realisations/appcw-index-structures/runs/sweep_k1_N14.txt", "research/transformations-and-realisations/appcw-index-structures/runs/sweep_k2_N13.txt", "research/transformations-and-realisations/appcw-index-structures/runs/sweep_k3_N9.txt", "research/transformations-and-realisations/appcw-index-structures/runs/sweep_k4_N8.txt", "research/transformations-and-realisations/appcw-index-structures/runs/extremal.txt", "research/transformations-and-realisations/appcw-index-structures/runs/extras.txt", "research/transformations-and-realisations/appcw-index-structures/runs/check_ls.txt"]
```

# Size laws for suffix structures

The structures are defined in
[suffix-index-structures](../structures/suffix-index-structures.md). Source:
*Applied Combinatorics on Words*, ch. 2, manuscript `appcw-ms`. Printed
locators are unknown.

**Verification range.** Every word of length $1..N$ was enumerated up to
renaming of letters (first-occurrence normal form), for alphabets of size
$k=1,2,3,4$ with $N=14,13,9,8$. That is 16 901 words. All size quantities are
invariant under renaming. Each suffix automaton was computed twice: from
end-position classes, and by the on-line construction. The two were checked
isomorphic on every word. The compact suffix tree was computed twice: by
counting forks and terminals, and by compacting an explicit trie. The
compact suffix automaton was computed twice: by compacting $A(y)$, and by
quotienting $S(y)$ by right context. There were no disagreements and no
counterexample to any stated bound (`runs/sweep_k*_N*.txt`). This is
**verification over a finite range, not proof**. The source's proofs are the
proofs.

## The table

| law | statement (source) | locator | finite check | attainers in range |
|---|---|---|---|---|
| tree nodes | $n+1\le\lvert S(y)\rvert\le 2n$, $n>0$ | Prop. 2.2.1, p. 109 | holds | $2n$ only at $n=1$: see correction C1 |
| forks of $T(y)$ | $1\le\text{forks}\le n$ | Prop. 2.2.1, p. 109 | holds | $n$ only at $a^n$ |
| tree size | $\Theta(n)$ with pair labels | Prop. 2.2.2, p. 109 | edges $=$ nodes $-1$ on every word | — |
| automaton states | $n+1\le\mathrm{st}\le 2n-1$ ($n>1$); $\mathrm{st}=1,2$ for $n=0,1$ | Prop. 2.4.1, pp. 121-122 | holds | $2n-1$ only at $ab^{n-1}$ for $n\ge3$: see C2 |
| edges vs states | $\mathrm{ed}\le\mathrm{st}+n-2$ ($n\ge1$) | Lemma 2.4.2, p. 122 | holds | equality is common for $k\ge3$ (74 normal forms at $k=3,n=9$) |
| automaton edges | $n\le\mathrm{ed}\le 3n-4$ ($n>2$); $\mathrm{ed}\in\{2,3\}$ at $n=2$ | Prop. 2.4.3, p. 123 | holds | $3n-4$ only at $ab^{n-2}c$ for $n\ge4$; at $n=3$ also $aab$, $abb$ |
| total size | linear | Theorem 2.4.4, p. 124 | — | — |
| compact automaton states | $2\le\mathrm{ec}\le n+1$ ($n>0$), max at $a^n$ | Prop. 2.5.2, p. 133 | holds | $n+1$ only at $a^n$; $2$ only when the letters are pairwise distinct |
| compact automaton edges | $\mathrm{fc}\le 2(n-1)$ ($n>1$), attained at $a^{n-1}b$ | Prop. 2.5.3, pp. 133-134 | holds | only $a^{n-1}b$ for $n\ge3$; at $n=2$ also $aa$: see C3 |
| minimal forbidden words | $\mathrm{Card}\,I(y)\le\mathrm{Card}A+(2n-3)(\alpha-1)$, $n\ge2$; $=\mathrm{Card}A$ for $n<2$ | Prop. 2.7.4, pp. 146-147 | holds | attained only when $\alpha=1$, or at $n=2$: see O1 |
| position tree | $a^kb^ka^kb^k$ has more than $k^2$ nodes | remark, p. 107 | holds for $k\le15$ (`runs/extras.txt`); this record reads the position tree as $\varepsilon$ plus each factor whose longest proper prefix occurs at least twice, a reading that reproduces Figure 2.4 | node counts $6,13,22,\dots,286$; $k^2+4k+1$ fits every $k\le15$ |

## Corrections and sharpenings at the boundary

**C1. The compact suffix tree has at most $2n-1$ nodes for $n\ge2$.**
*Standing: independently-proved, with computational evidence.* Prop. 2.2.1
gives $2n$. Its proof adds $n+1$ terminal nodes to at most $n$ forks. The
root is counted twice, but the argument does not use that it is also
branching. Argument: in any rooted tree the nodes with at least two children
number at most $L-1$, where $L$ is the number of leaves. Every leaf of $S(y)$
is a nonempty suffix, so $L\le n$. If $y$ has two distinct letters, the root
is terminal and has two children, so it falls in both counts. Then
$\lvert S(y)\rvert\le(n+1)+(L-1)-1\le 2n-1$. If $y=a^n$, then $S(y)$ is a
path with $n+1\le 2n-1$ nodes. The bound is attained by $a^{n-1}b$: its $n$
nonempty suffixes $a^ib$ are leaves, and its branching non-terminal nodes are
$a,\dots,a^{n-2}$. So the attained count is $(n+1)+(n-2)$. Computed maxima
equal $2n-1$ for $2\le n\le13$ (binary), $n\le9$ (ternary) and $n\le8$
(4 letters), with unique attainer $a^{n-1}b$ for $n\ge3$
(`runs/extremal.txt`). Rechecked on all words of the `check_ls.py` range
(31 685 words, `runs/check_ls.txt`). The source's $2n$ is attained only at
$n=1$ ($y=a$).

**C2. The "if and only if" of Prop. 2.4.1 needs $n\ge3$.** The statement
covers all $n>1$, but its proof begins with $n>2$. At $n=2$ both $aa$ and
$ab$ have $3=2n-1$ states. *Standing: independently-proved* (direct
inspection). For $3\le n\le13$, $ab^{n-1}$ is the unique attainer
(computational evidence), as the source states.

**C3. A slip in the proof of Prop. 2.5.3 (p. 134).** The proof says
$\mathrm{fc}(a^n)=n-1$ and that this is below $2(n-1)$. But $A_C(a^n)=A(a^n)$:
every state is terminal, so nothing is compacted. Its $n+1$ states (the count
used in Prop. 2.5.2) lie on one path with $n$ edges. So $\mathrm{fc}(a^n)=n$,
which equals $2(n-1)$ at $n=2$. The upper bound is unaffected, since
$n\le2(n-1)$ for $n\ge2$. At $n=2$, $aa$ attains it alongside $ab$.
*Standing: independently-proved*, and computed for $n\le6$
(`runs/extremal.txt`).

**O1. The forbidden-word bound is far from tight once $\alpha\ge2$.**
*Standing: computational evidence.* Over the whole range it is attained
only at $n=2$ and by unary words, where $\alpha=1$ and the bound is
$\mathrm{Card}A$. Observed maxima of $\mathrm{Card}\,I(y)$, compared with
the bound evaluated at $\alpha=k$, $n$ maximal:

| $k$ | $n$ | max $\mathrm{Card}\,I(y)$ | bound $k+(2n-3)(k-1)$ |
|---|---|---|---|
| 2 | 13 | 13 | 25 |
| 3 | 9 | 16 | 33 |
| 4 | 8 | 22 | 43 |

For binary words the maximum equals $n$ for $4\le n\le13$, while the
bound for a binary $y$ over a binary alphabet is $2+(2n-3)=2n-1$: about
twice the observed maximum. Whether a sharper
general bound is stated elsewhere in the trilogy: unknown (not searched).

## Observations beyond the source's statements (computational evidence)

* **Binary edge maximum.** Over two letters, $3n-4$ is never attained for
  $4\le n\le13$. The maximum is $3n-5$ for $4\le n\le13$, with unique
  attainer $abbb\cdots ba=ab^{n-2}a$ for $5\le n\le13$ (`runs/extremal.txt`).
  The source's extremal word $ab^{n-2}c$ needs a third letter.
* **Factor automaton** (Problem 2.3.2 asks for the precise counts; the
  source gives none in this chapter). The maximum number of states of
  $F(y)$ is $2n-2$ for $3\le n\le12$ (binary) and $3\le n\le8$ (ternary).
  The maximum number of edges is $3n-5$ for binary words with $4\le n\le12$
  and $3n-4$ for ternary words with $4\le n\le8$ (`runs/extras.txt`).
* **De Bruijn words** (Problem 2.2.2 asks; no values given). For the
  lexicographically least binary linear de Bruijn word of order $m$
  (length $2^m+m-1$), $1\le m\le8$: $\lvert S\rvert=\mathrm{st}=2^{m+1}-1$,
  $\mathrm{ed}=3\cdot2^m-3$, $\mathrm{ec}=2^m$ and $\mathrm{fc}=2^{m+1}-2$.
  Only that one de Bruijn word per order was computed.
* **Fibonacci words** (Problem 2.2.2). For $f_0=a$, $f_1=ab$,
  $f_{i+1}=f_if_{i-1}$, every prefix of length $\le2000$ has
  $\mathrm{st}=n+1$, the lower bound. The structural reason is in
  [suffix-index-structures](../structures/suffix-index-structures.md#left-special-description-of-the-states-independently-proved).
  For $\lvert f\rvert=8,13,21,34,55,89$: $\lvert S\rvert=9,20,30,54,85,143$;
  $\mathrm{ed}=11,17,26,40,62,97$;
  $(\mathrm{ec},\mathrm{fc})=(4,6),(7,10),(7,11),(10,15),(10,16),(13,20)$.
  General closed forms: unknown.

## Lineage

The source's notes (pp. 153-154) attribute the linearity of the suffix
automaton to Blumer, Blumer, Ehrenfeucht, Haussler and McConnell (1983), its
minimality to Crochemore (1986), and the compact suffix automaton to Blumer,
Ehrenfeucht and Haussler (1989). This is bibliographic provenance only; those
papers were not read.
