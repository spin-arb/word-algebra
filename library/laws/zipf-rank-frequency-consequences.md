+++
id = "law.zipf-rank-frequency-consequences"
kind = "law"
notation = "Tokens of a text ranked by decreasing occurrence count; n_r the count at rank r; R the vocabulary size; N = n_1 + ... + n_R the text length; a > 0 the Zipf exponent; H_R the R-th harmonic number"
standing = "source-stated (the law as an approximate empirical regularity with a ≈ 1, its consequences (3.1.2), the hapax and N ≈ n_1 ln R statements, and the empirical disagreements: appcw-ms pp. 160-161, after Senellart 1999); independently-proved (the derivations under the idealised law, the exact a = 1 form, and that the 'same proportion of hapaxes' conclusion needs a = 1); computational-evidence (rank counts against (3.1.2) for a in {0.8, 1, 1.25}, n in {1, 10, 100}, n_1 = 10^6; H_R against ln R for R = 10^3, 10^5)"
statement = "If n_r = n_1 / r^a exactly, the number of types occurring at least n times is r_n = (n_1/n)^{1/a}, and the number occurring between n and n+1 times is (n_1/n)^{1/a} - (n_1/(n+1))^{1/a}, which for a = 1 equals n_1 / (n(n+1)), asymptotically n_1/n^2. Hapaxes (n = 1) number n_1^{1/a}(1 - 2^{-1/a}), proportional to n_1^{1/a}. With a = 1 the text length is N = n_1 H_R = n_1 (ln R + γ + o(1)). The source's conclusion that every text has roughly the same proportion of hapaxes uses n_1 ∝ N, and gives a constant proportion only when a = 1; for a ≠ 1 the hapax share scales as N^{1/a - 1}. The source itself reports that the N-R relation predicted by the idealised law is not observed (n_1 is proportional to N; vocabulary growth slows rather than accelerates; the law would imply an unbounded vocabulary)."
hypotheses = ["the idealised law n_r = n_1/r^a holds exactly for real r (a continuum approximation of ranks); the source states it only approximately and observes deviation for 20 <= r <= 2000 on French text", "counts 'between n and n+1' are read as the half-open interval [n, n+1), so n = 1 counts hapaxes", "n_1/N independent of the text (source-stated empirical observation, p. 161)"]
sources = [
  "appcw; appcw-ms; manuscript p. 160; sec. 3.1.3; Zipf's law (3.1.1) with a ≈ 1; half of the tokens of French text among the 139 most frequent; n_r slightly above the law for 20 <= r <= 2000; r_n = (n_1/n)^{1/a}",
  "appcw; appcw-ms; manuscript p. 161; sec. 3.1.3; (3.1.2); ≈ n_1/n^2 for large n and a = 1; hapax count ∝ n_1^{1/a}; n_1/N depends on language not text, so roughly the same hapax proportion; N ≈ n_1 ln R and the three experimental disagreements; vocabulary keeps growing for texts of several million tokens",
  "appcw; appcw-ms; manuscript p. 188; sec. 3.2.1; very large learning corpora needed, cross-referenced as 'section 3.1.1 about Zipf's law' (the law is in sec. 3.1.3)",
  "appcw; appcw-ms; manuscript p. 196; Notes; Zipf 1935; the numerical observations of sec. 3.1.3 based on Senellart 1999 (provenance only)",
]
dependencies = []
evidence = ["research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.py", "research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.out"]
+++

# Consequences of Zipf's rank-frequency law

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Derivations (independently proved under the idealised law)

Ranks with n_r ≥ n are r ≤ (n_1/n)^{1/a}, giving r_n. Subtracting r_{n+1} gives (3.1.2). For a = 1 it is n_1/n - n_1/(n+1) = n_1/(n(n+1)), so 'approximately n_1/n^2' is the large-n form of an exact expression (at n = 1 the exact value is n_1/2, half the approximation). At n = 1 and general a: n_1^{1/a}(1 - 2^{-1/a}). With a = 1, N = Σ_{r ≤ R} n_1/r = n_1 H_R, and H_R = ln R + γ + O(1/R); the source's N ≈ n_1 ln R drops the constant γ ≈ 0.577 (relative error about 8% at R = 1000, 5% at R = 10^5; slp.out section e).

**Hapax share.** Taking n_1 = cN (the source's observation), hapaxes number (cN)^{1/a}(1 - 2^{-1/a}), a fraction of N that is constant iff a = 1. The source states the conclusion without this restriction (p. 161) but works with a ≈ 1 throughout; the record keeps the hypothesis explicit.

## Computational check

Counting integer ranks r with n ≤ n_1/r^a < n + 1 for n_1 = 10^6 matches (3.1.2) to within one rank in all nine cases (a ∈ {0.8, 1, 1.25}, n ∈ {1, 10, 100}), and shows n_1/n^2 is only the a = 1, large-n form (at a = 0.8, n = 1 the count is 18.3 n_1, at a = 1.25 it is 0.027 n_1).

## Standing of the law itself

The law is empirical; the chapter uses it to argue that learning corpora must be very large and that vocabulary keeps growing (pp. 161, 188), and simultaneously records where its quantitative predictions fail. Nothing here upgrades the law; only the algebra from it is proved. The cross-reference on p. 188 points to sec. 3.1.1 for Zipf's law, which is in sec. 3.1.3 (typographical; extracted text of p. 188 re-read).
