```toml
id = "cow10-rearrangement-laws"
kind = "law"
notation = "nu_{a,b}, xi_{a,b} exceedance and descent pairs; E, D; INV, DOWN, MAJ; IDOWN = DOWN of the inverse, IMAJ; A_{n,k} Eulerian numbers, A_n(t); R rises with a_0 = 0, E_0 weak exceedances; [m]_q, [m]_q!; Pi_{m,k} partial-sum ranks"
standing = "source-stated (cow) + computational-evidence (exhaustive small families) + one printed defect with a checked repair (Problem 10.2.3)"
statement = "On every rearrangement class: (E, and each nu_{a,b}) is equidistributed with (D, and each xi_{a,b}) (Theorems 10.2.3, 10.5.2); INV and MAJ are equidistributed with generating function the q-multinomial (Theorem 10.6.2, Problem 10.6.2); on S_n the six ordered pairs from {INV, MAJ, IMAJ} are equidistributed (Problem 10.6.3); for real sequences #{w : Pi_{m,k}(w) = j} = #{w : Pi_{m,j}(w) = k} (Sparre-Andersen, Theorem 10.7.1). Eulerian consequences of Problems 10.2.1-10.2.3 hold, except that the printed second convolution recurrence (p. 209) holds for no single value of tA_0; its exponential form and a stated asymmetric repair hold."
hypotheses = ["A totally ordered; rearrangement classes finite", "for Theorem 10.7.1, letters real numbers", "A_0 = 1 where the recurrences need it; the printed tA_0 convention is the subject of the defect"]
sources = ["cow / cow-ch10-scan (sha256 e1bf2171...28b04, 1983 printing; relation to the 1997 printing unknown), printed pp. 184, 188-189 ((10.1.2), Theorem 10.2.3, Eulerian numbers), pp. 198-199 (Theorem 10.5.2, (10.5.5)-(10.5.6)), pp. 200-203 (Theorem 10.6.2), pp. 204-206 (Theorems 10.7.1, 10.7.3), Problems 10.2.1-10.2.3 pp. 208-209, 10.6.2-10.6.3 p. 212", "MacMahon (1913, 1915, 1916), Foata and Schutzenberger (1970, 1978), Andrews (1976, ch. 3), cited by cow pp. 200-212 (bibliographic only, not read)"]
dependencies = ["library/constructions/cow10-fundamental-transformations.md", "library/structures/cow10-flow-and-circuit-monoids.md", "library/laws/maj-den-equidistribution.md", "library/laws/acow10-euler-mahonian-statistics.md"]
evidence = ["research/transformations-and-realisations/cow10-rearrangements/LOG.md", "research/transformations-and-realisations/cow10-rearrangements/check.py", "research/transformations-and-realisations/cow10-rearrangements/check.out", "research/transformations-and-realisations/cow10-rearrangements/check.run1.out"]
```

# Rearrangement laws of cow ch. 10

Every law here is the shadow of a bijection in the [construction record](../constructions/cow10-fundamental-transformations.md). A bijection that is a rearrangement and turns statistic E into D gives equidistribution on each rearrangement class (10.1.2, p. 184). The bijection carries more than the law: it fixes the content, and it transports refined pair statistics, not only their sums.

## Euler: exceedances and descents

- **Statement (Theorems 10.2.3, 10.5.2).** Let a < b. Then nu_{a,b}(w) = xi_{a,b}(w-hat), where nu_{a,b}(w) counts the positions i with sorted(w)_i = a and w_i = b, and xi_{a,b}(w) counts the factors "b a". Summing over a < b gives E(w) = D(w-hat).
- **Checks.** S_n for n ≤ 7 (E = D for n = 8); every word over 3 letters of length ≤ 8 and over 4 letters of length ≤ 7.
- **Mechanism.** A descent "b a" inside a dominated factor of w-hat becomes the column (a over b) of Delta(w-hat) = Gamma(w). That column says that the sorted letter at that place is a and the letter of w there is b (Theorem 10.5.1, eta). No descent spans two factors, because a factor ends below the next factor's first letter.
- **Eulerian numbers.** On S_n the common distribution is A_{n,k}, with rows 1; 1,1; 1,4,1; 1,11,11,1; …; 1,247,4293,15619,15619,4293,247,1 (n ≤ 8).
- **Related record.** [maj-den-equidistribution](maj-den-equidistribution.md) states the acow ch. 10 version, exc = des phi. That phi is the same map as w-hat on every word checked (see the construction record), so the two records state one law.

## Problems 10.2.1-10.2.3: Eulerian recurrences

