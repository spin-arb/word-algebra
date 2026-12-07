+++
id = "construction.appcw6-remainder-exceptional-word-scores"
kind = "construction"
notation = "s: an observed DNA sequence of length n over {a, c, g, t}; N(w): overlapping occurrences of w in s; M_m: stationary Markov model of order m fitted by maximum likelihood; N^_m(w) = prod_{j=1}^{l-m} N(w_j..w_{j+m}) / prod_{j=2}^{l-m} N(w_j..w_{j+m-1}) (6.4.2); sigma_m(w): asymptotic standard deviation of N(w) - N^_m(w); score = probit of the p-value, here the Gaussian (N - N^_m)/sigma_m; maximal model for words of length l: m = l - 2"
standing = "source-stated (appcw ch. 6, sec. 6.7.1); computational-evidence (Tables 6.1-6.2 recomputed on NCBI NC_001416.1, research/word-structures/appcw6-statistics-remainder/runs/c8.txt; sigma_m by an independent delta-method route, research/word-structures/appcw6-statistics-remainder/asym.py); the sequence version used by the source is unknown"
statement = "An exceptional word is one whose count is far from its expectation under a fitted Markov model, measured by a normalised score. The model order decides what counts as exceptional: in M_m the expectation N^_m(w) already explains the (m+1)-letter composition, so a word whose excess is inherited from a frequent factor (contamination) loses its score in a higher model, and in the maximal model M_{l-2} every proper factor's frequency is fitted. On the Lambda phage genome (48 502 letters) the source's Table 6.2 (eight 3-letter words in M1) and Table 6.1 (five 4-letter words in M1 and M2) are reproduced: N^_m, sigma_m and scores agree within rounding except where the raw count itself differs by 1 or 2."
hypotheses = ["scores use the Gaussian approximation with estimated parameters; sigma_m is the asymptotic standard deviation of N - N^_m, plugged in with the fitted chain", "the genome: NCBI NC_001416.1 fetched 2026-12-07 (sha256 of the FASTA file in runs/c8.txt; not vendored); the source does not name its accession or version"]
sources = [
  "appcw; appcw-ms; manuscript pp. 306-308; ch. 6, sec. 6.7.1; exceptional words, probit scores, Figure 6.1 (exact vs Gaussian, compound Poisson and large-deviation scores, Lambda phage, words of length 3, 6, 9), Figure 6.2 (8-letter words of E. coli under M0-M7)",
  "appcw; appcw-ms; manuscript pp. 308-310; ch. 6, sec. 6.7.1; maximal model, contamination (gctg, ctag, ccat, tagt), Figure 6.3, Tables 6.1 and 6.2",
  "appcw; appcw-ms; manuscript pp. 310-312; ch. 6, sec. 6.7.1; phase models M1-3, M2-3 for coding DNA, Figures 6.4-6.6 (36 E. coli genes)",
]
dependencies = ["library/laws/appcw6-occurrence-statistics.md", "library/laws/appcw6-remainder-multiple-pattern-statistics.md"]
evidence = ["research/word-structures/appcw6-statistics-remainder/c8_lambda.py", "research/word-structures/appcw6-statistics-remainder/runs/c8.txt", "research/word-structures/appcw6-statistics-remainder/asym.py", "research/word-structures/appcw6-statistics-remainder/LOG.md"]
+++

# Scoring exceptional words against a fitted Markov model (appcw ch. 6, sec. 6.7.1)

Manuscript pages of `appcw-ms`; printed locators unknown.

## The construction

Given a sequence and a word w of length l, fit M_m by maximum likelihood; the expected count is N̂_m(w), the product of the counts of the (m+1)-letter factors of w divided by the product of the counts of its interior m-letter factors (6.4.2). The score is the probit of the p-value P(N ≥ N_obs); with the Gaussian approximation it is (N − N̂_m)/σ_m. Large positive scores mark over-represented words, large negative ones avoided words. The source compares exact, Gaussian, compound Poisson and large-deviation scores (Figure 6.1, pp. 306-307): ranks nearly coincide; Gaussian accuracy falls as words get longer and rarer; compound Poisson is good even for frequent words.

