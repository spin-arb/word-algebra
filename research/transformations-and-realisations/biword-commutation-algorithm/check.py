"""Exhaustive checks for the frozen ranges R1-R4 of README.md section 0.

Run:  python3 -I check.py > results.txt   (from this directory; deterministic)
"""
import itertools
import random
import sys
import time
from collections import Counter, defaultdict

sys.path.insert(0, __import__("os").path.dirname(__file__))
from biword import (  # noqa: E402
    INF, Q_CF, Q_H, Q_false, Q_true, T, T_inv, T_inv_top, com, den_circuit, den_closed,
    den_via_circuit, des, exc, exc_circuit, in_cyclic, in_cyclic_formula,
    increasing_factorisation, is_dominated, maj_circuit, maj_classical, sortb,
    standard_circuit, well_factorised_circuit,
)

R1 = [(r, m) for r in (1, 2, 3) for m in range(0, 9)] + [(4, m) for m in range(0, 8)] + [(5, m) for m in range(0, 7)]
failures = defaultdict(list)
counts = Counter()


def fail(tag, item):
    if len(failures[tag]) < 5:
        failures[tag].append(item)
    counts[tag + ":FAIL"] += 1


def ok(tag):
    counts[tag + ":ok"] += 1


def words(r, m):
    return itertools.product(range(1, r + 1), repeat=m)


t0 = time.time()

# ------------------------------------------------------------------ worked examples
ex = {}
b = (2, 2, 1, 3, 5, 3, 4, 5, 1)
ex["10.5.1 Gamma"] = standard_circuit(b) == ((1, 1, 2, 2, 3, 3, 4, 5, 5), b)
ex["10.5.1 factorisation"] = increasing_factorisation(b) == [(2,), (2, 1), (3,), (5, 3, 4), (5, 1)]
ex["10.5.1 Delta"] = well_factorised_circuit(b) == ((2, 1, 2, 3, 3, 4, 5, 1, 5), b)
tr = []
h6, b6 = sortb((2, 1, 2, 3, 3, 4, 5, 1, 5), (2, 2, 1, 3, 5, 3, 4, 5, 1), Q_H, tr)
ex["10.6.3 minimal sequence"] = tr == [1, 7, 6, 5, 4, 3, 2] and h6 == (1, 1, 2, 2, 3, 3, 4, 5, 5)
b8 = (2, 1, 2, 3, 3, 5, 4, 5, 1)
ex["10.8.1 phi"] = T(b8, Q_CF) == (2, 3, 4, 5, 5, 3, 2, 1, 1)
ex["10.8.1 phi circuit"] = T(b8, Q_CF, full=True) == ((2, 3, 4, 5, 3, 2, 1, 1, 5), (2, 3, 4, 5, 5, 3, 2, 1, 1))
ex["10.8.1 Psi"] = T(b8, Q_H) == (2, 2, 1, 3, 5, 3, 4, 5, 1)
hc, bc = (2, 1, 2, 3, 3, 4, 5, 1, 5), (2, 2, 1, 3, 5, 3, 4, 5, 1)
ex["10.10.2 exc (source states 4)"] = exc_circuit(hc, bc) == 4
ex["10.10.2 den"] = den_circuit(hc, bc, 5) == 15
ex["10.11.4 exc"] = exc(b8) == 3
ex["10.11.4 den closed"] = den_closed(b8) == 15
ex["10.11.4 den circuit"] = den_via_circuit(b8, 5) == 15
ex["10.11.4 Psi des,maj"] = (des(T(b8, Q_H)), maj_classical(T(b8, Q_H))) == (3, 15)
ex["10.11.4 phi des"] = des(T(b8, Q_CF)) == 3
print("== worked examples")
for k, v in ex.items():
    print(f"{k}: {'ok' if v else 'MISMATCH'}")
# Source detail found while reproducing: the source lists the excedances of the 10.10.2 circuit
# as places "2, 5, 8" yet states exc = 4; recompute the places.
places = [i + 1 for i, (x, y) in enumerate(zip(bc, hc)) if x > y]
print(f"10.10.2 excedance places recomputed: {places}")
print(f"10.11.4 Psi(b) = {T(b8, Q_H)}, phi(b) = {T(b8, Q_CF)}")

