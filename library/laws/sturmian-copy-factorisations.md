+++
id = "law.sturmian-copy-factorisations"
kind = "law"
notation = "Binary alphabet {a, b}. Standard sequence s_{-1} = b, s_0 = a, s_n = s_{n-1}^{d_n} s_{n-2} with d_n >= 1 (acow's convention with d_1 >= 1; d_1 = 0 is the same word with a and b exchanged); c = lim s_n the characteristic word; p_n = |s_n|; i_n = p_n + p_{n-1} - 2 (n >= 1), so i_1 = d_1 and i_{n+1} = i_n + d_{n+1} p_n. c[x, y) is the factor at positions x..y-1. s-factorisation (Crochemore or c-factorisation), with and without copy overlap, z_s, z_s^no, forced phrase, least copy distance and e_f = (|f| + d_f)/d_f as in law.copy-and-factor-complexity. T is the shift."
standing = "independently-proved (Theorems 1-3 and Corollary 4, arguments below; since the second reading F3, primitivity of standard words, is also proved here, so the proofs use acow only for the definitions); literature-stated (Theorem 1 is Berstel-Savelli 2006 Theorem 1 as given on the authors' slides, and Mohammad-Noori, Ghareghani, Sharifani arXiv:1011.5971v1 Remark 3); computational-evidence (Theorems 1-3 on 31 250 directive prefixes, Observation 5 on shifts, research/word-structures/sturmian-forced-copy-phrases/); conjecture (Conjecture 6, sharpened by the second reading); independently-proved (Theorem 10, formerly Conjecture 9: for every k >= 2 the last forced phrase of T^k f ends exactly at F_{M+1} - 2 - k; research/word-structures/fibonacci-shift-exactness/, proved here for k >= 7 and k = 2..6 by the exact computation of Theorem 8's check, not yet second-read); independently-proved (Theorem 8: every shift T^k f of the Fibonacci word synchronises with f, so has finitely many forced phrases, all ending by (phi^6-1)(k+1)+1; research/word-structures/fibonacci-shift-forced-phrases/, exact for k < 20 000 by computation); second-read 2026-12-08 (research/word-structures/sturmian-forced-copy-second-reading/: F1-F4, Lemmas A-B, Theorems 1-3 and the corollary re-derived by a different participant and agreed, with two corrections to the description of Phi_1 and a re-proof of F3; independent suffix-automaton witness on 23 328 directive prefixes, 0 failures)"
statement = "The s-factorisation of a characteristic Sturmian word is a, a^{d_1-1} (when d_1 >= 2), b, then Phi_1 = c[p_1, i_2) and Phi_n = c[i_n, i_{n+1}) for n >= 2, the phrase Phi_n (n >= 2) being a power of a conjugate of s_n and Phi_1 being s_1^{d_2-1} a^{d_1}, each with least copy distance p_n and lying with its copy in the prefix run c[0, i_{n+1}) of period p_n. The forced phrases are exactly a^{d_1-1} when d_1 >= 3 and Phi_n when d_{n+1} >= 2. The factorisation without overlap replaces each forced phrase of least copy distance p by pieces p, 2p, 4p, ..., truncated, so z_s^no - z_s equals the periodicity charge of law.copy-and-factor-complexity T5 exactly: on the prefix of length i_{N+1}, z_s = N + 2 + [d_1 >= 2] and z_s^no - z_s = [d_1 >= 3]·(ceil(log2 d_1) - 1) + sum_{n=2}^{N+1} (ceil(log2(d_n + 1)) - 1). Only the directive sequences (1,1,1,...) and (2,1,1,...) give no forced phrase. Shifts of characteristic words do have forced phrases: of the Fibonacci shifts T^k c, k < 20 000, only k = 0 and k = 1 have none, and every forced phrase of T^k c (k >= 1) observed ends by (phi^6 - 1)(k + 1) + 1, with an exact pattern at k = F - 1 for Fibonacci numbers F. Theorem 8 proves this for every k: with B(m) = F_m - 2 and M the least m >= 7 with F_{m-4} >= k + 2, the s-factorisation of T^k f has a phrase starting in some window [k + F_{m-1}, B(m)] (coordinates of f) with m <= M, that phrase ends at B(m + 1), and every later phrase is f[B(n), B(n + 1)), unforced; so every forced phrase of T^k f ends by F_{M+1} - 2 - k < (phi^6 - 1)(k + 1) + 1 (k >= 1). Theorem 10 (formerly Conjecture 9): that end is attained exactly for every k >= 2. With A(m) = F_{m-1} + F_{m-4} - 2, T^k f has phrases [A(M-2), A(M-1)) and [A(M-1), A(M)) and the forced phrase [A(M), B(M+1)), and no phrase starts in a window below level M; so every T^k f with k >= 2 has a forced phrase, its last one ends at F_{M+1} - 2 - k = F_{t+5} - k - 2 with F_t the least Fibonacci number >= k + 2, and along k = F_s - 1 this is F_{s+6} - F_s - 1."
hypotheses = ["characteristic (standard) Sturmian words for Theorems 1-3 and Corollary 4; every d_n >= 1", "Theorem 8 and Theorem 10 (formerly Conjecture 9) concern the shifts T^k f of the Fibonacci word (directive constantly 1), k >= 0", "Observation 5 and Conjecture 6 concern finite prefixes of shifts T^k c only, a countable family of Sturmian words of each slope", "factorisations exactly as defined in law.copy-and-factor-complexity (appcw manuscript pp. 410-411)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 410-411; ch. 8, sec. 8.3.2; the s-factorisation with and without copy overlap (through law.copy-and-factor-complexity)",
  "acow; acow-ms; manuscript pp. 56-58; ch. 2, sec. 2.2.1; Proposition 2.2.3, standard words are primitive (through construction.standard-sturmian-words)",
  "acow; acow-ms; manuscript pp. 64-70; ch. 2, sec. 2.2.2; the standard sequence s_n = s_{n-1}^{d_n} s_{n-2} and Proposition 2.2.24, s_n is a prefix of the characteristic word (through construction.standard-sturmian-words)",
  "literature; J. Berstel and A. Savelli, slides 'Crochemore factorization of infinite words' for the MFCS 2006 paper (LNCS 4162, pp. 157-166, not read), https://lonati.di.unimi.it/miurvarese06/talks/savelli.pdf, sha256 ddc64adfe258177607849841b1394e062be4c1d0dcc3d1e3d2332e18efdad244; slide 'Sturmian words': c(s) = (a, a^{d_1-1}, b, a^{d_1} s~_1^{d_2-1}, s~_2^{d_3}, s~_3^{d_4}, ...)",
  "literature; M. Mohammad-Noori, N. Ghareghani, P. Sharifani, 'On z-factorization and c-factorization of standard episturmian words', arXiv:1011.5971v1, sha256 8e33e52173b20eefbcb8f37e95cfb3928b7be3d44c3792154b9aa9480a18611e; Remark 1 (c-factorisation of standard episturmian words, stated by modification of the proof of Theorem 6) and Remark 3 (the standard Sturmian case, 'from a point on')",
]
dependencies = ["library/laws/copy-and-factor-complexity.md", "library/constructions/standard-sturmian-words.md", "library/laws/sturmian-characterisations.md", "library/laws/fine-wilf.md (Theorem 8, Lemmas P and P')"]
evidence = ["research/word-structures/sturmian-forced-copy-phrases/LOG.md", "research/word-structures/sturmian-forced-copy-phrases/sfc.py", "research/word-structures/sturmian-forced-copy-phrases/sfc.out", "research/word-structures/sturmian-forced-copy-phrases/shifts.py", "research/word-structures/sturmian-forced-copy-phrases/shifts.out", "research/word-structures/sturmian-forced-copy-phrases/findings.tsv", "research/word-structures/sturmian-forced-copy-second-reading/LOG.md", "research/word-structures/sturmian-forced-copy-second-reading/sam.c", "research/word-structures/sturmian-forced-copy-second-reading/check.py", "research/word-structures/sturmian-forced-copy-second-reading/check.out", "research/word-structures/sturmian-forced-copy-second-reading/w3.py", "research/word-structures/sturmian-forced-copy-second-reading/w3.out", "research/word-structures/sturmian-forced-copy-second-reading/findings.tsv", "research/word-structures/fibonacci-shift-forced-phrases/LOG.md", "research/word-structures/fibonacci-shift-forced-phrases/check.py", "research/word-structures/fibonacci-shift-forced-phrases/check.out", "research/word-structures/fibonacci-shift-forced-phrases/findings.tsv", "research/word-structures/fibonacci-shift-exactness/LOG.md", "research/word-structures/fibonacci-shift-exactness/check.py", "research/word-structures/fibonacci-shift-exactness/check.out", "research/word-structures/fibonacci-shift-exactness/findings.tsv"]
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

