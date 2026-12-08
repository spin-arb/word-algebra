+++
id = "law.sturmian-copy-factorisations"
kind = "law"
notation = "Binary alphabet {a, b}. Standard sequence s_{-1} = b, s_0 = a, s_n = s_{n-1}^{d_n} s_{n-2} with d_n >= 1 (acow's convention with d_1 >= 1; d_1 = 0 is the same word with a and b exchanged); c = lim s_n the characteristic word; p_n = |s_n|; i_n = p_n + p_{n-1} - 2 (n >= 1), so i_1 = d_1 and i_{n+1} = i_n + d_{n+1} p_n. c[x, y) is the factor at positions x..y-1. s-factorisation (Crochemore or c-factorisation), with and without copy overlap, z_s, z_s^no, forced phrase, least copy distance and e_f = (|f| + d_f)/d_f as in law.copy-and-factor-complexity. T is the shift."
standing = "independently-proved (Theorems 1-3 and Corollary 4, arguments below; since the second reading F3, primitivity of standard words, is also proved here, so the proofs use acow only for the definitions); literature-stated (Theorem 1 is Berstel-Savelli 2006 Theorem 1 as given on the authors' slides, and Mohammad-Noori, Ghareghani, Sharifani arXiv:1011.5971v1 Remark 3); computational-evidence (Theorems 1-3 on 31 250 directive prefixes, Observation 5 on shifts, research/word-structures/sturmian-forced-copy-phrases/); conjecture (Conjecture 6, sharpened by the second reading); second-read 2026-12-08 (research/word-structures/sturmian-forced-copy-second-reading/: F1-F4, Lemmas A-B, Theorems 1-3 and the corollary re-derived by a different participant and agreed, with two corrections to the description of Phi_1 and a re-proof of F3; independent suffix-automaton witness on 23 328 directive prefixes, 0 failures)"
statement = "The s-factorisation of a characteristic Sturmian word is a, a^{d_1-1} (when d_1 >= 2), b, then Phi_1 = c[p_1, i_2) and Phi_n = c[i_n, i_{n+1}) for n >= 2, the phrase Phi_n (n >= 2) being a power of a conjugate of s_n and Phi_1 being s_1^{d_2-1} a^{d_1}, each with least copy distance p_n and lying with its copy in the prefix run c[0, i_{n+1}) of period p_n. The forced phrases are exactly a^{d_1-1} when d_1 >= 3 and Phi_n when d_{n+1} >= 2. The factorisation without overlap replaces each forced phrase of least copy distance p by pieces p, 2p, 4p, ..., truncated, so z_s^no - z_s equals the periodicity charge of law.copy-and-factor-complexity T5 exactly: on the prefix of length i_{N+1}, z_s = N + 2 + [d_1 >= 2] and z_s^no - z_s = [d_1 >= 3]·(ceil(log2 d_1) - 1) + sum_{n=2}^{N+1} (ceil(log2(d_n + 1)) - 1). Only the directive sequences (1,1,1,...) and (2,1,1,...) give no forced phrase. Shifts of characteristic words do have forced phrases: of the Fibonacci shifts T^k c, k < 20 000, only k = 0 and k = 1 have none, and every forced phrase of T^k c (k >= 1) observed ends by (phi^6 - 1)(k + 1) + 1, with an exact pattern at k = F - 1 for Fibonacci numbers F."
hypotheses = ["characteristic (standard) Sturmian words for Theorems 1-3 and Corollary 4; every d_n >= 1", "Observation 5 and Conjecture 6 concern finite prefixes of shifts T^k c only, a countable family of Sturmian words of each slope", "factorisations exactly as defined in law.copy-and-factor-complexity (appcw manuscript pp. 410-411)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 410-411; ch. 8, sec. 8.3.2; the s-factorisation with and without copy overlap (through law.copy-and-factor-complexity)",
  "acow; acow-ms; manuscript pp. 56-58; ch. 2, sec. 2.2.1; Proposition 2.2.3, standard words are primitive (through construction.standard-sturmian-words)",
  "acow; acow-ms; manuscript pp. 64-70; ch. 2, sec. 2.2.2; the standard sequence s_n = s_{n-1}^{d_n} s_{n-2} and Proposition 2.2.24, s_n is a prefix of the characteristic word (through construction.standard-sturmian-words)",
  "literature; J. Berstel and A. Savelli, slides 'Crochemore factorization of infinite words' for the MFCS 2006 paper (LNCS 4162, pp. 157-166, not read), https://lonati.di.unimi.it/miurvarese06/talks/savelli.pdf, sha256 ddc64adfe258177607849841b1394e062be4c1d0dcc3d1e3d2332e18efdad244; slide 'Sturmian words': c(s) = (a, a^{d_1-1}, b, a^{d_1} s~_1^{d_2-1}, s~_2^{d_3}, s~_3^{d_4}, ...)",
  "literature; M. Mohammad-Noori, N. Ghareghani, P. Sharifani, 'On z-factorization and c-factorization of standard episturmian words', arXiv:1011.5971v1, sha256 8e33e52173b20eefbcb8f37e95cfb3928b7be3d44c3792154b9aa9480a18611e; Remark 1 (c-factorisation of standard episturmian words, stated by modification of the proof of Theorem 6) and Remark 3 (the standard Sturmian case, 'from a point on')",
]
dependencies = ["library/laws/copy-and-factor-complexity.md", "library/constructions/standard-sturmian-words.md", "library/laws/sturmian-characterisations.md"]
evidence = ["research/word-structures/sturmian-forced-copy-phrases/LOG.md", "research/word-structures/sturmian-forced-copy-phrases/sfc.py", "research/word-structures/sturmian-forced-copy-phrases/sfc.out", "research/word-structures/sturmian-forced-copy-phrases/shifts.py", "research/word-structures/sturmian-forced-copy-phrases/shifts.out", "research/word-structures/sturmian-forced-copy-phrases/findings.tsv", "research/word-structures/sturmian-forced-copy-second-reading/LOG.md", "research/word-structures/sturmian-forced-copy-second-reading/sam.c", "research/word-structures/sturmian-forced-copy-second-reading/check.py", "research/word-structures/sturmian-forced-copy-second-reading/check.out", "research/word-structures/sturmian-forced-copy-second-reading/w3.py", "research/word-structures/sturmian-forced-copy-second-reading/w3.out", "research/word-structures/sturmian-forced-copy-second-reading/findings.tsv"]
+++

