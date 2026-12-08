"""s5: Problem 6.1.1 (p. 197): X ⊆ A+ is a code iff x^omega has a single X-factorisation
for every x in X+. Finite check: every set of 2 or 3 binary words with total length <= 9;
for codes, every x in X+ with |x| <= 12 (one factorisation); for non-codes, a witness x in
X+ with |x| <= 2 Lg(X) whose x^omega has two factorisations is searched."""
from codes import *
from codes import _nfa_has_cycle
from itertools import combinations
W = all_words("ab", 8)
n_code = n_non = miss = bad = 0
for card in (2, 3):
    for X in combinations(W, card):
        L = sum(map(len, X))
        if L > 9:
            continue
        S = [w for w in star_words(X, max(12, 2 * L)) if w]
        if is_code(X):
            n_code += 1
            if any(periodic_factorisations_ge2(w, X) for w in S if len(w) <= 12):
                bad += 1; print("code with ambiguous x^w:", X)
        else:
            n_non += 1
            if not any(periodic_factorisations_ge2(w, X) for w in S if len(w) <= 2 * L):
                miss += 1; print("non-code without witness up to 2Lg:", X)
print("codes checked %d (failures %d); non-codes %d (no witness found: %d)" % (n_code, bad, n_non, miss))
