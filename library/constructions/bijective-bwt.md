```toml
id = "bijective-bwt"
kind = "construction"
notation = "A a totally ordered alphabet; w = w_1...w_n; w = l_1 l_2 ... l_k its Lyndon factorisation (l_1 >= ... >= l_k); for a primitive word c, c^omega its infinite power; omega order: c before d iff c^omega < d^omega lexicographically; BBWT(w) = last letters of all conjugates of all l_i listed in omega order; T = the transform of appcw Problem 1.8.3 (last column of the sorted cyclic shifts); std(L) = the standard permutation of a word L (j -> position in L of the j-th letter of the stable sort of L); sigma(w) = the Gessel normalisation (acow sec. 11.5); r(i) = n+1-i"
standing = "independently-proved (composition, inverse, Gessel identification, Problem 1.8.3 repair) + computational-evidence; parts source-stated"
statement = "BBWT is a bijection A^n -> A^n preserving the Parikh vector. Its inverse reads the cycles of std(L) as necklaces, takes their Lyndon representatives and concatenates them in nonincreasing order. The cycle type of std(BBWT w) is the Lyndon type of w, and std(BBWT w) = r o sigma(w) o r, so BBWT is Gessel's bijection of acow Theorem 11.6.1 written as a word. The non-injective T of appcw Problem 1.8.3 factors as T(w) = BBWT(min conjugate of w)."
hypotheses = ["finite totally ordered alphabet", "n >= 0; the empty word maps to itself", "the identification with sigma uses the conventions of library/constructions/gessel-normalisation.md (order (11.5.1), position tie-break)"]
sources = [
  "appcw / appcw-ms (sha256 a9303114...10825), manuscript pp. 13-15, sec. 1.2.5: Lyndon words, uniqueness of the nonincreasing Lyndon factorisation and Algorithm LyndonFactorization (linear time); printed 2005 locators unknown",
  "appcw / appcw-ms, manuscript pp. 94-95, Problem 1.8.3 (the transform T, worked on abracadabra, with the request to show T is a bijection); p. 99, Notes (names T the Burrows-Wheeler transformation, cites Manzini 2001)",
  "acow / acow-ms (sha256 24d07369...abd8e), manuscript pp. 331-336, secs. 11.5-11.6: order (11.5.1), Lemma 11.5.4, Prop. 11.5.5, Theorem 11.6.1; as recorded in library/constructions/gessel-normalisation.md",
  "External, definitions only (not checked): J. Y. Gil and D. A. Scott, A bijective string sorting transform, arXiv:1201.3077 (2012), introduces the transform; M. Kufleitner, On bijective variants of the Burrows-Wheeler transform, arXiv:0908.0239 (2009)"
]
dependencies = ["library/constructions/gessel-normalisation.md", "library/laws/ebwt-multi-necklace-first-return.md", "library/constructions/appcw1-word-algorithms.md"]
evidence = ["research/transformations-and-realisations/bijective-bwt-lyndon-composition/LOG.md", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/findings.tsv", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/bbwt.py", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/check.py", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/check.out"]
```

# The bijective Burrows-Wheeler transform, assembled from the trilogy

## Why it is here

Problem 1.8.3 of appcw (p. 95) asks the reader to show that the Burrows-Wheeler transform T is a bijection. It is not: T(ab) = T(ba), and T is constant on conjugacy classes (recorded in research/transformations-and-realisations/appcw1-algorithms-on-words/findings.tsv). The trilogy nevertheless contains every part of a genuine bijection of A^n onto itself: the Lyndon factorisation (appcw sec. 1.2.5) and the omega-ordered sorting of conjugates of several necklaces that underlies the Gessel normalisation (acow sec. 11.5). Composing them gives the bijective BWT of Gil and Scott. This record assembles it, proves it from acow Theorem 11.6.1, and states exactly how T factors through it.

## Construction

Input w in A^n.

1. **Factor.** w = l_1 l_2 ... l_k, Lyndon words, l_1 >= l_2 >= ... >= l_k (appcw pp. 14-15; unique).
2. **List rows.** Every conjugate c of every l_i, with multiplicity: n rows in all.
3. **Sort** the rows by c^omega. Rows with equal omega-powers are identical words (two conjugates c, d of primitive factors with c^omega = d^omega are equal), so ties do not affect the output.
4. **Output** BBWT(w) = the last letters of the sorted rows.

Comparing c^omega and d^omega needs at most |c| + |d| letters (Fine and Wilf), so the sort costs no more than a sort of 2n-letter keys; linear-time constructions exist in the external literature (not checked here).

**Inverse.** Given L in A^n, let F be the stable sort of L and std(L)(j) the position in L of the letter F_j. Each cycle (j, std(L)(j), ...) spells a word F_j F_{std(L)(j)} ...; it is a necklace. Take the Lyndon (least) conjugate of each, sort the results nonincreasingly, and concatenate.

