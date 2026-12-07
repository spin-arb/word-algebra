"""Checks for two remarks in library/constructions/bi-ideal-sequences.md:
(a) without the n-sequence property the adjacent test of Prop 4.2.5 can fail;
(b) reversal: canonical factorisation of rev(f) vs inverse canonical of f."""
from itertools import product
from sesq import *
ce = None
for L in range(3, 9):
    for t in product("ab", repeat=L):
        s = "".join(t)
        for c in compositions(s, 3):
            if all(c[i+1]+c[i] < c[i]+c[i+1] for i in range(2)) and not is_ndivision(c):
                ce = c; break
        if ce: break
    if ce: break
print("(a) adjacent-test counterexample outside n-sequences:", ce,
      "is 3-sequence:", is_nseq(ce) if ce else None)
bad = inst = 0
for L in range(1, 13):
    for t in product("ab", repeat=L):
        s = "".join(t)
        for n in (2, 3, 4):
            for seq in biideal_sequences(s, n):
                inst += 1
                rseq = tuple(f[::-1] for f in seq)
                w = canonical(rseq); wp = inverse_canonical(seq)
                if w != tuple(x[::-1] for x in reversed(wp)):
                    bad += 1
print(f"(b) canonical(rev seq) == reverse-order reversed blocks of inverse canonical(seq): instances={inst} failures={bad}")

# (c) Prop 4.2.5's criterion over ALL factorisations (no n-sequence hypothesis)
for A, Lmax in (("ab", 12), ("abc", 8)):
    for n in (2, 3, 4):
        inst = bad = 0
        for L in range(n, Lmax + 1):
            for t in product(A, repeat=L):
                s = "".join(t)
                for c in compositions(s, n):
                    inst += 1
                    adj = all(c[i+1]+c[i] < c[i]+c[i+1] for i in range(n-1))
                    adjg = all(c[i+1]+c[i] > c[i]+c[i+1] for i in range(n-1))
                    if adj != is_ndivision(c) or adjg != is_ndivision(c, lambda x, y: x > y):
                        bad += 1
        print(f"(c) {A} len<={Lmax} n={n}: all factorisations={inst} criterion failures={bad}")
# (d) transitivity of x<y iff xy<yx, and equivalence with x^w < y^w (prefix of length 2(|x|+|y|))
ws = ["".join(t) for L in range(1, 7) for t in product("abc", repeat=L)]
import random; random.seed(1)
tb = eb = 0
for _ in range(300000):
    x, y, z = random.choice(ws), random.choice(ws), random.choice(ws)
    if x+y < y+x and y+z < z+y and not (x+z < z+x): tb += 1
    N = 2*(len(x)+len(y))
    if (x+y < y+x) != ((x*N)[:N] < (y*N)[:N]): eb += 1
print(f"(d) random triples over abc len<=6: transitivity failures={tb}; xy<yx vs x^w<y^w failures={eb}")