# Forced copy phrases of Sturmian words

The record [law.copy-and-factor-complexity](copy-and-factor-complexity.md) splits copy complexity into copies at a distance and *forced* phrases, which can only copy from a source that overlaps them. Its periodicity charge T5 bounds the extra cost of forbidding overlap by Σ(⌈log2 e_f⌉ − 1) over forced phrases. It observed that Fibonacci prefixes have no forced phrase although they contain cubes, and it left open whether any Sturmian word has one. This record answers that question for characteristic words, exactly in terms of the directive sequence. It also gives the factorisation without overlap in closed form, which attains T5 with equality. Finally it shows that the Fibonacci word is an exception that does not survive a shift.

"Checked" means exact computation from the definitions, with 0 failures, over every directive prefix (d_1, …, d_6) ∈ {1, …, 5}^6 followed by a tail of 1s and by a tail of 2s, on prefixes of length 20 000 (`sfc.out`). This is computational evidence, not proof. A second reader re-derived the proofs on 2026-12-08 and recomputed Theorems 1-3 with an independent method (see *Second reading* at the end).

## Four facts about the standard sequence (independently-proved)

- **F1.** s_{n−1} is a prefix of s_n for n ≥ 1, because d_n ≥ 1 (for n = 1, a is a prefix of a^{d_1}b).
- **F2.** For n ≥ 1, s_n s_{n−1} and s_{n−1} s_n differ exactly in their last two letters. *Proof.* For n = 1 they are a^{d_1}ba and a^{d_1+1}b. Next, s_{n+1}s_n = s_n^{d}(s_{n−1}s_n) and s_n s_{n+1} = s_n^{d}(s_n s_{n−1}) with d = d_{n+1}, so the claim passes from n to n + 1. ∎ (The same statement for standard pairs is acow Prop. 2.2.2, through the standard-words record.)
- **F3.** s_n is primitive (acow Prop. 2.2.3, source-stated). *Proof (second reading).* Let A_n and B_n count the letters a and b in s_n. Then (A_n, B_n) = d_n(A_{n−1}, B_{n−1}) + (A_{n−2}, B_{n−2}), so the determinant A_n B_{n−1} − B_n A_{n−1} changes sign at each step, and it is 1 for (s_0, s_{−1}) = (a, b). So gcd(A_n, B_n) = 1, and s_n = u^k forces k to divide both counts, so k = 1. ∎ So each conjugate of s_n is primitive, and a primitive word v occurs in vv only at 0 and |v|.
- **F4.** c has prefix s_{n+1}s_n for n ≥ 0. This holds because s_{n+2} = s_{n+1}^{d}s_n begins with s_{n+1}s_{n+1} or with s_{n+1}s_n, and s_{n+1} begins with s_n (F1). Here s_{n+2} is a prefix of c (acow Prop. 2.2.24).