# ------------------------------------------------------------------ R4: local identities
print("\n== R4 local identities over {1..r}^4, r <= 7")
for r in range(1, 8):
    X = range(1, r + 1)
    for x, y, z, t in itertools.product(X, repeat=4):
        # H1 involution for Q_CF, Q_H
        for name, q in (("CF", Q_CF), ("H", Q_H)):
            h, bb = (x, y), (z, t)
            if com(*com(h, bb, 1, q), 1, q) == (h, bb):
                ok("H1 involution " + name)
            else:
                fail("H1 involution " + name, (r, x, y, z, t))
            if q(x, y, z, t) == q(y, x, z, t) == q(x, y, t, z):
                ok("bisymmetric " + name)
            else:
                fail("bisymmetric " + name, (r, x, y, z, t))
        # H2 cyclic-interval form of Q_H
        if Q_H(x, y, z, t) == (in_cyclic(z, x, y, r) == in_cyclic(t, x, y, r)):
            ok("H2")
        else:
            fail("H2", (r, x, y, z, t))
        # indicator identity used in the proofs
        if in_cyclic_formula(z, x, y) == int(in_cyclic(z, x, y, r)):
            ok("indicator identity")
        else:
            fail("indicator identity", (r, x, y, z))
        # H5 local lemma: one commutation, two biletters, after an arbitrary prefix letter a
        for a in X:
            hh, cc = (r, x, y), (a, z, t)  # prefix biletter (r over a) plus the pair
            for name, q in (("H", Q_H),):
                h2, c2 = com(hh, cc, 2, q)
                if (exc_circuit(hh, cc), den_circuit(hh, cc, r)) == (exc_circuit(h2, c2), den_circuit(h2, c2, r)):
                    ok("H5 local " + name)
                else:
                    fail("H5 local " + name, (r, a, x, y, z, t))
for k in sorted(counts):
    if k.startswith(("H1", "H2", "H5 local", "indicator", "bisym")):
        print(f"{k} = {counts[k]}")

# ------------------------------------------------------------------ R1 + R2
print("\n== R1 all words, (r, m) in", R1)
dist = {}
for r, m in R1:
    classes = defaultdict(list)
    for w in words(r, m):
        classes[tuple(sorted(w))].append(w)
    for v, cls in classes.items():
        cls_set = set(cls)
        for name, q in (("CF", Q_CF), ("H", Q_H)):
            images = []
            for w in cls:
                trace = []
                hT, beta = T(w, q, trace=trace, full=True)
                images.append(beta)
                # H4: the final circuit is Delta(beta); T^{-1} builds its top word
                if (hT, beta) == well_factorised_circuit(beta) and T_inv_top(beta) == hT:
                    ok("H4 " + name)
                else:
                    fail("H4 " + name, w)
                # proof lemma: reversed trace of T equals SORTB's minimal sequence on Delta(beta)
                st = []
                hs, bs = sortb(hT, beta, q, st)
                if st == trace[::-1] and (hs, bs) == standard_circuit(w):
                    ok("trace lemma " + name)
                else:
                    fail("trace lemma " + name, w)
                if T_inv(beta, q) == w:
                    ok("H3 left inverse " + name)
                else:
                    fail("H3 left inverse " + name, w)
                if T(T_inv(w, q), q) == w:
                    ok("H3 right inverse " + name)
                else:
                    fail("H3 right inverse " + name, w)
            if set(images) == cls_set and len(set(images)) == len(cls):
                ok("H3 bijection on class " + name)
            else:
                fail("H3 bijection on class " + name, v)
        for w in cls:
            h, c = standard_circuit(w)
            # H7
            if maj_circuit(w, r) == maj_classical(w):
                ok("H7")
            else:
                fail("H7", w)
            # H8
            if den_circuit(h, c, r) == den_closed(w):
                ok("H8")
            else:
                fail("H8", w)
            # H6 on the well-factorised circuit of w
            hd, cd = well_factorised_circuit(w)
            if (exc_circuit(hd, cd), den_circuit(hd, cd, r)) == (des(w), maj_circuit(w, r)):
                ok("H6")
            else:
                fail("H6", w)
            # H9
            p, P = T(w, Q_CF), T(w, Q_H)
            if exc(w) == des(p):
                ok("H9 phi")
            else:
                fail("H9 phi", w)
            if (exc(w), den_closed(w)) == (des(P), maj_classical(P)):
                ok("H9 Psi")
            else:
                fail("H9 Psi", w)
        # H5 on every circuit of the class (all top rearrangements x a sample of places)
        if (m <= 6 and r <= 3) or (m <= 5 and r == 4):
            tops = set(itertools.permutations(v))
            for h in tops:
                for c in cls:
                    for i in range(1, m):
                        for name, q in (("H", Q_H), ("CF", Q_CF)):
                            h2, c2 = com(h, c, i, q)
                            a = (exc_circuit(h, c), den_circuit(h, c, r) if name == "H" else 0)
                            bb = (exc_circuit(h2, c2), den_circuit(h2, c2, r) if name == "H" else 0)
                            if a == bb:
                                ok("H5 circuits " + name)
                            else:
                                fail("H5 circuits " + name, (h, c, i))
    print(f"  done r={r} m={m} ({time.time() - t0:.1f}s)")

