"""H9 (added after the freeze): convention bridge to acow ch. 11 (research/transformations-and-realisations/acow11-shape-type-statistics/stats.py at 48a2043). Output appended to check.out."""
import sys
sys.path.insert(0, '../acow11-shape-type-statistics')
import stats
from rearr import fft_perm, inverse_perm, increasing_factorisation
from itertools import permutations, product
ok = True
for n in range(1, 9):
    for p in permutations(range(1, n + 1)):
        if tuple(stats.first_fundamental(p)) != fft_perm(inverse_perm(p)):
            ok = False
print("H9 (post-freeze bridge) cow FFT(w) = acow-convention first_fundamental(w^-1) (acow11 stats.py at 48a2043), n <= 8:", "PASS" if ok else "FAIL")
ok = all(increasing_factorisation(p) == [tuple(f) for f in stats.lyndon_factorisation(p, reverse=True)] for n in range(1, 8) for p in permutations(range(1, n + 1)))
print("H9 (post-freeze bridge) on permutations, increasing factorisation = Lyndon factorisation for the reversed order, n <= 7:", "PASS" if ok else "FAIL")
bad = [w for m in range(1, 6) for w in product((1, 2, 3), repeat=m) if increasing_factorisation(w) != [tuple(f) for f in stats.lyndon_factorisation(w, reverse=True)]]
print("H9 (post-freeze bridge) on words with repeated letters the two factorisations differ; smallest:", min(bad, key=len) if bad else None, "count length<=5 over 3 letters:", len(bad))

# H10 (added after the freeze): cow 10.5 first fundamental transformation vs acow phi = T(., Com_CF)
# (research/transformations-and-realisations/biword-commutation-algorithm/biword.py at 48a2043)
sys.path.insert(0, '../biword-commutation-algorithm')
import biword
from rearr import fft_word
okw = True
n = 0
for alpha, L in (((1, 2, 3), 8), ((1, 2, 3, 4), 7)):
    for m in range(0, L + 1):
        for w in product(alpha, repeat=m):
            n += 1
            if tuple(biword.phi(w)) != fft_word(w):
                okw = False
print("H10 (post-freeze bridge) cow w-hat (10.5.4) = acow phi = T(w, Com_CF) on", n, "words (3 letters <= 8, 4 letters <= 7):", "PASS" if okw else "FAIL")
