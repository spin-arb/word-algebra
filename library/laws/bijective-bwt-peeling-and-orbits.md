```toml
id = "bijective-bwt-peeling-and-orbits"
kind = "law"
notation = "As in library/constructions/bijective-bwt.md. a = least letter, z = greatest letter of A; over a binary alphabet a < b. rev = reversal, comp = the order-reversing letter involution, rc = rev o comp. A fixed point is w with BBWT(w) = w."
standing = "independently-proved (P1-P6) + computational-evidence (P7-P9)"
statement = "(P1) BBWT(u a^k) = a^k BBWT(u) when u does not end in a; BBWT(z^k u) = BBWT(u) z^k when u does not start with z. (P2) BBWT(w) begins with the last letter of w; every fixed point has equal first and last letters. (P3) Binary, one b: BBWT(a^i b a^j) = a^j b a^i (and dually). (P4) Binary, two b's: BBWT(a^i b a^j b a^k) = a^k b a^g b a^f, (g, f) = (i-j-1, 2j+1) if i > j and (j-i, 2i) if i <= j; dually with a and b exchanged. (P5) The binary fixed points with exactly one b are a^i b a^i; with exactly two b's they are b a^m b and a^(2t+1) b a^t b a^(2t+1); dually. (P6) In a binary fixed point ending in a^k (u not ending in a) the leading a-run also has length k. (P7) No identity B o s = s o B or B o s = s o B^-1 holds for s in {rev, comp, rc} from n = 6 on. (P8) Fixed-point counts and orbit spectra (census). (P9) Run counts against T and against the reverse (census)."
hypotheses = ["finite totally ordered alphabet; P3-P6 binary", "P1: k >= 0, u any word with the stated boundary condition (possibly empty)"]
sources = [
  "No trilogy source states P1-P9; the parts are those of library/constructions/bijective-bwt.md (appcw pp. 13-15, 94-95; acow pp. 331-336, Lemma 11.5.4 on p. 333)",
  "External context, not checked: S. Mantaci, A. Restivo, G. Rosone, F. Russo, M. Sciortino, On fixed points of the Burrows-Wheeler transform, Fundam. Inform. (2017) (fixed points of the ordinary BWT); E. Biagi, D. Cenzato, Zs. Lipták, G. Romana, On the number of equal-letter runs of the bijective Burrows-Wheeler transform, Theor. Comput. Sci. 1027 (2025) 115004 (a family with r_B(s) and r_B(rev s) differing by Theta(log n)). One web search (2026-12-08) found no study of BBWT fixed points or orbits; literature status of P1-P7 unknown"
]
dependencies = ["library/constructions/bijective-bwt.md", "library/constructions/gessel-normalisation.md"]
evidence = ["research/transformations-and-realisations/bijective-bwt-lyndon-composition/LOG.md", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/findings.tsv", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/check.py", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/check.out", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/census.py", "research/transformations-and-realisations/bijective-bwt-lyndon-composition/census.out"]
```

# Peeling, fixed points and orbits of the bijective BWT

## What this says

The bijective BWT moves trailing copies of the least letter to the front and leading copies of the greatest letter to the back, and otherwise transforms the core (P1). Its first output letter is always the input's last letter (P2). On binary words with one or two occurrences of the minority letter it has closed forms (P3, P4), which classify the fixed points there exactly (P5). Beyond that the permutation is irregular: it respects none of the obvious symmetries (P7), and its orbits on A^n grow long quickly (P8).

## Proofs

**Row order facts.** Let w = l_1 ... l_k (Lyndon, nonincreasing). (i) For a Lyndon word l and a conjugate c of l, l^omega <= c^omega: equal-length words compare in their first |l| letters, and l <= c. (ii) If l > l' are Lyndon then l^omega > l'^omega (acow Lemma 11.5.4, p. 333). (iii) Two conjugates with equal omega-powers are equal words.

**P1.** Let a be the least letter, u not ending in a. The last Lyndon factor of u (if u is nonempty) is a letter c > a or a Lyndon word of length >= 2 ending in a letter > a; either way it is > a (a Lyndon word with a as a proper prefix is > a). So the factorisation of u a^k is that of u followed by k factors a, by uniqueness. The rows from the k factors a have key a^omega, which is strictly below every other key (any other primitive row c has c^omega > a^omega). They come first and end in a; the remaining rows are exactly those of BBWT(u), in the same order. Dually for z: u not starting with z makes the first Lyndon factor of u start with a letter < z, hence < z; the factorisation of z^k u is z, ..., z, then that of u; the rows z have the strictly greatest key z^omega and come last.

**P2.** By (i) and (ii), the omega-least row is the last (least) factor l_k itself (equal factors give identical rows). Its last letter is the last letter of w. A fixed point therefore satisfies w_1 = BBWT(w)_1 = w_n.

**P3.** a^i b a^j has factors a^i b, then j factors a. By P1 the a's contribute a^j in front. The conjugates of a^i b, in increasing omega order, are a^i b, a^(i-1) b a, ..., b a^i (more leading a's means smaller); their last letters are b, a, ..., a. So the output is a^j b a^i. Dually b^i a b^j has factors b (i times), then a b^j; the conjugates of a b^j in increasing order are a b^j, b a b^(j-1), ..., b^j a, with last letters b, ..., b, a; so the output is b^j a b^i.

