```toml
id = "bwt-run-sensitivity-k-letters"
kind = "law"
notation = "A finite alphabet with k >= 2 letters and a fixed total order <; r_<(w) = number of maximal equal-letter runs of BWT_<(w) (last column of the sorted rotations of the cyclic word w); for a morphism phi: A* -> A*, Delta_phi(w) = r_<(phi w) - r_<(w) and AS_phi(n) = max_{|w| = n} Delta_phi(w) (FRSU 2025, Definition 24); phi has bounded sensitivity when sup_n AS_phi(n) < infinity; rho = the order-reversing letter bijection; <^pi the order c <^pi d iff pi(c) < pi(d); mu_x, tau_x the elementary episturmian morphisms and sigma_delta(z) as in library/laws/episturmian-bwt-shells.md; lambda(c) = last letter of phi(c); X_phi = phi(A^omega); Pref_L = set of length-L prefixes of X_phi; an interior pair (s, p) of phi: phi(c) = u p s with s a nonempty proper suffix and p a letter"
standing = "independently-proved"
statement = "(A) Orders. For every word w, r_>(w) = r_<(w), where > is the reverse order. For k >= 3 and every order <' other than < and >, sup_w (r_{<'}(w) - r_<(w)) = infinity: on a triple x < y < z whose induced <'-order has middle letter x or z, the standard episturmian words sigma_{(xz)^q}(y), q >= 2, have r_< = 3 and r_{<'} = 2q + 2. Hence a letter bijection pi has bounded sensitivity iff pi is the identity or rho (Delta = 0 for both); all letter bijections preserve primitivity, so FRSU's binary characterisation (bounded sensitivity iff primitivity-preserving, Theorem 38) does not extend to k >= 3. (B) Episturmian morphisms. Write an episturmian morphism as phi = psi o pi with psi a product of l elementary morphisms mu_x, tau_x and pi a letter bijection. If pi is the identity or rho, then 0 <= Delta_phi(w) <= 2l for every primitive w; otherwise phi has unbounded sensitivity. (C) Block-sorting criterion. Suppose for some K >= 0: (C1) for letters c < d every word of phi(c) X_phi is smaller than every word of phi(d) X_phi, already on the first max(|phi(c)|, |phi(d)|) + K letters; (C2) for every interior pair (s, p), s.Pref_K and Pref_{|s|+K} are disjoint; (C3) for interior pairs (s, p), (t, p') with p != p', the length-(max(|s|, |t|) + K) prefixes of s X_phi and t X_phi are disjoint. Then for every primitive w the preceding letters of the rows of the BWT matrix of phi(w) that begin at block starts read lambda(BWT_<(w)) in order, and Delta_phi(w) <= 2 N with N the number of length-L* prefixes of s X_phi over all interior s, L* = K + max |s|. The same bound holds for every morphism conjugate to phi and for rho o phi. (D) Evidence on the ternary census: of the 5,856 injective morphisms {a,b,c} -> {a,b,c}^+ with total image length <= 6, 222 satisfy C up to conjugacy and rho (so have bounded sensitivity); 6 more look bounded but escape C; every one of these 228 is order-preserving or order-reversing on rotations, and conjecturally bounded sensitivity implies that."
hypotheses = ["A totally ordered; for A: k >= 3 for the unbounded direction (k = 2 has only the identity and rho)", "Delta is taken over primitive w; for w = v^e, BWT(w) repeats each letter of BWT(v) e times and phi(w) = phi(v)^e, so nothing changes", "B: every episturmian morphism has the form psi o pi, because pi o mu_x = mu_{pi(x)} o pi and pi o tau_x = tau_{pi(x)} o pi (Justin-Pirillo generators; not re-derived here)", "C: phi nonerasing; conditions C1-C3 are finite checks once K is fixed", "D: finite census and finite checks only; conjecture N is a conjecture"]
sources = [
  "G. Fici, G. Romana, M. Sciortino and C. Urbina, Morphisms and BWT-run Sensitivity, arXiv:2504.17443v1 (24 Apr 2025; MFCS 2025, LIPIcs 345, paper 49), freely available; PDF sha256 6c028ac468c2d458b2366216d7660ec39a50e1b7457e3844137a60505d36a758; preprint pages as printed in the LIPIcs template: Definition 24 and the three-letter example of a negative Delta before it (p. 23:11), Theorem 38 and Theorem 39 (p. 23:15), Example 40 (p. 23:15: a three-letter morphism with unbounded multiplicative sensitivity), Lemma 41 (p. 23:15: order-preserving rho_p), section 7 (p. 23:16: larger alphabets left open); final MFCS pagination unknown",
  "No source located states A, B, C or D; one extended web search (2026-12-08) found no k-letter BWT-run sensitivity result; literature status unknown"
]
dependencies = ["library/laws/episturmian-bwt-shells.md", "library/laws/episturmian-bwt-run-count.md"]
evidence = [
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/LOG.md",
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/findings.tsv",
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/thmA.py",
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/verifyC.py",
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/census-summary.out",
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/verifyC.out",
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/thmA.out",
  "research/transformations-and-realisations/bwt-run-sensitivity-k-letters/plateau.out"
]
```