All of this is consistent with Conjecture 6, and it suggests a sharper form for the Fibonacci slope: every forced phrase of T^k f ends by (φ^6 − 1)(k + 1) + 1. A finite prefix cannot show that no forced phrase occurs later, so this is evidence only. Standing of Conjecture 6: conjecture. *Update (2026-12-08, Theorem 8 below):* the sharpened form is proved for every shift T^k f, and so is finiteness for each of them. Conjecture 6 itself, for every intercept and every slope, remains a conjecture.

## Theorem 8: the Fibonacci shifts synchronise (independently-proved; checked)

This section proves the Fibonacci-slope half of Conjecture 6 for every shift T^k f, together with the sharpened bound of Observation 7. Notation for this section: F_1 = F_2 = 1, F_{m+1} = F_m + F_{m−1}; f is the characteristic word with directive (1, 1, 1, …), so p_n = F_{n+2}; B(m) = F_m − 2. Positions of u = T^k f are written in the coordinates of f: the letter u[x] sits at X = x + k. The s-phrase of u at X is therefore the longest f[X, X + L) that occurs in f at a start in [k, X), and it is forced when no such occurrence ends by X. For m ≥ 6 the *window* of level m is W_m = [k + F_{m−1}, B(m)].

**Theorem 8.** Let k ≥ 0 and let M be the least m ≥ 7 with F_{m−4} ≥ k + 2. Some phrase of T^k f starts in a window W_m with m ≤ M. For the least such m, that phrase ends at B(m + 1), and every later phrase is f[B(n), B(n + 1)) for some n > m: it has length F_{n−1}, least copy distance F_{n−1}, and is not forced. Hence T^k f has finitely many forced phrases, each ending, in the coordinates of T^k f, by F_{M+1} − 2 − k. For k ≥ 1 this is less than (φ^6 − 1)(k + 1) + 1.