## Statements

| statement | standing | argument / evidence |
|---|---|---|
| B1. BBWT is a bijection of A^n, preserves the Parikh vector, and has inverse as above. The cycle type of std(BBWT w) is the multiset of lengths |l_i| | independently-proved; computational-evidence | Parikh: the rows are all conjugates, so the last column is a rearrangement of w. Bijection: from B2 and acow Theorem 11.6.1 (below). Inverse: in the sorted list, the row of a conjugate c = x u (x a letter) and the row of its rotation u x stand in omega order exactly as their first-letter-stripped forms, because (x u)^omega = x (u x)^omega; so among rows beginning with x the order is that of their rotations, which is the order of the occurrences of x in the last column. This is the stable LF-correspondence, so std(L) sends the row of c to the row of its rotation u x, and its cycles are the necklaces of the factors. Equal factors give separate cycles. CFL uniqueness then returns w. Checked: inverse and onto-ness for all words, q = 2 (n <= 14), 3 (n <= 9), 4 (n <= 7): 84,136 words, check.out C0-C2 |
| B2. **Gessel identification.** std(BBWT w) = r o sigma(w) o r, where sigma(w) is the Gessel normalisation and r(i) = n+1-i | independently-proved; computational-evidence | Let pi rank the positions of w by the order (11.5.1): descending key p(a) (the omega-power of the conjugate starting at a), ties by increasing position. Set rho = r o pi: rho ranks positions by ascending key, ties by decreasing position. Ties occur only between the same offset in two equal factors, and the rotation map succ keeps each position inside its factor, so the tie-break is rotation-invariant; hence rho is a valid row order for step 3 and, by the argument of B1, std(L) = rho o succ o rho^{-1} (the row whose last letter is w_a is the conjugate starting at succ(a)). The gessel-normalisation record's successor identity G3 gives sigma o pi = pi o succ. Substituting, std(L) = r pi succ pi^{-1} r = r sigma r. Checked on all 84,133 nonempty words of the ranges above (C3) |
| B3. **BBWT is Theorem 11.6.1.** The map w -> BBWT(w) is the composite of Gessel's bijection w -> (sigma, s) (acow Theorem 11.6.1, all types together) with the bijection (sigma, s) -> L given by L_{std(j)} = F_j | independently-proved (from B2) | L is recovered from (std(L), F), and F is the reverse of the nonincreasing rearrangement s; std(L) = r sigma r. Conversely std(L) and F determine L. Since Theorem 11.6.1 is a bijection onto the admissible pairs, and every L in A^n arises from its own (std(L), F), BBWT is a bijection. The admissibility condition (s drops at each descent of sigma) is the familiar fact that std(L) increases on each block of equal letters of F |
| B4. **Problem 1.8.3 repaired.** For every nonempty w, T(w) = BBWT(m), where m is the least conjugate of w | independently-proved; computational-evidence | m = l^e with l Lyndon (the least conjugate of a power is the power of the least conjugate), and its Lyndon factorisation is l, l, ..., l (e equal factors). T lists the n cyclic shifts of w, which are the conjugates of l each repeated e times; ordinary lexicographic order of equal-length conjugates of l^e agrees with the order of their omega-powers. So both transforms list the same multiset of rows in the same order. Checked C4 on all 84,133 nonempty words, primitive and imprimitive |
| B5. Consequences of B4 | independently-proved | T is injective on conjugacy classes (the recorded finding), because BBWT is injective on least conjugates. Its image is BBWT of the set of powers of Lyndon words; on Lyndon words T and BBWT coincide. BBWT extends T from necklaces to all words by letting the Lyndon factorisation supply the multiset of necklaces |

## Boundaries

- n = 0: the empty word, its own image. n = 1: the identity.
- A constant word x^n has n equal factors x; its image is x^n.
- The order matters: under the reversed order of A the Lyndon factorisation changes, and BBWT changes (B8 of the law record finds no symmetry with complementation).

## Worked example

w = abaab: Lyndon factorisation ab | aab. Rows (omega order): aab, aba (from aab), ab, baa (from aab), ba (from ab). Their omega-powers: aabaab..., abaaba..., ababab..., baabaa..., bababa...; last letters b, a, b, a, a. BBWT(abaab) = babaa. Inverse: F = aaabb, std = (1, 3, 4, 0, 2) (0-based), cycles (0 1 3)(2 4): spelling a a b and a b; Lyndon forms aab, ab; nonincreasing order ab, aab; concatenation abaab.

By contrast T(abaab) = T(aabab) = BBWT(aabab) = BBWT of the Lyndon word aabab.

## Related records

- library/laws/bijective-bwt-peeling-and-orbits.md: peeling, the first-letter law, binary closed forms, fixed points, orbits and failed symmetries.
- library/constructions/gessel-normalisation.md: G3, G4 used in B2.
