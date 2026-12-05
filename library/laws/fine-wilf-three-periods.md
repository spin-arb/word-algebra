+++
id = "law.fine-wilf-three-periods"
kind = "law"
notation = "ordered triple p = (p1 <= p2 <= p3) of non-negative integers; O sort; R, S = O.R; h; f(p) = (p1+p2+p3 - 2 gcd(p) + h(p))/2"
standing = "mixed; see each assertion below"
statement = "A word with periods p1 <= p2 <= p3 and length >= f(p) has period gcd(p); for good triples the bound is attained exactly when p3 <= p1+p2-3, by a word obtained by running the proof's induction backwards"
hypotheses = "periods in the source sense (positive p <= |w|) unless 'weak period' is said; p2 >= 1"
sources = ["acow (acow-ms representation, sha256 24d07369…d8e): ms pp. 238-242 (§8.1.1-8.1.2), ms p. 269-270 (Problems 8.1.1-8.1.8), ms p. 272 (Notes); printed page and numbering correspondence unknown"]
dependencies = ["Lemmas 8.1.1-8.1.3 (acow ms pp. 238-239)", "Fine-Wilf two-period theorem (acow Thm 8.1.4, ms p. 239); library/laws/fine-wilf.md (law.fine-wilf: period-graph proof and extremal words)"]
evidence = ["research/factorisation-and-periodicity/three-period-fine-wilf/log.md", "research/factorisation-and-periodicity/three-period-fine-wilf/three_periods.py", "research/factorisation-and-periodicity/three-period-fine-wilf/inverse_construction.py"]
+++

# Fine–Wilf for three periods

## Notation (source-stated, acow ms pp. 238, 240–241)

A positive integer *p ≤ |w|* is a **period** of *w = a₁⋯aₙ* if *a_{i+p} = a_i* for *1 ≤ i ≤ n − p* (ms p. 238). This record also uses a **weak period**: any positive *p* with the same condition and no requirement *p ≤ |w|* (so every *p ≥ |w|* is a weak period). The two notions agree when *p ≤ |w|*.

For an ordered triple *p = (p₁ ≤ p₂ ≤ p₃)* of non-negative integers, *O* sorts a triple, *R(p) = (p₁, p₂ − p₁, p₃ − p₁)* if *p₁ ≠ 0* and *(0, p₂, p₃ − p₂)* if *p₁ = 0*, and *S = O∘R*. The sequence *p⁽⁰⁾ = p, p⁽ᵏ⁺¹⁾ = S(p⁽ᵏ⁾)* is a three-term Euclid algorithm; *|p|* is the sum of entries, *m(p) = min{k : p₁⁽ᵏ⁾ = 0}*, *h(p) = |p⁽ᵐ⁽ᵖ⁾⁾|* and

  f(p) = ½ [ p₁ + p₂ + p₃ − 2 gcd(p) + h(p) ].

A triple is **good** if *h(p) = gcd(p) = 1* (Problem 8.1.8, ms p. 270). For *p = (0, p, q)*, *h = p + q* and *f = p + q − gcd(p, q)*, the two-period Fine–Wilf bound (Remark 8.1.8, ms p. 241).

## Assertions

### 1. f is an integer. *(independently proved)*

When *p₁ ≠ 0*, *|R(p)| = |p| − 2p₁*, so every step before index *m(p)* preserves the parity of the sum; hence *h(p) ≡ |p| (mod 2)* and *|p| + h(p)* is even. The source does not state this.

### 2. Reduction identities. *(source-used in the proof of Thm 8.1.7; independently checked)*

For *p₁ ≥ 1* and *p′ = S(p)*: *gcd(p′) = gcd(p)* (subtracting *p₁* from the other entries); *h(p′) = h(p)* because *m(p) ≥ 1* and the sequence from *p′* is the tail of the sequence from *p* (the source says "by definition", ms p. 240); therefore

  f(p) = p₁ + f(p′).

### 3. Lower bound f(q) ≥ q₃ whenever q₂ ≥ 1. *(independently proved; computational check for all triples with entries ≤ 40)*