So the shifts of f do not merely have finitely many forced phrases. After a finite prefix their factorisation *is* the factorisation of f, shifted by k. Forced phrases can only occur before that point.

**Facts about f used.** Each is the general fact of this record read at d_n ≡ 1.
- (A) For i ≥ 3, f[0, B(i + 2)) has period F_i, and f[B(i + 2)] ≠ f[B(i + 2) − F_i]. This is Lemma A with p_n = F_{n+2} and i_{n+1} = B(n + 4).
- (T1) For m ≥ 5, the s-phrase of f at B(m) is f[B(m), B(m + 1)). So f[B(m), B(m + 1)] has no occurrence in f starting before B(m). This is Theorem 1, where Φ_n = c[i_n, i_{n+1}) = f[B(n + 3), B(n + 4)) for n ≥ 2.
- (Alt) f[F_i − 1] ≠ f[F_{i+1} − 1] for i ≥ 2. *Proof.* f[0, F_i) = s_{i−2}, and s_{n+1} = s_n s_{n−1}, so the last letter of s_{n+1} is that of s_{n−1}. The last letters of s_0 = a and s_1 = ab differ.
- (Pr) f[0, F_i) is primitive (F3).

**Lemma P′ (least periods of prefixes).** For i ≥ 3 and B(i + 1) < N ≤ B(i + 2), the least period of f[0, N) is F_i.

*Proof.* F_i is a period by (A). Suppose g < F_i is another. The word f[0, F_{i+1} − 1) lies in f[0, N), because N ≥ B(i + 1) + 1.
- If g ≤ F_{i−1}, then g + F_i − 1 ≤ F_{i+1} − 1, so by Fine and Wilf ([law.fine-wilf](fine-wilf.md)) h = gcd(g, F_i) is a period of f[0, F_{i+1} − 1). Since h divides F_i and h < F_i, the prefix f[0, F_i) would be a proper power, against (Pr).
- If F_{i−1} < g < F_i, put d = F_i − g, so 0 < d < F_{i−2}. For 0 ≤ x < N − F_i the two periods give f[x + d] = f[x + d + g] = f[x + F_i] = f[x]. So f[0, N − g) has period d. Now N − g ≥ F_{i+1} − 1 − (F_i − 1) = F_{i−1}, so f[0, F_{i−1}) has a period d < F_{i−2}. For i ≥ 5, F_{i−1} lies in (B(i − 1), B(i)], so by induction (Lemma P′ at i − 2) its least period is F_{i−2}. That is a contradiction.

The cases i = 3 and 4 (N ≤ 6) are checked directly: ab, aba have least period 2, and abaa, abaab, abaaba have least period 3. ∎