## Lemma A: the prefix runs (independently-proved; checked)

For n ≥ 1, the prefix c[0, i_{n+1}) has period p_n. The period breaks at i_{n+1}: c[i_{n+1}] ≠ c[i_{n+1} − p_n].

*Proof.* Let d = d_{n+1} and q = p_{n−1}. By F4, c begins with s_n^d s_{n−1} s_n, of length dp_n + p_n + q. By F2, deleting the last two letters gives s_n^d · s_n s_{n−1} minus its last two letters, and by F1 this is a prefix of s_n^{d+2}. So c[0, i_{n+1}) has period p_n, where i_{n+1} = (d + 1)p_n + q − 2. At index i_{n+1}, c has the second-to-last letter of s_{n−1}s_n. The p_n-periodic word s_n^{d+2} has the second-to-last letter of s_n s_{n−1} there, and F2 says the two differ. ∎

**Lemma B (synchronisation).** Inside c[0, i_{n+1}), two occurrences of a factor of length ≥ p_n start at positions congruent mod p_n. *Proof.* The length-p_n factors of a word of period p_n whose prefix is s_n are conjugates of s_n, so apply F3. ∎

## Theorem 1: the s-factorisation (independently-proved; literature-stated; checked)

The s-factorisation (overlapping copies) of c is

  a, a^{d_1−1} (only when d_1 ≥ 2), b, Φ_1 = c[p_1, i_2), Φ_2 = c[i_2, i_3), Φ_3 = c[i_3, i_4), …

with |Φ_1| = d_2 p_1 − 1 and |Φ_n| = d_{n+1} p_n for n ≥ 2. Φ_n has a copy at distance p_n, and every copy of Φ_n is at a distance that is a multiple of p_n.

This is Berstel and Savelli's formula (a, a^{d_1−1}, b, a^{d_1} s̃_1^{d_2−1}, s̃_2^{d_3}, …) as their slides give it. The phrase lengths agree (checked, V1); the content s̃_n^{d_{n+1}} of the slides is not re-derived here beyond Φ_n being a power of a conjugate of s_n. Mohammad-Noori, Ghareghani and Sharifani recover it "from a point on" (Remark 3). The proof here is self-contained.

*Proof.* c begins a^{d_1} b a^{d_1}. The first a and the b at position d_1 are fresh. When d_1 ≥ 2, the phrase at 1 can copy only from position 0, and c[1..] = a^{d_1−1}b… shares exactly d_1 − 1 letters with c[0..] = a^{d_1}b…. Now let Φ_n start at x and set e = i_{n+1}. Here x = p_1 for n = 1, and x = i_n for n ≥ 2 (by induction on the phrases). Let r = x − p_n, so r = 0 for n = 1 and r = p_{n−1} − 2 ≥ 0 for n ≥ 2, since p_{n−1} ≥ p_1 ≥ 2.