# Which morphisms keep the BWT run count within a constant, over any alphabet

## What this says

Fici, Romana, Sciortino and Urbina (FRSU) proved that a binary morphism changes the number r of BWT runs by at most a constant exactly when it maps primitive words to primitive words. They left larger alphabets open. Over three or more letters that answer is wrong, and the obstruction is the order. Relabelling the letters is always primitivity-preserving, yet every relabelling except the identity and the order reversal changes r without bound. This follows from the episturmian shell law: the same standard episturmian word can have 3 runs under one order and 2q + 2 under another. Composing with the shell law gives the episturmian answer: an episturmian morphism has bounded sensitivity exactly when its letter-permutation part is the identity or the reversal.

The positive side is a block-sorting criterion. It generalises the proof of the shell law: if the images of the letters sort the way the letters do, and each row of the BWT matrix that starts inside an image is placed, against every other row with a different preceding letter, by a bounded lookahead, then the BWT of phi(w) is the relabelled BWT of w with a bounded number of constant blocks inserted. On the census of all 5,856 injective ternary morphisms with total image length at most 6, this criterion, closed under conjugation and reversal, certifies 222 morphisms. Six more look bounded but escape it (Thue-Morse-like images such as a -> ac, c -> ca).

| Part | Statement | Standing |
|---|---|---|
| A | reverse order invariant; any other order unbounded; letter bijections | independently proved; family checked by naive BWT for all ordered triples and all orders, k = 3, 4, q = 2..7 (3,672 cases, words up to length 1,596), 0 failures |
| B | episturmian phi = psi o pi bounded iff pi in {id, rho}, then Delta in [0, 2l] | independently proved from A and S2; census: the 14 members of the monoid generated by mu_x, tau_x and rho within the length bound look bounded, and all 28 other episturmian morphisms there grow |
| C | block-sorting criterion, Delta <= 2N | independently proved; 222 covered morphisms checked on all ternary Lyndon words of length <= 8 (structure and bound), 0 failures; the two worked examples checked exactly on 3,502 Lyndon words |
| D | census and conjecture N | computational evidence (D's counts), conjecture (N) |

No second reader. Finite checks are evidence only; the general statements rest on the arguments below.

## A. Orders and letter bijections

*Reversal.* The rotations of a primitive word are distinct words of the same length, so the lexicographic order for > is exactly the reverse of the one for <. Hence BWT_>(w) is BWT_<(w) read backwards, and r is unchanged.

*Any other order.* Let <' be neither < nor >. Colour each pair of letters by whether <' agrees with < on it. Both colours occur, and any two pairs are joined by a chain of pairs sharing a letter, so some letter x0 lies in an agreeing pair {x0, y0} and a disagreeing pair {x0, z0}. On {x0, y0, z0} the two orders are neither equal nor reversed. The three orders on a triple that are neither equal nor reversed to a given one are exactly those with a different middle letter. Name the triple x < y < z. Then y is not the <'-middle.

The BWT of a word over {x, y, z} only compares those letters, so it depends only on the induced order. Take w_q = sigma_{(xz)^q}(y) and apply the run-count formula R1 of [episturmian-bwt-run-count](episturmian-bwt-run-count.md). Under <, each x has only larger letters after it and each z only smaller ones (its later letters are x, z and finally y). So Lw = z^q, Rw = x^q, and r_<(w_q) = r(z^q y x^q) = 3. If x is the <'-middle, take y <' x <' z (the reversal gives the same r by R2). Every x has y below and z above it later, every z has smaller letters later, and no z has a larger one. So Lw = (xz)^q, Rw = x^q, and r = r((xz)^q y x^q) = 2q + 2. If z is the <'-middle, take x <' z <' y. Then Lw = z^{q-1} (the last z sees only y, above it), Rw = (zx)^q, and r = r(z^{q-1} y (zx)^q) = 2q + 2 for q >= 2. Either way r_{<'}(w_q) - r_<(w_q) = 2q - 1. The words have length exponential in q, so this shows an Omega(log n) sensitivity. The exhaustive maxima for ternary words of length n <= 12 grow linearly (0, 0, 1, 2, 2, 3, 3, 4, 5, 6, 6 for n = 2..12; LOG attempt 1), so log n is not the true rate. The true rate is not determined here (unknown).

*Bijections.* BWT_<(pi w) = pi(BWT_{<^pi}(w)) ([episturmian-bwt-shells](episturmian-bwt-shells.md) S1), so Delta_pi(w) = r_{<^pi}(w) - r_<(w). This is 0 for pi = id and pi = rho (since <^rho is >), and unbounded otherwise. Every bijection preserves primitivity. Over two letters the only bijections are id and rho, consistent with FRSU Theorem 38. FRSU's three-letter examples already show that Delta can be negative (p. 23:11) and that a three-letter morphism can have unbounded multiplicative sensitivity (Example 40). A is the statement that relabelling alone, the simplest primitivity-preserving morphism, already breaks the binary characterisation.

## B. Episturmian morphisms

Write phi = psi o pi as in the hypotheses, with l elementary factors in psi. By S2 of the shell law each elementary factor changes r by 0, 1 or 2, so 0 <= r(psi v) - r(v) <= 2l for every primitive v. With v = pi(w):

Delta_phi(w) = [r(psi(pi w)) - r(pi w)] + [r_{<^pi}(w) - r_<(w)].

The first bracket lies in [0, 2l]. The second is 0 when pi is id or rho, and unbounded above otherwise by A. So phi has bounded sensitivity iff pi is id or rho, and then AS_phi <= 2l. The decomposition need not be unique, but boundedness is a property of phi, so every decomposition gives the same verdict. On the census, the 14 morphisms of the monoid generated by mu_x, tau_x and rho with total image length <= 6 all look bounded, and the 28 other episturmian morphisms of that size all grow (LOG attempt 2).

## C. The block-sorting criterion

Cut phi(w) into the blocks phi(w_1), ..., phi(w_n). A row of the BWT matrix is a *block row* if it starts at a block start and an *interior row* if it starts at an interior pair (s, p) of some block. A block row is phi applied to a rotation of w, read as an infinite periodic word, and its preceding letter is lambda of the previous letter of w. An interior row is s X with X in X_phi, and its preceding letter is p.

(i) *Block rows sort like w.* Let u < v be rotations of w, first differing at letters c < d. Then phi(u) and phi(v) agree up to phi(c) X versus phi(d) Y with X, Y in X_phi, and C1 puts phi(u) first. So the block rows appear in the order of the rotations of w, and their preceding letters read lambda(BWT_<(w)).

(ii) *Interior rows fall into finitely many keys.* Let L* = K + max |s| and call the length-L* prefix of an interior row its key. C2 says that the length-(|s| + K) prefix of s X differs from that of every block row, so the comparison with every block row is settled by the key, and all interior rows with a given key lie in one gap between consecutive block rows. C3 says that two interior rows with different preceding letters are settled by their keys, so rows with equal keys have equal preceding letters. Within a gap the interior rows appear in nondecreasing key order, so the letters inserted into that gap change at most (number of keys in the gap) - 1 times.

(iii) *Count.* Inserting a word with m runs into a word raises its run count by at most m + 1 <= 2m, and relabelling by lambda never raises it. Summing over gaps, r(phi w) <= r(w) + 2N.

Equal rows cannot carry different preceding letters: two block rows are distinct by C1 and primitivity of w, a block row and an interior row differ by C2, and interior rows with different preceding letters differ by C3. So the BWT is well defined even when phi(w) is a power. A morphism conjugate to phi gives conjugate images and the same BWT, and rho o phi has r_< (rho phi w) = r_>(phi w) = r_<(phi w) by A. So the bound transfers to both.

*Examples.* mu_x: images begin with x, interior pairs are (y, x) with y != x, and K = 0 already works. This recovers S1 (the shell law), with N = number of letters other than x. tau_x is conjugate to mu_x. (a, b, bc) under a < b < c: the interior pair (c, b) gives BWT(phi w) = BWT(w) b^{|w|_c}. (a, ac, b): BWT(phi w) = lambda(BWT w) a^{|w|_b} with lambda = (a c b). This morphism is not episturmian, and its letter-image order is a < ac < b, so it sorts like the letters while relabelling the last column. (a, b, ccac) needs K = 2. Its exhaustive maxima on Lyndon words still rise at n = 9, but C bounds it, and random words of length up to 600 plateau at Delta = 11 (plateau.c).

## D. Census and the necessity conjecture

All 5,856 injective morphisms {a,b,c} -> {a,b,c}^+ with total image length <= 6 (Sardinas-Patterson) were screened by naive BWT over all Lyndon words of length <= 10. Then the 224 whose maximum was constant for n = 7..10 were rescreened on 600 random words of length 16 to 48 and on standard episturmian words with directive length <= 7. Of these, 188 stayed flat and 36 grew (census-summary.out). Criterion C, closed under conjugation (shifting a common first or last letter) and rho, certifies 222 morphisms. It covers 182 of the 188 flat ones and 40 that the n <= 10 screen had classed as growing, whose growth was a transient that plateaus (plateau.c). The six flat morphisms outside C are (ab, ac, ba), (ac, b, ca), (ba, ac, ab), (bc, ca, cb), (ca, b, ac) and (cb, ca, bc). Each holds Delta <= 2 up to length 600 (computational evidence only). (ac, b, ca) carries the Thue-Morse morphism on {a, c}, and its blocks are not synchronised at bounded lookahead.

*Conjecture N.* Over a ternary alphabet, every injective morphism with bounded sensitivity is order-preserving or order-reversing on infinite words (u < v implies phi(u) < phi(v), or implies phi(u) > phi(v)). Evidence: every one of the 228 bounded or bounded-looking morphisms of the census passes this test on all rotations of Lyndon words of length <= 6. So do 1,288 morphisms outside that set, which the screens class as growing, so order preservation alone is not sufficient.

## Open

1. A characterisation of bounded sensitivity over k >= 3 letters: prove N, and find the condition that separates the 6 uncovered flat morphisms (Thue-Morse type) from the 1,288 order-preserving growing ones.
2. The exact growth of sup_w (r_{<'}(w) - r_<(w)) for two orders. The ternary exhaustive maxima look linear in n, against the logarithmic episturmian family.
3. Whether C, restricted to two letters, recovers FRSU's primitivity-preserving class, or only its synchronising part.