**Lemma P (prefix recurrences).** For n ≥ 4, the prefix w = f[0, F_n − 1) occurs at a position q with 0 < q < F_{n+1} only for q = F_n.

*Proof.* w occurs at F_n by (A) at i = n, because 2F_n − 1 ≤ B(n + 2). Suppose w occurs at some q ≠ F_n in (0, F_{n+1}).
- *Case q < F_n.* Then f[0, N) has period q, where N = q + F_n − 1 ∈ [F_n, 2F_n − 2]. If N > B(n + 1), then N ≤ B(n + 2), so by Lemma P′ the least period of f[0, N) is F_n > q, which is impossible. Otherwise N ∈ (B(n), B(n + 1)], and the least period is F_{n−1}. Since N ≥ q + F_{n−1}, Fine and Wilf make gcd(q, F_{n−1}) a period. So F_{n−1} divides q, and q < F_n < 2F_{n−1} gives q = F_{n−1}. But then N = F_{n+1} − 1 > B(n + 1), which is a contradiction.
- *Case F_n < q < F_{n+1}.* w occurs at F_n and at F_n + e with 0 < e < F_{n−1} < |w|, so w has period e. But |w| = F_n − 1 ∈ (B(n), B(n + 1)], so by Lemma P′ its least period is F_{n−1} > e, which is a contradiction. ∎

**Lemma C (cap).** For m ≥ 5, a phrase of u that starts at X ≤ B(m) ends at or before B(m + 1).

*Proof.* Suppose it ends after B(m + 1). Then f[X, B(m + 1)] occurs at some s ∈ [k, X). Its suffix f[B(m), B(m + 1)] then occurs at s + B(m) − X < B(m), against (T1). ∎

**Lemma D (window).** For m ≥ 5, a phrase of u that starts at X ∈ W_m ends exactly at B(m + 1).

*Proof.* By (A) at i = m − 1, f[0, B(m + 1)) has period F_{m−1}. So f[X, B(m + 1)) also occurs at X − F_{m−1}, which is ≥ k because X ∈ W_m, and < X. Hence the phrase reaches B(m + 1), and by Lemma C it goes no further. ∎

**Lemma E (propagation).** If a phrase of u ends at B(m + 1) with m ≥ 5 and k ≤ F_{m−1} − 2, then every later phrase is f[B(n), B(n + 1)) for some n ≥ m + 1, and none of them is forced.

*Proof.* The condition says B(m + 1) ∈ W_{m+1}. Lemma D gives the phrase f[B(m + 1), B(m + 2)), and the condition persists, because F_{n−1} grows with n. That phrase has the copy f[B(n − 2), B(n)), at distance F_{n−1} by (A). This copy starts at B(n − 2) = F_{n−2} − 2 ≥ F_{m−1} − 2 ≥ k, so it is a copy inside u that ends at the phrase's start, and the phrase is not forced. Its least copy distance in u is F_{n−1}: f's least copy distance is F_{n−1} (Theorem 1), u's sources are a subset of f's, and they include this one. ∎

**Lemma F (a run through F_{m−1}).** Let m ≥ 5 and 0 ≤ j < B(m − 1). Then f[F_{m−2} + j, F_{m−2} + B(m − 1)) = f[F_{m−1} + j, F_{m−1} + B(m − 1)). So a phrase of u that starts at F_{m−1} + j with F_{m−2} + j ≥ k ends at or after F_{m−1} + B(m − 1) = F_m + F_{m−3} − 2.

*Proof.* For 0 ≤ t < B(m − 1), (A) at i = m − 2 and at i = m − 1 gives f[F_{m−2} + t] = f[t] = f[F_{m−1} + t]. ∎

**Main step.** Let m ≥ 6 with F_{m−3} ≥ k + 2. Then some phrase of u starts in W_m or in W_{m+1}.