Induction on *|q|*. If *q₁ = 0*: *f(0, q₂, q₃) = q₂ + q₃ − gcd(q₂, q₃) ≥ q₃* since *q₂ ≥ gcd*. If *q₁ ≥ 1* and *q = (a, a, a)*: *f = a = q₃* (the sequence is *(a,a,a) → (0,0,a)*, *h = a*, *gcd = a*). Otherwise *q′ = S(q)* contains the entry *q₃ − q₁ ≥ 1* and a second non-zero entry (*q₁*, or *q₂ − q₁* when that is the larger), so its middle entry is ≥ 1, *|q′| < |q|*, and by induction and assertion 2, *f(q) = q₁ + f(q′) ≥ q₁ + max(q′) ≥ q₁ + (q₃ − q₁) = q₃*. The hypothesis *q₂ ≥ 1* cannot be dropped: *f(0, 0, a) = 0*.

### 4. Theorem 8.1.7. *(source-stated, ms p. 241; source proof has a gap, repaired here: independently proved; computational check)*

*If w has periods p₁ ≤ p₂ ≤ p₃ (p₁ ≥ 1) and |w| ≥ f(p), then w has period gcd(p).*

The source proves this by induction on *p₁(p₁ + p₂ + p₃)*: write *w = uv* with *|u| = p₁*; by Lemma 8.1.1 *v* has periods *p₂ − p₁* and *p₃ − p₁* (and *p₁*, as a factor), *|v| ≥ f(p) − p₁ = f(p′)*, so by induction *v* has period *gcd(p)*; then Lemma 8.1.3 (a word with period *q* having a factor of length ≥ *q* with period *r | q* has period *r*) is applied with *q = p₁*.

**Gap.** Lemma 8.1.3 needs *|v| ≥ p₁*, i.e. *|w| ≥ 2p₁*; the proof does not check it, and it is false for *p = (a, a, a)*, where *f = a* and *v* may be empty. **Repair.** If *p₁ = p₂ = p₃* the conclusion is the hypothesis. Otherwise *p′ = S(p)* has middle entry ≥ 1 (if *p₂ > p₁* its entries include *p₁* and *p₃ − p₁ ≥ 1*; if *p₂ = p₁ < p₃* it is *(0, p₁, p₃ − p₁)*), and *p₁* is one of its entries, so assertion 3 gives *|v| ≥ f(p′) ≥ max(p′) ≥ p₁*. The induction measure decreases (*p′₁ ≤ p₁* and *|p′| = |p| − 2p₁*), and every terminal triple *(0, a, b)* reached this way has *a ≥ 1*, the two-period theorem. Entries equal to 0 are not periods and impose nothing. Computationally (coincidence graph, below) no word of length ≥ *f(p)* with the three periods lacks period *gcd(p)* for any ordered triple with entries ≤ 40, under either the source or the weak-period convention.

### 5. Good triples. *(independently proved)*

(a) *p* is good with *p₁ ≥ 1* iff its sequence reaches *(1, 1, 1)* (then *(0, 0, 1)*, so *h = 1*): the only triple with non-zero first entry whose image under *S* is *(0, 0, 1)* is *(1, 1, 1)*.
(b) A good triple with *p₁ = 1* is *(1, k, k)*: from *(1, a, b)* the sequence runs to *(1, 1, b − a + 1) → (0, 1, b − a)*, with *h = b − a + 1*.
(c) For good *p*, *f = (p₁ + p₂ + p₃ − 1)/2*, *|p|* is odd (assertion 1), and assertion 3 gives *p₃ ≤ p₁ + p₂ − 1*; the parity excludes *p₃ = p₁ + p₂ − 2*. Hence either *p₃ = p₁ + p₂ − 1* (then *f = p₃*) or *p₃ ≤ p₁ + p₂ − 3* (then *f − 1 ≥ p₃*).
(d) Good triples with *p₁ ≥ 2* have *p₁ < p₂ < p₃* (observed for all 443 with entries ≤ 40; *unknown* in general beyond that check — not needed below).

### 6. Inverse construction: extremal words. *(independently proved; computational check)*

Define *W(1, 1, 1) = ε* and, for a good *p ≠ (1,1,1)*, *W(p) = x · W(S(p))* where *|x| = p₁*, *x[i] = W(S(p))[i]* for *i < |W(S(p))|* and *x[i]* a new letter otherwise. This is the source's induction run backwards.

*For every good triple, W(p) has length f(p) − 1 and weak periods p₁, p₂, p₃; if p₁ ≥ 2 it does not have period 1.*