- *A copy of length e − x exists.* By Lemma A, c[0, e) has period p_n, so c[r, r + e − x) = c[x, e).
- *No copy of length e − x + 1 exists.* Suppose c[x, e] occurs at some x′ < x. If e − x ≥ p_n, Lemma B applied to c[x′, x′ + e − x) ⊂ c[0, e) gives x′ ≡ x (mod p_n). So x′ + e − x ≡ e lies in [p_n, e), where the period gives c[x′ + e − x] = c[e − p_n] ≠ c[e], by Lemma A. Otherwise e − x < p_n, which happens only for n = 1 and d_2 = 1, where c[x, e] = a^{d_1}·c[e]. Lemma A gives c[e] ≠ c[e − p_1] = c[d_1] = b, so c[x, e] = a^{d_1+1}, and that word does not occur in c[0, e) = a^{d_1} b a^{d_1}.

The distance statement is Lemma B again, because |Φ_n| ≥ p_n whenever Φ_n has length ≥ 2 and a copy at a smaller distance would have to sit inside c[0, e). ∎

*Correction (second reading).* "|Φ_n| ≥ p_n whenever Φ_n has length ≥ 2" fails for n = 1, d_2 = 1, d_1 ≥ 2, where Φ_1 = a^{d_1} has length p_1 − 1. The distance statement still holds there: c[0, p_1) = a^{d_1}b, so a^{d_1} starts before p_1 only at 0, at distance p_1. (For d_1 = d_2 = 1, Φ_1 = a and c[1] = b, so again the only copy is at distance p_1 = 2.) Likewise "a power of a conjugate of s_n" in the statement holds for n ≥ 2 only. Since c[0, i_2) has period p_1 and begins with s_1, Φ_1 = s_1^{d_2−1}a^{d_1}, which is the slides' a^{d_1} s̃_1^{d_2−1} and has length d_2 p_1 − 1, not a multiple of p_1.

## Theorem 2: the forced phrases (independently-proved; checked)

The forced phrases of c are exactly:
- a^{d_1−1}, when d_1 ≥ 3 (least copy distance 1);
- Φ_1, when d_2 ≥ 2 (least copy distance p_1);
- Φ_n for n ≥ 2, when d_{n+1} ≥ 2 (least copy distance p_n, e_f = d_{n+1} + 1).

*Proof.* A non-overlapping copy of a phrase starting at x lies in c[0, x). For n ≥ 2, x = p_n + p_{n−1} − 2 < 2p_n ≤ d_{n+1}p_n when d_{n+1} ≥ 2. For n = 1, x = p_1 < 2p_1 − 1 ≤ |Φ_1| when d_2 ≥ 2. For a^{d_1−1}, c[0, 1) = a. These phrases are therefore forced. When d_{n+1} = 1, the copy of Φ_n at distance p_n ends exactly at x, so it is non-overlapping. a^{d_1−1} with d_1 = 2 is a single letter. ∎

**Corollary (which characteristic words have none).** c has no forced phrase iff d_1 ≤ 2 and d_n = 1 for every n ≥ 2. Up to exchanging the letters, these are the Fibonacci word, directive (1, 1, 1, …) with slope [0; 2, 1, 1, …] = 1/φ², and the word with directive (2, 1, 1, …) and slope [0; 3, 1, 1, …] = 1/(2 + φ), which begins aabaaabaab. c has infinitely many forced phrases iff d_n ≥ 2 infinitely often. So the cubes of the Fibonacci word that law.copy-and-factor-complexity noticed are never forced because the Fibonacci directive sequence is constantly 1: every s-phrase Φ_n is exactly one period s̃_n long. Any partial quotient ≥ 2 after the first, and a first one ≥ 4 (d_1 ≥ 3), produces a forced phrase.

## Theorem 3: the factorisation without overlap; T5 is attained (independently-proved; checked)

The s-factorisation with non-overlapping copies of c is obtained from Theorem 1 by replacing each forced phrase f of least copy distance p by pieces of lengths p, 2p, 4p, …, with the last piece truncated to end exactly where f ends. Every other phrase is unchanged. Consequently, on the prefix of length i_{N+1} (N ≥ 1),

  z_s = N + 2 + [d_1 ≥ 2],
  z_s^no − z_s = [d_1 ≥ 3]·(⌈log2 d_1⌉ − 1) + Σ_{n=2}^{N+1} (⌈log2(d_n + 1)⌉ − 1),

and z_s^no = z_s + Σ_{forced f}(⌈log2 e_f⌉ − 1). This is the middle inequality of T5 with equality. For Φ_1, e_f = d_2 + 1 − 1/p_1, and ⌈log2 e_f⌉ = ⌈log2(d_2 + 1)⌉.