*Proof.* W_m is not empty, since F_{m−2} ≥ F_{m−3} + 1 ≥ k + 3. Suppose no phrase starts in W_m. Let Y be the start of the phrase containing position B(m), so Y ≤ B(m) and Y < k + F_{m−1}. If Y ≤ B(m − 1), Lemma C at m − 1 ends that phrase by B(m), so it does not contain B(m). Hence Y = F_{m−1} + j with −1 ≤ j ≤ k − 1.
- *j = −1.* The phrase covers B(m), so its length is at least B(m) − Y + 1 = F_{m−2}, and f[Y, Y + F_{m−2}) occurs at some s ∈ [k, Y). By (A) at i = m − 1, that word is f[F_{m−1} − 1]·w with w = f[0, F_{m−2} − 1). So w occurs at q = s + 1 ∈ (0, F_{m−1}). Lemma P at n = m − 2 forces q = F_{m−2}, and then f[F_{m−2} − 1] = f[F_{m−1} − 1], against (Alt).
- *0 ≤ j ≤ k − 1.* Here j < B(m − 1) and F_{m−2} + j ≥ k. By Lemma F the phrase ends at some E ≥ F_m + F_{m−3} − 2 ≥ k + F_m, and E ≤ B(m + 1) by Lemma C. So the next phrase starts at E ∈ W_{m+1}. ∎

*Proof of Theorem 8.* M ≥ 7, so the main step applies at m = M − 1 and gives a phrase start in some window W_{m′} with m′ ≤ M. Take the least such m′. By Lemma D its phrase ends at B(m′ + 1). Because W_{m′} is not empty, k ≤ F_{m′−2} − 2 ≤ F_{m′−1} − 2, so Lemma E applies and the conclusion follows. Every forced phrase ends by B(m′ + 1) ≤ B(M + 1), which is F_{M+1} − 2 − k in the coordinates of u.

For the bound, k ≥ 1 gives M ≥ 8, and by minimality F_{M−5} ≤ k + 1. Binet's formula gives F_{n+6} = φ^6 F_n + 8ψ^n with ψ = −1/φ. So F_{M+1} − 2 − k ≤ φ^6(k + 1) + 8|ψ|^3 − 2 − k = (φ^6 − 1)(k + 1) − 1 + 8|ψ|^3, and 8|ψ|^3 ≈ 1.889 < 2. ∎

**Check** (`research/word-structures/fibonacci-shift-forced-phrases/`, `check.py`, `check.out`):
- (A), Lemma P′ (every N, i = 3-15), Lemma P (n = 4-21) and (Alt) (i = 2-27) hold, with 0 failures.
- The suffix-automaton factoriser of the second reading agrees with a quadratic brute force on T^k f, k < 300, with 0 mismatches.
- For every k < 2000, the full factorisation has its first window phrase at level exactly M (k ≥ 2), ending at B(M + 1), followed only by unforced phrases f[B(n), B(n + 1)).
- For every k < 20 000, the last forced phrase ends exactly at F_{M+1} − 2 − k (k ≥ 2), and only k = 0 and 1 have no forced phrase.

Theorem 8 rules out forced phrases beyond the computed prefix of 400 000. So these finite statements are exact for k < 20 000, not only observations on a prefix. They also supersede the "evidence only" reading of Observation 7 for that range.

**Conjecture 9 (exactness; computational-evidence).** For every k ≥ 2, the first window is reached exactly at level M, and the phrase reaching it is forced, so the last forced phrase of T^k f ends exactly at F_{M+1} − 2 − k. Equivalently, with F = F_t the least Fibonacci number ≥ k + 2, it ends at F_{t+5} − k − 2. In particular every T^k f with k ≥ 2 would have a forced phrase, the bound F_{M+1} − 2 − k of Theorem 8 would be attained for every k ≥ 2, and along k = F_s − 1 it equals F_{s+6} − F_s − 1, which approaches (φ^6 − 1)(k + 1) (Observation 7). This is established for k < 20 000 by the check above and is open in general. In the worked examples k = 7 and k = 12 (LOG.md), the phrases on the levels just before M start, in the coordinates of f, at F_{m−1} + F_{m−4} − 2 and copy at distance F_{m−3}, inside the runs of Lemma F. A proof of that chain, with an upper bound on its phrase lengths, would settle Conjecture 9.

**Beyond the shifts.** Theorem 8 covers the countable family T^k f, not every Sturmian word of slope 1/φ². Two words of this slope that are not shifts of f behave differently on the prefix of length 300 000 (`check.out`, P5). a·f has one forced phrase, at position 3, of length 4. b·f has none, so "only f and T f have none" holds among the shifts but not among all words of the slope. For general intercepts, and for other slopes, Conjecture 6 is still open.

*Update (2026-12-08):* Conjecture 9 is proved below as Theorem 10, for every k ≥ 2. The text above is kept as it was frozen.

## Theorem 10: the last forced phrase is exact (independently-proved; checked)