- **10.2.1.** A_{n,k} = (k+1) A_{n-1,k} + (n-k) A_{n-1,k-1}, with A_{1,0} = 1. Holds (brute force for n ≤ 8).
- **10.2.2.** Rotate w = a_1 ⋯ a_n to w_1 = a_2 ⋯ a_n a_1. Set w_2 = ŵ_1 and let w_3 be the reverse of w_2. The maps w ↦ w_3 and w_2 ↦ w_3 are bijections of S_n with E_0(w) = R(w_3) = 1 + D(w_2). Holds for n ≤ 8.
- **10.2.3.**
  - These hold to u^9:
    - the first recurrence A_n = A_{n-1} + t sum_{m=0}^{n-2} C(n-1,m) A_m A_{n-1-m}, with A_0 = 1;
    - its exponential form 1 + sum A_n u^n/n! = exp(u + sum_{m≥2} t A_{m-1} u^m/m!);
    - both closed forms, 1 + sum A_n u^n/n! = (1-t)/(-t + e^{u(t-1)}) and 1 + sum t A_n u^n/n! = (1-t)/(1 - t e^{u(1-t)}).
  - **Printed defect (p. 209).** The second recurrence is printed as tA_n = sum_{m=0}^{n-1} C(n-1,m) tA_m · tA_{n-1-m}. It holds for no single value of tA_0. With tA_0 = t the residual is -t(t-1) at n = 1. With tA_0 = 1 it is t - 1.
  - The exponential form printed beside it, H := 1 + sum tA_n u^n/n! = exp sum_{n≥1} tA_{n-1} u^n/n! with tA_0 = t·A_0 = t, does hold. It is equivalent to H' = H (H - 1 + t).
  - **Repair:** tA_n = sum_{m=0}^{n-2} C(n-1,m) H_m · tA_{n-1-m} + t · H_{n-1}, with H_0 = 1 and H_k = tA_k for k ≥ 1. Checked for n ≤ 9.
  - **Reason.** Write w = u n v. An empty u costs nothing, because n is still a rise from a_0 = 0. An empty v costs one rise, because n then ends the word with no descent after it, while a nonempty v starts with a descent from n. The printed form treats both ends alike.

## Mahonian: inversions and major index

- **Statement (Theorem 10.6.2, Problem 10.6.2).** INV Phi(w) = MAJ w. On the class of 1^{m_1} ⋯ n^{m_n},
  sum q^INV = sum q^MAJ = [m_1 + ⋯ + m_n]_q! / ([m_1]_q! ⋯ [m_n]_q!).
- **Checks.** Phi was checked exhaustively (3 letters, length ≤ 8; 2 letters, length ≤ 12). The polynomial identity was checked for 12 contents up to length 8.
- **Mechanism (p. 202).** Appending a letter a adds r_a(w) inversions, where r_a(w) counts the letters > a. gamma_a moves exactly l_a(w) or r_a(w) inversions, matching the change in MAJ. All five relations of the proof were checked.
- **Permutations (Problem 10.6.3).** Phi preserves IDOWN on S_n. Psi = i Phi i Phi^{-1} i, applied right to left, satisfies (MAJ, INV) Psi = (INV, MAJ). Hence the six ordered pairs (MAJ, INV), (IMAJ, INV), (IMAJ, MAJ), (MAJ, IMAJ), (INV, IMAJ), (INV, MAJ) share one bivariate distribution on S_n. Checked for n ≤ 8.
- **Related record.** The acow ch. 10 records [acow10-euler-mahonian-statistics](acow10-euler-mahonian-statistics.md) and [maj-den-equidistribution](maj-den-equidistribution.md) treat (des, maj) and (exc, den), which is the Euler-Mahonian refinement. This chapter's Phi transports INV and MAJ, not des.

## Sparre-Andersen equivalence principle

- **Statement (Theorem 10.7.1).** In each rearrangement class of real sequences of length m, and for all 0 ≤ j, k ≤ m, #{w : Pi_{m,k}(w) = j} = #{w : Pi_{m,j}(w) = k}.
- **Mechanism.** The bijection p_k realises it, with Pi_{m,j}(p_k w) = k whenever Pi_{m,k}(w) = j (Theorem 10.7.3).
- **Special case k = 0.** Here Pi_{m,0}(w) = L(w), the number of positive partial sums, and Pi_{m,j}(w') = 0 exactly when j is the index of the first maximum of w'. So the number of positive partial sums is equidistributed with the index of the first maximum (cow ch. 5, Proposition 5.2.9, cited on p. 205, not read here).
- **Decomposition (10.7.9).** Pi_{m,k}(w) = k - Pi_{k,0}(reverse w_1) + Pi_{m-k,0}(w_2) for w = w_1 w_2 with |w_1| = k.
- **Checks.** All of the above, for all 97,655 sequences of length ≤ 7 over {-2, …, 2} and every k.

## Hypotheses, boundaries and what is not shown

- Every check is computational evidence over finite families, not a proof. The source supplies proofs for the theorems; problem statements are source-stated only.
- For n = 1 every statistic is 0 and every map is the identity. The defect in Problem 10.2.3 is already visible at n = 1.
- The relation of this 1983 printing to the 1997 Cambridge printing is unknown, so it is unknown whether the p. 209 recurrence was corrected there.