Proof. By 5(a) the recursion descends through good triples with *p₁ ≥ 1* to *(1,1,1)*. Length: assertion 2 and *f(1,1,1) − 1 = 0*. Periods, by induction with *v = W(p′)*: *w = xv* has weak period *p₁* (for *i < p₁* with *i + p₁ < |w|*, *w[i] = x[i] = v[i] = w[i + p₁]*; for *i ≥ p₁*, *w[i] = v[i − p₁]* and *w[i + p₁] = v[i]*, and *p₁* is an entry of *p′*); and if *w* has weak period *p₁* and its suffix *v* of length *|w| − p₁* has weak period *q*, then *w* has weak period *p₁ + q* (*w[i] = w[i + p₁] = v[i] = v[i + q] = w[i + p₁ + q]*), giving *p₂* and *p₃* from the entries *p₂ − p₁*, *p₃ − p₁* of *p′*. (The same composition is stated for periods at ms p. 242 and Problem 8.1.1.) Period 1: along the sequence of a good *p* with *p₁ ≥ 2* the first triple with first entry 1 is some *(1, k, k)* (5b), *W(1, k, k)* is constant of length *k − 1*, and its predecessor has first entry ≥ 2, so it is *(k, k + 1, 2k)* with *k ≥ 2*; there *|x| = k > k − 1*, a new letter enters, and every later word has this one as a suffix. ∎

**Example.** *(2,3,4) → (1,2,2) → (1,1,1)* gives *W(2,3,4) = aba*; *(4,6,7) → (2,3,4)* gives *abacaba*; *(7,11,13) → (4,6,7)* gives *abacabaabacaba*, exactly the word of Example 8.1.10 (ms p. 242; source-stated length 14, periods 7, 11, 13, *f = 15*; checked mechanically).

### 7. Tightness and Problem 8.1.8. *(independently proved from 5–6; computational check)*

* For good *p* with *p₁ ≥ 2* and *p₃ ≤ p₁ + p₂ − 3*, *W(p)* has length *f(p) − 1 ≥ p₃*, so it has the three periods in the source sense and lacks period 1: the bound of Theorem 8.1.7 is attained. This proves Problem 8.1.8 (ms p. 270) for these triples, reading it, as Remark 8.1.9 intends, with "and not period gcd" (as printed the problem omits that clause, and *aⁿ* would satisfy it).
* For good *p* with *p₃ = p₁ + p₂ − 1* (for example *(2,3,4)*, *(2,5,6)*, *(3,4,6)*), *f(p) − 1 = p₃ − 1 < p₃*, so no word of length *f(p) − 1* has period *p₃* in the source's sense (ms p. 238 requires *p ≤ |w|*), and every word with the three periods has length ≥ *f*: **Problem 8.1.8 as printed fails for these triples; the smallest is (2, 3, 4)**. With weak periods it holds (*W(2,3,4) = aba*). In this case *W(p)* is a two-period Fine–Wilf extremal word for *(p₁, p₂)* (length *p₁ + p₂ − 2*).
* Good triples with *p₁ = 1* are *(1, k, k)*; every word has period 1, so the bound is never attained there.
* Two letters always suffice for bare tightness: identifying letters preserves every period, and a word lacking period *gcd* keeps that property under any identification leaving two letters in different classes. The three letters of Problem 8.1.8 are those of the generic word.

### 8. Coincidence classes (the period graph of law.fine-wilf with three edge lengths). *(computational evidence, entries ≤ 40; conjecture beyond)*

Join positions *i* and *i + pⱼ* of a length-*n* word. A word has the periods iff it is constant on components; components lie inside residues mod *gcd(p)*, so some word lacks period *gcd(p)* iff there are more than *min(n, gcd(p))* components, and then a binary one does. At length *f(p) − 1*, for each of the 218 good triples with *p₁ ≥ 2* and *p₃ ≤ p₁ + p₂ − 3* (entries ≤ 40) there are exactly **3** components and *W(p)* uses exactly 3 letters, so *W(p)* is, up to renaming letters, the unique word of that length with the three periods using three letters. For the 225 good triples with *p₃ = p₁ + p₂ − 1* there are 2 components (weak periods). Whether this holds for all good triples is a conjecture here; the Notes (ms p. 272) attribute a solution of Problem 8.1.8 to Castelli et al. 1999 and identify the words as Arnoux–Rauzy-type; neither paper was consulted (*unknown* beyond the attribution).

## Open and unchecked

* Theorem 8.1.7 also holds under weak periods in the computed range; the repaired proof above is written for the source convention (the weak version needs Lemma 8.1.1 for weak periods, not checked here).
* Exact threshold for non-good triples: the computed table (`table-B40.tsv`, column `N_strict`) gives it for entries ≤ 40; no formula is proposed.
* Generalisation to more periods (attributed to Justin 2000 in the Notes): not examined.
* This record has not had an independent second reading.