Notation as in Theorem 8, and in addition A(m) = F_{m−1} + F_{m−4} − 2 (m ≥ 7), w_n = f[B(n), B(n + 1)] (the phrase of f at B(n) with one more letter, length F_{n−1} + 1), P′_j = f[0, F_j − 1), and pair_i = f[B(i), F_i), the two letters just before F_i. The points A(m) are a second chain of phrase boundaries, one level below the B-chain; Observation 7's worked examples were already landing on them (24 = A(9), 40 = A(10), 66 = A(11), 108 = A(12)).

**Theorem 10.** Let k ≥ 2 and M be as in Theorem 8. The s-factorisation of T^k f has the phrases [A(M − 2), A(M − 1)) and [A(M − 1), A(M)) and the forced phrase [A(M), B(M + 1)) (coordinates of f), and no phrase starts in a window W_m with m < M. Hence the first window is reached exactly at level M, the phrase reaching it is forced, and the last forced phrase of T^k f ends exactly at F_{M+1} − 2 − k. This is Conjecture 9.

The proof below covers k ≥ 7 (so M ≥ 11). For 2 ≤ k ≤ 6 the statement is the exact computation of Theorem 8's check (k < 20 000), and this investigation's check confirms every clause for 2 ≤ k < 5000.

**(Pairs).** For i ≥ 3, pair_i = ab when i is odd and ba when i is even. *Proof.* pair_3 = f[0, 2) = ab and pair_4 = f[1, 3) = ba. For i ≥ 5, f[0, F_i) = f[0, F_{i−1}) f[0, F_{i−2}) and F_{i−2} ≥ 2, so pair_i = pair_{i−2}. ∎ So pair_i ≠ pair_{i±1}.

**(Decomposition).** For n ≥ 5, w_n = pair_n · P′_{n−1}. *Proof.* f[B(n), F_n) = pair_n. f[0, B(n + 2)) has period F_n by (A), and F_n + F_{n−1} − 1 ≤ B(n + 2), so f[F_n, B(n + 1)] = f[F_n, F_n + F_{n−1} − 1) = P′_{n−1}. ∎

**Lemma R (where w_n recurs).** For n ≥ 5, the occurrences of w_n starting below B(n + 2) + F_n are exactly B(n) and B(n + 2).

*Proof.* None starts before B(n), by (T1). Let w_n occur at t with B(n) < t < B(n + 2) + F_n. By the decomposition, P′_{n−1} occurs at q = t + 2 ∈ (F_n, F_{n+2} + F_n) and f[q − 2, q) = pair_n. Lemma P at n − 1 ≥ 4 says P′_{n−1} occurs in (0, F_n) only at F_{n−1}. Each range of q is moved into (0, F_n) or [0, F_n) by a period from (A); in each case the moved window ends below the end of the periodic prefix, which is checked by the index bound given.
- q ∈ (F_n, F_{n+1}): period F_n on f[0, B(n + 2)), with q + F_{n−1} − 1 < F_{n+1} + F_{n−1} ≤ B(n + 2). Then P′_{n−1} occurs at q − F_n ∈ (0, F_{n−1}), which is impossible.
- q = F_{n+1}: then f[q − 2, q) = pair_{n+1} ≠ pair_n.
- q ∈ (F_{n+1}, F_{n+2}): period F_{n+1} on f[0, B(n + 3)), with q + F_{n−1} − 1 < F_{n+2} + F_{n−1} ≤ B(n + 3). Then q − F_{n+1} ∈ (0, F_n), so q = F_{n+1} + F_{n−1}, and by the same period f[q − 2, q) = pair_{n−1} ≠ pair_n.
- q ∈ [F_{n+2}, F_{n+2} + F_n): period F_{n+2} on f[0, B(n + 4)), with q + F_{n−1} − 1 < F_{n+3} ≤ B(n + 4). Then q − F_{n+2} ∈ {0, F_{n−1}}. The second gives f[q − 2, q) = pair_{n−1} ≠ pair_n. The first gives t = B(n + 2). ∎

**Lemma S (cap at A(n)).** Let n ≥ 8, and let a phrase of u start at X with X ≤ B(n − 1) and X < k + F_{n−2}. Then it ends at or before A(n).

*Proof.* Two identities: A(n) − F_{n−4} = B(n − 1), and f[B(n − 1), A(n)] = w_{n−3}, because f[0, B(n)) has period F_{n−2} by (A), A(n) < B(n), and B(n − 3) + F_{n−2} = B(n − 1), B(n − 2) + F_{n−2} = A(n). Suppose the phrase ends after A(n). Then f[X, A(n)] occurs at some s ∈ [k, X). Its suffix w_{n−3} then occurs at t = s + B(n − 1) − X < B(n − 1). By Lemma R at n − 3 ≥ 5, whose range reaches B(n − 1) + F_{n−3}, t = B(n − 3), so s = X − F_{n−2} < k. That is a contradiction. ∎