*Proof.* By induction, every boundary of Theorem 1 is a boundary of the non-overlapping factorisation. For a phrase that is not forced, the phrase is itself a non-overlapping copy. No non-overlapping copy is longer than the longest overlapping one, so the greedy piece is the phrase. For a^{d_1−1}, from position x < d_1 the available source is a^x, and the a-block ends at the fresh b. So the pieces are 1, 2, 4, …, truncated at d_1.

For a forced Φ_n with start x_0, end e and p = p_n, take x = x_0 + (2^j − 1)p < e. The candidate copy from r = x_0 − p has length min(2^j p, e − x). It is non-overlapping because r + 2^j p = x, and its content is correct by Lemma A. It is longest for two reasons. First, any non-overlapping copy of length ≥ p lies in c[0, x) ⊂ c[0, e), so by Lemma B it starts at a position congruent to x mod p. Such a position is ≥ 0, so it is ≥ r, because r < p. Its length is therefore ≤ x − r = 2^j p. Second, no copy crosses e, by the second bullet of the proof of Theorem 1, applied from x. That argument needs e − x ≥ p, which holds for n ≥ 2 since e − x = (d_{n+1} − 2^j + 1)p ≥ p. For n = 1 the only shorter remainder is p_1 − 1, where c[x, e] = a^{d_1+1} again. The pieces are therefore p, 2p, 4p, …. Their number is the least m with (2^m − 1)p ≥ |f|, which is ⌈log2 e_f⌉. ∎

The formula reproduces every factorisation computed (`sfc.out`, V3). For example, directive (2, 3, 1, 4, 2, 1, 1, …) has s-phrase lengths 1, 1, 1, 8, 10, 52, 124, 137, …, with forced phrases 8, 52 and 124. Its non-overlapping phrases are 1, 1, 1, 3, 5, 10, 13, 26, 13, 62, 62, 137, …, so 4 = 1 + 2 + 1 more phrases.

## Observation 5: shifts have forced phrases (computational-evidence)

A shift T^k c is again Sturmian, with the same slope and another intercept, so its prefix is no longer a palindromic central word. Forced phrases then appear even at slope 1/φ² (`shifts.out`):

- **Fibonacci slope.** Among T^k f, 0 ≤ k < 2000, on prefixes of length 60 000, only k = 0 (f itself) and k = 1 have no forced phrase (first reading; extended below by the second reading to k < 20 000). The others have between 4 and 13. The last forced phrase of every shift found ends by position 27 059 (the latest at k = 1596). Example: T^2 f = aababaabaab… has s-phrase lengths 1, 1, 1, 3, 6, 10, 29, 34, 55, 89, …, where 3, 6, 10 and 29 are forced (least distances 2, 3, 5, 21). From 34 on the phrases are unforced Fibonacci-length phrases.
- **Other slopes.** For directives (2, 2, …), (1, 2, 2, …) and (2, 1, 3, 1, 2, 2, …), every shift k < 2000 has a forced phrase on the prefix of length 5000. The difference z_s^no − z_s ranges over 1-8.

## Conjecture 6

Every Sturmian word of slope 1/φ² (directive constantly 1) has only finitely many forced s-phrases. Among the shifts T^k f, only f and T f have none. In general, a Sturmian word has infinitely many forced phrases iff its directive sequence has d_n ≥ 2 infinitely often. Evidence: Observation 5 only; unknown in general.

**Observation 7 (second reading; computational-evidence).** An independent suffix-automaton computation (`sam.c`, `w3.py`, `w3.out` in the second-reading directory) extends Observation 5:

