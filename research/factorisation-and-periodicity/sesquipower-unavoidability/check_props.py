"""R4: exhaustive checks of Props 4.2.2, 4.2.5, 4.2.6 and Problems 4.1.3,
4.2.1, 4.4.1 over small alphabets.  Prints counts of instances and
counterexamples (none expected)."""
from itertools import product
from sesq import *

LT = lambda x, y: x < y
GT = lambda x, y: x > y


def words(A, lo, hi):
    for L in range(lo, hi + 1):
        for t in product(A, repeat=L):
            yield "".join(t)


def report(name, inst, bad):
    print(f"{name}: instances={inst} counterexamples={len(bad)}"
          + (f" first={bad[0]}" if bad else ""))


for A, Lmax in (("ab", 12), ("abc", 8)):
    print(f"== alphabet {A}, word length <= {Lmax}")
    for n in (2, 3, 4):
        inst = binst = 0
        bad, ibad = [], []
        for s in words(A, n, Lmax):
            for c in compositions(s, n):
                adj_lt = all(c[i+1] + c[i] < c[i] + c[i+1] for i in range(n - 1))
                adj_gt = all(c[i+1] + c[i] > c[i] + c[i+1] for i in range(n - 1))
                if is_nseq(c):
                    inst += 1
                    if is_ndivision(c, LT) != adj_lt or is_ndivision(c, GT) != adj_gt:
                        bad.append(c)
                if is_inverse_nseq(c):
                    binst += 1
                    if is_ndivision(c, LT) != adj_lt or is_ndivision(c, GT) != adj_gt:
                        ibad.append(c)
        report(f"Prop 4.2.5 n={n} (n-sequences)", inst, bad)
        report(f"Prop 4.2.6 n={n} (inverse n-sequences)", binst, ibad)
    # bi-ideal sequences: reciprocity, Problem 4.2.1
    for n in (2, 3, 4):
        inst = 0
        bad_rec, bad_p1, bad_p2, bad_nseq = [], [], [], []
        for s in words(A, 1, Lmax):
            for seq in biideal_sequences(s, n):
                inst += 1
                w, wp = canonical(seq), inverse_canonical(seq)
                if not (is_nseq(w) and is_inverse_nseq(wp)):
                    bad_nseq.append(seq)
                for i in range(n):
                    if not ("".join(wp[:i+1]) == seq[i] == "".join(w[n-1-i:])):
                        bad_rec.append(seq); break
                # Problem 4.2.1, first bullet (1-based i in 1..n-1)
                for i in range(1, n):
                    a = wp[i-1] + wp[i] < wp[i] + wp[i-1]
                    b = w[n-i] + w[n-i-1] < w[n-i-1] + w[n-i]
                    if a != b:
                        bad_p1.append((seq, i)); break
                if (is_ndivision(w, LT) != is_ndivision(wp, GT) or
                        is_ndivision(w, GT) != is_ndivision(wp, LT)):
                    bad_p2.append(seq)
        report(f"canonical/inverse are n-seq/inverse n-seq n={n}", inst, bad_nseq)
        report(f"Prop 4.2.2 reciprocity n={n}", inst, bad_rec)
        report(f"Problem 4.2.1 (adjacent) n={n}", inst, bad_p1)
        report(f"Problem 4.2.1 (division<->inverse) n={n}", inst, bad_p2)
    # Problem 4.1.3: quasi-power degree = 1 + number of borders
    def qdeg(w, memo={}):
        if w not in memo:
            memo[w] = 1 + max([qdeg(u) for u in borders(w)], default=0)
        return memo[w]
    inst, bad = 0, []
    for s in words(A, 1, Lmax):
        inst += 1
        if qdeg(s) != 1 + len(borders(s)):
            bad.append(s)
    report("Problem 4.1.3 qdeg = 1 + #borders", inst, bad)
    # Problem 4.4.1: decreasing Lyndon words, powers -> n-division
    lyn = [x for x in words(A, 1, 5 if A == "ab" else 4) if is_lyndon(x)]
    for n in (2, 3):
        inst, bad = 0, []
        def rec(prefix):
            global inst
            if len(prefix) == n:
                for ks in product((1, 2), repeat=n):
                    ws = tuple(l * k for l, k in zip(prefix, ks))
                    inst += 1
                    if not is_ndivision(ws, LT):
                        bad.append(ws)
                return
            for l in lyn:
                if not prefix or l < prefix[-1]:
                    rec(prefix + [l])
        rec([])
        report(f"Problem 4.4.1 n={n}", inst, bad)
