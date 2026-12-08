"""Theorem B check: X(k,r,s) = beta(Z) with Y = {a^i c : i<r, c!=a} + {a^r} (prefix, (|Y|-1)/(k-1)=r),
Z = {c z^j : j<s, c in B\\{z}} + {z^s} over B (suffix), beta: B -> Y with beta(z) = a^r.
Must be a code, Kraft sum 1, neither prefix nor suffix, |X| = 1 + r s (k-1)."""
from fractions import Fraction
from maxcodes import is_code, classify
ok = bad = 0
for k in range(2, 5):
    A = "abcd"[:k]; a = A[0]
    for r in range(2, 5):
        for s in range(2, 5):
            Y = [a * i + c for i in range(r) for c in A[1:]] + [a * r]
            z = Y[-1]                      # beta(z) = a^r
            others = Y[:-1]
            X = [y + z * j for y in others for j in range(s)] + [z * s]
            good = (len(set(X)) == len(X) == 1 + r * s * (k - 1) and is_code(X)
                    and sum(Fraction(1, k ** len(x)) for x in X) == 1 and classify(X) == "neither")
            ok += good; bad += not good
            print(f"k={k} r={r} s={s} n={len(X)} max|x|={max(map(len, X))} {'OK' if good else 'FAIL'}")
print(f"OK {ok} FAIL {bad}")