- **Fibonacci shifts T^k f, 0 ≤ k < 20 000, prefix length 400 000.** Only k = 0 and k = 1 have no forced phrase. The others have between 4 and 17. For every k ≥ 1 the last forced phrase ends by (φ^6 − 1)(k + 1) + 1 ≈ 16.94(k + 1) + 1. The only k exceeding (φ^6 − 1)(k + 1) is k = 2, whose last forced phrase ends at 51. The bound is approached along k = F − 1 for the Fibonacci numbers F = 3, 5, 8, …, 17 711: the last forced phrase then ends exactly at F^{(+6)} − F − 1, where F^{(+6)} is the Fibonacci number six places later (19 cases, all equal). In the two shifts whose forced phrases are listed in `w3.out`, every least copy distance is a Fibonacci number. T^{17 709} f has 12 forced phrases with distances 3, 8, 21, …, 6765 (every second Fibonacci number), then 10 946, 17 711 and 75 025.
- **Other eventually-1 directives.** (1, 1, 2, 1, 1, …), (3, 1, 1, …) and (1, 2, 2, 1, 1, …): every shift k < 2000 has a forced phrase, and none of the 6000 counts grows between prefix lengths 100 000 and 400 000. The last forced phrase ends by 29 499.
- **Directives with d_n ≥ 2 infinitely often.** (2, 2, 2, …), (1, 2, 1, 2, …) and (1, 1, 1, 2, 1, 1, 1, 2, …): the count grows between the two prefix lengths for all 6000 shifts.

All of this is consistent with Conjecture 6, and it suggests a sharper form for the Fibonacci slope: every forced phrase of T^k f ends by (φ^6 − 1)(k + 1) + 1. A finite prefix cannot show that no forced phrase occurs later, so this is evidence only. Standing of Conjecture 6: conjecture.

## Reading

Forced phrases, the purely periodic part of copy complexity, are governed in characteristic words by one parameter per level, the partial quotient d_{n+1}. A level with d_{n+1} ≥ 2 is exactly one whose phrase lies, with its copy, in a prefix run of exponent > 2. The charge of T5 is then paid exactly, with no slack: ⌈log2(d + 1)⌉ − 1 phrases per level. In this family the gap between the overlapping and non-overlapping copy measures is therefore Σ log2 of the partial quotients. Prefixes of length about the q-th denominator have z_s ≈ number of levels. The Fibonacci word, often used as the extreme example of repetitive structure, sits at the one point (twice, counting d_1 = 2) where the gap vanishes. It does so only at intercept 0.

## Second reading (2026-12-08)

A different participant re-derived every proof above from the definitions, without reading the first reading's code, and recomputed the theorems with an independent method.

- **Agreed:** F1, F2, F4, Lemma A (including the break at i_{n+1}: the index i_{n+1} − p_n ≥ 0 lies in the periodic part), Lemma B, Theorem 1 (both bullets, including the n = 1, d_2 = 1 case), Theorem 2, the corollary (slopes 1/φ² and 1/(2 + φ), and the prefix aabaaabaab), and Theorem 3. In Theorem 3, Lemma B needs the phrase's first p letters to lie in c[0, e) as well as the copy. This holds because e − x ≥ p in every non-truncated case, and the truncated n = 1 case is handled separately in the proof. The z-count formula and the worked example (2, 3, 1, 4, 2, 1, 1, …) were recomputed by hand.
- **Corrected:** the description of Φ_1 (see the correction after Theorem 1). It is s_1^{d_2−1}a^{d_1}, not a power of a conjugate of s_1, and the justification of its copy distance needs the direct argument given there when d_2 = 1. Neither change affects Theorems 1-3 as stated for phrase lengths, forced sets or counts.
- **Strengthened:** F3 is now proved in the record from the letter counts. The proofs therefore use acow only for the definitions of the standard sequence and the characteristic word. F4's use of acow Prop. 2.2.24 is also unnecessary, because F1 already makes each s_n a prefix of c = lim s_n.
- **Independent witness:** a suffix automaton of the whole prefix with first-end positions, reading each phrase by a monotone walk. It agreed with a quadratic brute force on 7678 binary words of length ≤ 14, with 0 failures. On every directive prefix (d_1, …, d_5) ∈ {1, …, 6}^5 with tails of 1s, 2s and 3s (23 328 words of length 100 000), it reproduced Theorem 1's phrases and least copy distances (every phrase, not only forced ones), Theorem 2's forced set, Theorem 3's refinement and both z-counts, with 0 failures and 161 139 forced phrases seen (`check.py`, `check.out`).
- **Not re-checked:** the locators into acow and the Berstel-Savelli slides were not re-read against the sources. After the strengthening above, no proof depends on them.