**Lemma T (window J_n).** For n ≥ 8 put J_n = [max(F_{n−2}, k + F_{n−4}), min(B(n − 1), k + F_{n−2} − 1)]. A phrase of u that starts in J_n ends exactly at A(n).

*Proof.* Lemma F at m = n − 1 says that f[F_{m−2}, F_{m−1} + B(m − 1)) = f[F_{n−3}, A(n)) has period F_{n−4}. For X ∈ J_n, X − F_{n−4} ≥ F_{n−3} and X − F_{n−4} ≥ k, so f[X, A(n)) occurs at X − F_{n−4} ∈ [k, X) and the phrase reaches A(n). Lemma S stops it there. ∎

**Proof of Theorem 10 (k ≥ 7).** Put μ = M − 3 ≥ 8. By the choice of M, F_{μ−1} = F_{M−4} ≥ k + 2 and F_{μ−2} = F_{M−5} ≤ k + 1.

*Step 1: some phrase starts in J_{μ+1}.* Here J_{μ+1} = [max(F_{μ−1}, k + F_{μ−3}), min(B(μ), k + F_{μ−1} − 1)]. The window W_μ = [k + F_{μ−1}, B(μ)] is empty, because F_{μ−2} ≤ k + 1. Let Y be the start of the phrase containing B(μ) (B(μ) ≥ k + 1). By Lemma C at μ − 1, Y > B(μ − 1). Y = F_{μ−1} − 1 is excluded exactly as in the case j = −1 of Theorem 8's main step (Lemma P at μ − 2 and (Alt)). So F_{μ−1} ≤ Y ≤ B(μ) < k + F_{μ−1}. If Y ≥ k + F_{μ−3}, then Y ∈ J_{μ+1}. Otherwise Y = F_{μ−1} + j with 0 ≤ j < k − F_{μ−2}. Since the phrase contains B(μ), f[Y, B(μ)] occurs at some s ∈ [k, Y). Now j < k − F_{μ−2} ≤ B(μ − 3), and f[0, B(μ + 1)) has period F_{μ−1}, so f[Y, B(μ)] ends with f[B(μ − 3) + F_{μ−1}, B(μ)] = w_{μ−3}. Hence w_{μ−3} occurs at t = s + B(μ − 3) − j, with B(μ − 3) < t < B(μ − 1) + F_{μ−3} (the left inequality because s ≥ k > j). Lemma R at μ − 3 ≥ 5 gives t = B(μ − 1), so s = F_{μ−2} + j < k, a contradiction.

*Step 2: the chain.* By Lemma T at n = μ + 1 = M − 2, the phrase of Step 1 ends at A(M − 2). For n = M − 2 and n = M − 1, A(n) ∈ J_{n+1}: A(n) ≥ F_{n−1}; A(n) − F_{n−3} = F_{n−2} + F_{n−4} − 2 ≥ k because F_{n−2} ≥ F_{M−4} ≥ k + 2; A(n) ≤ B(n); and A(n) − F_{n−1} = F_{n−4} − 2 ≤ k − 1 because F_{n−4} ≤ F_{M−5} ≤ k + 1. So by Lemma T the phrases [A(M − 2), A(M − 1)) and [A(M − 1), A(M)) follow.

*Step 3: the forced phrase.* A(M) ∈ W_M, because A(M) − F_{M−1} = F_{M−4} − 2 ≥ k and A(M) ≤ B(M). By Lemma D the phrase at A(M) ends at B(M + 1). Its length is F_M − F_{M−4}, and A(M) − (F_M − F_{M−4}) = F_{M−4} − F_{M−3} − 2 < 0 ≤ k, so no source can end by A(M): the phrase is forced. By Theorem 8 no forced phrase ends later.

*No earlier window.* W_m is empty for m < M − 2 (it needs F_{m−2} ≥ k + 2). W_{M−2} = [k + F_{M−3}, B(M − 2)] lies inside (A(M − 2), A(M − 1)), because F_{M−6} − 2 < k and A(M − 1) = F_{M−2} + F_{M−5} − 2 > B(M − 2). W_{M−1} = [k + F_{M−2}, B(M − 1)] lies inside (A(M − 1), A(M)) in the same way. So neither contains a phrase start. ∎

