#!/usr/bin/env python3
"""C6: all words over 4 letters satisfying the theorem's hypotheses with d = 2 that arise as fixed
points of a 2-uniform morphism phi (hypothesis B at phase 0 is w = phi(w)).  Letters 0..3; a parity
split into two even and two odd letters; phi a bijection from the 4 letters onto Even x Odd; fixed
point from every even letter c with phi(c) starting with c.  Hypotheses A and B are tested on the
prefix of length 2^12; survivors are grouped by their length-16 factor set up to renaming."""
import itertools
from transport import hyp

def fixed(phi, c, n):
    w = [c]
    while len(w) < n:
        w = [y for x in w for y in phi[x]]
    return w[:n]

def main():
    n = 1 << 12
    found = []
    for E in itertools.combinations(range(4), 2):
        O = [x for x in range(4) if x not in E]
        pairs = [(e, o) for e in E for o in O]
        for perm in itertools.permutations(pairs):
            phi = dict(zip(range(4), perm))
            for c in E:
                if phi[c][0] != c:
                    continue
                w = fixed(phi, c, n)
                try:
                    hyp(w, 2)
                except AssertionError:
                    continue
                if len(set(w)) < 4:
                    continue
                found.append((phi, c, w))
    print("morphism/start pairs satisfying A and B on prefix 2^12:", len(found))
    classes = []
    for phi, c, w in found:
        F = {tuple(w[i:i + 16]) for i in range(len(w) - 16)}
        for cl in classes:
            G = cl[0]
            if any({tuple(m[x] for x in f) for f in F} == G for m in
                   (dict(zip(range(4), p)) for p in itertools.permutations(range(4)))):
                cl[1].append((phi, c)); break
        else:
            classes.append((F, [(phi, c)]))
    print("classes up to renaming (length-16 factor sets):", len(classes))
    for F, mem in classes:
        print("  class of size", len(mem), "e.g. phi =", mem[0][0], "start", mem[0][1], "|F16| =", len(F))

if __name__ == "__main__":
    main()