print("\n== R2 permutations n <= 7")
for n in range(0, 8):
    for w in itertools.permutations(range(1, n + 1)):
        for name, q in (("CF", Q_CF), ("H", Q_H)):
            if T_inv(T(w, q), q) == w:
                ok("R2 inverse " + name)
            else:
                fail("R2 inverse " + name, w)
        P = T(w, Q_H)
        if (exc(w), den_closed(w), den_via_circuit(w, n)) == (des(P), maj_classical(P), maj_classical(P)):
            ok("R2 H9+H8 Psi")
        else:
            fail("R2 H9+H8 Psi", w)
print(f"  done ({time.time() - t0:.1f}s)")

# ------------------------------------------------------------------ R3 generic Q
print("\n== R3 generic Q, r = 3, words of length <= 6, seed 20261205")
rng = random.Random(20261205)
r = 3
X = list(range(1, r + 1))
quads = list(itertools.product(X, repeat=4))


def make_Q(orbit_of):
    vals = {}
    table = {}
    for qd in quads:
        o = orbit_of(qd)
        if o not in vals:
            vals[o] = rng.random() < 0.5
        table[qd] = vals[o]
    return lambda x, y, z, t: table[(x, y, z, t)]


fams = {
    "bisymmetric": lambda q: min([(q[0], q[1], q[2], q[3]), (q[1], q[0], q[2], q[3]), (q[0], q[1], q[3], q[2]), (q[1], q[0], q[3], q[2])]),
    "bisymmetric-off-diagonal (arbitrary where z = t)": lambda q: q if q[2] == q[3] else min([(q[0], q[1], q[2], q[3]), (q[1], q[0], q[2], q[3]), (q[0], q[1], q[3], q[2]), (q[1], q[0], q[3], q[2])]),
    "diagonal-only": lambda q: min([(q[0], q[1], q[2], q[3]), (q[1], q[0], q[3], q[2])]),
    "unrestricted": lambda q: q,
}
fam_summary = {}
for fam, orb in fams.items():
    nQ_bij = nQ_inv = nQ_invol = 0
    example = None
    for k in range(200):
        q = make_Q(orb)
        invol = all(com(*com((x, y), (z, t), 1, q), 1, q) == ((x, y), (z, t)) for x, y, z, t in quads)
        bisym_off = all(q(x, y, z, t) == q(y, x, z, t) == q(x, y, t, z) for x, y, z, t in quads if z != t)
        bij = inverse = True
        for m in range(0, 7):
            classes = defaultdict(list)
            for w in words(r, m):
                classes[tuple(sorted(w))].append(w)
            for cls in classes.values():
                imgs = [T(w, q) for w in cls]
                if len(set(imgs)) != len(cls):
                    bij = False
                    if example is None:
                        example = ("not injective", cls[0][:0] + tuple(sorted(cls[0])), k)
                for w, bt in zip(cls, imgs):
                    if T_inv(bt, q) != w:
                        inverse = False
        assert invol == bisym_off, (fam, k)
        nQ_invol += invol
        nQ_bij += bij
        nQ_inv += inverse
        if invol and not (bij and inverse):
            fail("R3 involutive Q but T not inverted " + fam, k)
        if not invol and (bij and inverse):
            counts["R3 non-involutive Q yet T inverted " + fam] += 1
    fam_summary[fam] = (nQ_invol, nQ_bij, nQ_inv, example)
    print(f"  {fam}: of 200 Q, involutive {nQ_invol}, T injective on all classes {nQ_bij}, T_inv o T = id {nQ_inv}; first non-injective: {example}")
print("  (assert held for every sampled Q: Com involutive  <=>  Q bi-symmetric on quadruples with z != t)")

# minimal witness: smallest non-involutive Q-behaviour breaking T for r = 2
print("\n== minimal non-involutive witness search, r = 2")
quads2 = list(itertools.product((1, 2), repeat=4))
best = None
for bits in range(1 << 16):
    tab = {qd: bool(bits >> i & 1) for i, qd in enumerate(quads2)}
    q = lambda x, y, z, t, tab=tab: tab[(x, y, z, t)]
    if all(q(x, y, z, t) == q(y, x, z, t) == q(x, y, t, z) for x, y, z, t in quads2 if z != t):
        continue
    for m in range(1, 6):
        for v in itertools.combinations_with_replacement((1, 2), m):
            cls = sorted(set(itertools.permutations(v)))
            imgs = [T(w, q) for w in cls]
            if len(set(imgs)) != len(cls):
                if best is None or m < best[0]:
                    best = (m, v, bits)
                break
        if best is not None and best[0] <= m:
            break
    if best is not None and best[0] <= 3:
        break
print(f"  smallest class where T fails to be injective for some non-involutive Q on 2 letters: {best}")

print("\n== tallies")
for k in sorted(counts):
    print(f"{k} = {counts[k]}")
print("\n== failures (first 5 each)")
for k, v in failures.items():
    print(k, v)
if not failures:
    print("none")
print(f"\ntotal time {time.time() - t0:.1f}s")
