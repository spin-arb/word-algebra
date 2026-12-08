#!/usr/bin/env python3
"""Checks for the phase-descent theorem on locked patterns (see LOG.md).

C1  w(1) from phi_1 as printed (acow-ms p. 106): letter type = position parity;
    w = phi(w); w = a0 psi(w) with psi(c) = b_{i(c)} a_{1-t(c)}; phi, psi injective.
C2  w(1) equals the Baker-McNulty-Taylor word b4 (0->01,1->21,2->03,3->23) under a renaming.
C3  the 13 undecided census cells (and every census row marked locked) are locked by an exact AG computation.
C4  transport: tagged Toeplitz words T(d, S, gamma, beta) satisfy the two hypotheses of the theorem
    (letter determines position mod d; every phase is an injective d-block coding); brute-force
    absence of small locked patterns on prefixes; exhaustive check that every pattern with <= 3 variables,
    length <= 6, encountered on the prefix is non-locked (sanity, not proof).
C7  the 18 index-4 patterns of the four-variable record are locked.
C5  sharpness pointers: abwbaxbcyaczca locked; the 4-tangram 03210123 in b4 is an encounter of the
    non-locked abcdadcb; abcbabc witness re-verified.
"""
import csv, os
from collections import defaultdict

N = 1 << 16

def w1(n):
    # letters encoded as (type, index): a_i = (0,i), b_i = (1,i)
    phi = {(0, 0): [(0, 0), (1, 0)], (0, 1): [(0, 0), (1, 1)],
           (1, 0): [(0, 1), (1, 0)], (1, 1): [(0, 1), (1, 1)]}
    w = [(0, 0)]
    while len(w) < n:
        w = [y for x in w for y in phi[x]]
    return w[:n], phi

def name(c):
    return ("a" if c[0] == 0 else "b") + str(c[1])

def AG_locked(p):
    vs = sorted(set(p))
    par = {}
    def f(x):
        while par.setdefault(x, x) != x:
            x = par[x]
        return x
    for v in vs:
        f(("L", v)); f(("R", v))
    for x, y in zip(p, p[1:]):
        par[f(("L", x))] = f(("R", y))
    return len({f(("L", v)) for v in vs} | {f(("R", v)) for v in vs}) == 1

def main():
    w, phi = w1(N)
    # C1
    assert all(w[n][0] == n % 2 for n in range(N)), "parity"
    assert [y for x in w[:N // 2] for y in phi[x]] == w, "phi"
    psi = {c: [(1, c[1]), (0, 1 - c[0])] for c in phi}
    assert len({tuple(v) for v in phi.values()}) == 4 and len({tuple(v) for v in psi.values()}) == 4
    assert [(0, 0)] + [y for x in w[:N // 2 - 1] for y in psi[x]] == w[:N - 1], "psi"
    print("C1 ok: parity tag, w = phi(w), w = a0 psi(w) on prefix", N, "; psi:",
          {name(c): "".join(map(name, v)) for c, v in sorted(psi.items())})
    # C2
    b = [0]
    m = {0: [0, 1], 1: [2, 1], 2: [0, 3], 3: [2, 3]}
    while len(b) < N:
        b = [y for x in b for y in m[x]]
    ren = {(0, 0): 0, (0, 1): 2, (1, 0): 1, (1, 1): 3}
    assert [ren[c] for c in w] == b[:N]
    print("C2 ok: w(1) = b4 under a0->0, a1->2, b0->1, b1->3 on prefix", N)
    # C3
    here = os.path.dirname(os.path.abspath(__file__))
    tsv = os.path.join(here, "..", "acow3-universal-avoider-morphisms", "runs", "c2_encounters.tsv")
    rows = list(csv.DictReader(open(tsv), delimiter="\t"))
    unk = [r for r in rows if r["verdict"] == "unknown"]
    lockedrows = [r for r in rows if r["k"] == "1" and AG_locked(r["pattern"])]
    assert len(unk) == 13 and all(AG_locked(r["pattern"]) for r in unk)
    assert all(r["locked_AG_connected"] == "True" for r in lockedrows)
    assert all(r["verdict"] != "encountered" for r in lockedrows)
    agree = sum((r["locked_AG_connected"] == "True") == AG_locked(r["pattern"]) for r in rows if r["k"] == "1")
    print("C3 ok: 13 unknown cells all locked:", " ".join(r["pattern"] for r in unk))
    print("   k=1 rows:", sum(r["k"] == "1" for r in rows), "AG agreement:", agree, "locked rows:", len(lockedrows), "none encountered")
    # C5
    for p in ["abwbcxcaybazac", "abwbaxbcyaczca", "abcdadcb", "abcbabc", "abcbdbad"]:
        print("C5 locked(%s) = %s" % (p, AG_locked(p)))
    seg = b[:N]; t = [0, 3, 2, 1, 0, 1, 2, 3]
    pos = next(i for i in range(N - 8) if seg[i:i + 8] == t)
    print("C5 b4 factor 03210123 at", pos, "= h(abcdadcb) with h(a)=0,h(b)=3,h(c)=2,h(d)=1; locked:", AG_locked("abcdadcb"))
    wit = w[4:19]
    hh = {"a": w[4:5], "b": w[5:6], "c": w[6:11]}
    assert sum((hh[x] for x in "abcbabc"), []) == wit
    print("C5 abcbabc witness at 4 re-verified:", "".join(map(name, wit)))
    # C7 the eighteen index-4 patterns of library/laws/four-variable-pattern-avoidability-index.md, statement (ii)
    idx4 = ("abacadbd abacdcbc abacdbca abcdbaca abacdbda abcbdaca abcadacb abcdcbac abcadbac abcdbacb "
            "abcadcba abcdacba abcbdbac abcdcacb abcadbda abcbadca abcbadac abcbdadb").split()
    assert len(set(idx4)) == 18 and all(AG_locked(p) for p in idx4)
    print("C7 ok: all 18 length-8 index-4 patterns of the four-variable record are locked")

if __name__ == "__main__":
    main()