**Model order and contamination (pp. 307-310).** In M_m the expectation accounts for the (m+1)-letter composition, so higher orders leave fewer exceptional words; in M_{l−1} and above every l-letter word scores 0, and M_{l−2} is maximal. A word can be exceptional in a low model only because a factor is: gctg is over-represented in M1 because ctg is, and becomes unremarkable in M2. Conversely a word can be hidden in a low model: ccat has slightly avoided 3-letter factors but they overlap preferentially, so it becomes one of the most over-represented words in M2. For coding DNA, phase-dependent models M_m-3 separate the three codon positions; the codon composition is phase 3, and M2-3 is the smallest model free of codon-usage contamination for 4-letter words (pp. 310-312).

## Reproduction on the Lambda phage genome (runs/c8.txt)

NCBI NC_001416.1 has the source's stated length, 48 502 letters. σ_m was computed by the delta method in the fitted chain (asym.py, an exact route that does not use the source's variance formulas): the variance of the linearisation of N − N̂_m, with lim Cov(N(x), N(y))/n summed over all shifts. For M2 the printed maximal-model formula (checked in law.appcw6-remainder-multiple-pattern-statistics) was used with plug-in frequencies, the word itself at N̂_2/n.

| word | N printed / here | N̂_1 | σ_1 | N̂_2 | σ_2 |
|---|---|---|---|---|---|
| ctag | 14 / 13 | 101.8 / 101.7 | 9.5 / 9.53 | 28.7 / 28.3 | 4.7 / 4.71 |
| tagt | 71 / 70 | 104.0 / 103.8 | 9.6 / 9.63 | 47.3 / 46.7 | 5.8 / 5.81 |
| ccat | 218 / 218 | 191.1 / 191.2 | 12.6 / 12.67 | 168.6 / 168.5 | 10.0 / 10.00 |
| gctg | 406 / 406 | 255.2 / 255.4 | 14.3 / 14.34 | 394.6 / 394.9 | 11.9 / 11.87 |
| ccgg | 328 / 328 | 169.7 / 169.7 | 12.0 / 12.03 | 273.5 / 273.5 | 11.6 / 11.63 |

Table 6.2 (3-letter words, M1, the maximal model): every σ_1 agrees within rounding (tag 17.6 / 17.56, cat 21.6 / 21.66, …, ctg 20.8 / 20.80), and every one of the eight printed ranks among the 64 words is reproduced (tag 1, cat 18, cca 25, agt 34, gct 46, cgg 60, ccg 61, ctg 63). The counts differ by at most 2 (tag 217 / 215, agt 595 / 594, ctg 1169 / 1170). In Table 6.1 the M1 ranks of ctag, ccat, gctg and ccgg are reproduced (tagt 57 / 55); in M2 those of ccat and ccgg are (gctg 170 / 168, tagt 246 / 244, ctag 27 / 21), since ctag's count 13 instead of 14 moves a rare word's score. The residual count differences are not explained; the source's sequence version is unknown, and counting the genome as circular changes none of the seven counts tested that way (ctag, tagt, tag, ctg, gct, agt, cat; a check made while exploring, not in runs/).

The agreement of σ_1 for 4-letter words in M1 (m = 1 < l − 2) is evidence that the source's general Σ_m (conditional approach, p. 296, and (6.4.7)) is the delta-method variance of N − N̂_m, which this record does not transcribe. A first run used μ(w) = N(w)/n for the word itself in the maximal-model formula; that plug-in (an error of this investigation, corrected before recording) gives σ_1(tag) = 13.44. The model value N̂_m(w)/n is the one consistent with the asymptotics.