**P4.** By P1 it suffices to take k = 0. Write v = a^i b a^j b.
- i = 0: factors b, a^j b; by P1 (greatest letter) and P3, BBWT(v) = b a^j b = a^0 b a^(j) b a^0, matching (g, f) = (j, 0).
- i > j: v is Lyndon. Its rotations are a^(i-s) b a^j b a^s (s < i), a^(j-t) b a^i b a^t (t < j), b a^j b a^i and b a^i b a^j. Sort by the number r of leading a's, larger r first. For r > j only the first family occurs (s = i - r): last letters b (s = 0) then a (s >= 1), giving b a^(i-j-1). For 1 <= r <= j both families occur; the row a^r b a^i b a^(j-r) precedes a^r b a^j b a^(i-r) because a^i b < a^j b when i > j; the pair for r = j contributes b, a (t = 0, s = i - j >= 1), and each r < j contributes a, a. Then the two rows starting with b: b a^i b a^j < b a^j b a^i, with last letters a, a when j >= 1 (b, a when j = 0). Collecting: b a^(i-j-1) b a^(2j+1) in both cases.
- 1 <= i < j: factors a^i b, a^j b. Rows with r > i leading a's come from a^j b only (t = j - r < j - i): b a^(j-i-1). For r = i the row a^i b a^(j-i) from a^j b (last letter a) precedes the factor a^i b itself (last letter b): their omega-powers read a^i b a^j b ... and a^i b a^i b ..., and j > i. For r < i the same comparison (a^r b a^j b ... against a^r b a^i b ...) orders the pair, and each contributes a, a. Then b a^j < b a^i (as omega-powers), last letters a, a. Collecting: b a^(j-i) b a^(2i).
- i = j >= 1: two equal factors a^i b; each row doubles: b b a^(2i) = (g, f) = (0, 2i).
The dual statement is the same computation with a and b exchanged and the order reversed (the word b^k a b^j a b^i is rc(a^i b a^j b a^k)); it is checked separately, not inferred from a symmetry, since P7 shows BBWT has none in general.

**P5.** One b: a^j b a^i = a^i b a^j iff i = j. Two b's: by P4 the image of a^i b a^j b a^k is a^k b a^g b a^f; equality needs k = i, g = j, f = k. If i <= j: j - i = j forces i = 0, then f = 0 = k. If i > j: i - j - 1 = j and 2j + 1 = k = i, i.e. i = k = 2j + 1. Dually for two a's.

**P6.** Let w = u a^k be fixed, u nonempty not ending in a (else w = a^n). By P1, BBWT(w) = a^k BBWT(u), and by P2 BBWT(u) begins with the last letter of u, which is not a. So w begins with exactly a^k. The corresponding statement for runs of b at both ends is observed for all binary fixed points of length <= 16 (check.out C11) but not proved: P1 puts b^i at the end of the image, and whether BBWT(u) can end in b when u begins with a is not settled here.

## Computational evidence (P7-P9)

- P1-P5 checked: P1 on all 84,133 nonempty words of q = 2 (n <= 14), 3 (n <= 9), 4 (n <= 7); P3 to n = 59; P4, P5 to n = 60; zero failures (check.out C5-C10).
- **P7.** Smallest failures: B o rev = rev o B and B o comp = comp o B at aabb; B o rev = rev o B^-1 and B o comp = comp o B^-1 at baaba; B^-1 o rev = rev o B at aaabb; B o rc = rc o B at aababb; B o rc = rc o B^-1 at aabb; B^-1 o rc = rc o B^-1 at babbaa (census.out).
- **P8.** Binary fixed-point counts, n = 1..16: 2, 2, 4, 4, 6, 6, 6, 6, 12, 10, 13, 7, 9, 19, 16, 10; ternary n = 1..9: 3, 3, 9, 11, 19, 25, 28, 32, 67. The longest orbit on binary words of length n = 7..16: 16, 30, 60, 78, 156, 484, 546, 1094, 2966, 2876. Words with BBWT(w) = rev(w), binary n = 1..16: 2, 4, 8, 14, 22, 34, 50, 70, 94, 121, 152, 191, 236, 285, 344, 410 (P3 accounts for the one-b and one-a words).
- Binary fixed points with three b's for n <= 35 include b a^m b a^(2m) b for every m tested and sporadic others such as a^4 b a b a^2 b a^4 (n = 14) and a^4 b a b a^5 b a^4 (n = 17); no classification is offered.
- **P9.** Over binary words of length n <= 16, r(BBWT w) and r(T w) differ by at most 8 in either direction at n = 16, and r(BBWT w)/r(BBWT rev w) reaches 4 (babaababaabaa, n = 13; babaabaababaabaa, n = 16). This is consistent with, and does not check, the external Theta(log n) family.

## Open

- Classify the binary fixed points with three or more minority letters; prove or refute the b-side of P6.
- Is there a law for the last letter of BBWT(w) dual to P2?
- Growth and arithmetic of the orbit lengths on a fixed Parikh class.