So Theorem 8's bound is attained for every k ≥ 2, and Observation 7's exact pattern along k = F_s − 1 holds for every s ≥ 4: there F_{M−4} = F_{s+1}, so the last forced phrase ends at F_{s+6} − 2 − (F_s − 1) = F_{s+6} − F_s − 1. Together with Theorem 8's upper bound, φ^6 − 1 is therefore the exact limsup of (last forced end)/(k + 1) over the shifts.

Lemma R is the new ingredient. Theorem 8's handoff noted that Lemma P, which locates prefixes only, cannot bound the chain's phrases. Lemma R applies Lemma P to the prefix that w_n carries after its first two letters, and then uses the two letters before each candidate occurrence. That locates the non-prefix factor w_n.

**Check** (`research/word-structures/fibonacci-shift-exactness/check.py`, `check.out`, 0 failures): (Pairs) for i = 3-30; the decomposition for n = 5-28; Lemma R for n = 5-24; the identities and the run of Lemma T for n = 8-29; Lemma S in the stronger form its proof gives (the only occurrence of f[X, A(n)] before X is X − F_{n−2}) for n = 8-16 and every X ≤ B(n − 1); and on T^k f for every 2 ≤ k < 5000: Step 1's phrase lies in J_{M−2} and ends at A(M − 2) (k ≥ 7), the phrases at A(M − 2), A(M − 1) and A(M) are as stated, [A(M), B(M + 1)) is forced, no phrase starts in W_{M−2} or W_{M−1}, and the last forced phrase ends at B(M + 1).

## Reading

Forced phrases, the purely periodic part of copy complexity, are governed in characteristic words by one parameter per level, the partial quotient d_{n+1}. A level with d_{n+1} ≥ 2 is exactly one whose phrase lies, with its copy, in a prefix run of exponent > 2. The charge of T5 is then paid exactly, with no slack: ⌈log2(d + 1)⌉ − 1 phrases per level. In this family the gap between the overlapping and non-overlapping copy measures is therefore Σ log2 of the partial quotients. Prefixes of length about the q-th denominator have z_s ≈ number of levels. The Fibonacci word, often used as the extreme example of repetitive structure, sits at the one point (twice, counting d_1 = 2) where the gap vanishes. It does so only at intercept 0.

## Second reading (2026-12-08)

A different participant re-derived every proof above from the definitions, without reading the first reading's code, and recomputed the theorems with an independent method.

- **Agreed:** F1, F2, F4, Lemma A (including the break at i_{n+1}: the index i_{n+1} − p_n ≥ 0 lies in the periodic part), Lemma B, Theorem 1 (both bullets, including the n = 1, d_2 = 1 case), Theorem 2, the corollary (slopes 1/φ² and 1/(2 + φ), and the prefix aabaaabaab), and Theorem 3. In Theorem 3, Lemma B needs the phrase's first p letters to lie in c[0, e) as well as the copy. This holds because e − x ≥ p in every non-truncated case, and the truncated n = 1 case is handled separately in the proof. The z-count formula and the worked example (2, 3, 1, 4, 2, 1, 1, …) were recomputed by hand.
- **Corrected:** the description of Φ_1 (see the correction after Theorem 1). It is s_1^{d_2−1}a^{d_1}, not a power of a conjugate of s_1, and the justification of its copy distance needs the direct argument given there when d_2 = 1. Neither change affects Theorems 1-3 as stated for phrase lengths, forced sets or counts.
- **Strengthened:** F3 is now proved in the record from the letter counts. The proofs therefore use acow only for the definitions of the standard sequence and the characteristic word. F4's use of acow Prop. 2.2.24 is also unnecessary, because F1 already makes each s_n a prefix of c = lim s_n.
- **Independent witness:** a suffix automaton of the whole prefix with first-end positions, reading each phrase by a monotone walk. It agreed with a quadratic brute force on 7678 binary words of length ≤ 14, with 0 failures. On every directive prefix (d_1, …, d_5) ∈ {1, …, 6}^5 with tails of 1s, 2s and 3s (23 328 words of length 100 000), it reproduced Theorem 1's phrases and least copy distances (every phrase, not only forced ones), Theorem 2's forced set, Theorem 3's refinement and both z-counts, with 0 failures and 161 139 forced phrases seen (`check.py`, `check.out`).
- **Not re-checked:** the locators into acow and the Berstel-Savelli slides were not re-read against the sources. After the strengthening above, no proof depends on them.

