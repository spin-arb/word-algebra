"""Enumerate finite maximal codes (= finite codes with Kraft sum 1, LOG R1) over k letters
with n elements, up to letter permutation, and classify prefix/suffix/bifix/neither.
Independent of earlier codes.py / schutz.py.  Usage: maxcodes.py k n [n ...]"""
import sys, itertools
from fractions import Fraction

def is_code(X):
    """Sardinas-Patterson on a finite set of distinct nonempty words."""
    X = list(X)
    Xs = set(X)
    def quot(U, V):  # U^{-1} V minus empty
        out = set()
        for u in U:
            for v in V:
                if len(v) > len(u) and v.startswith(u):
                    out.add(v[len(u):])
        return out
    D = quot(Xs, Xs)  # dangling suffixes of X^{-1}X \ {e}
    seen = set()
    cur = frozenset(D)
    while cur and cur not in seen:
        if cur & Xs:
            return False
        seen.add(cur)
        nxt = quot(Xs, cur) | quot(cur, Xs)
        cur = frozenset(nxt)
    return True

def multisets(k, n):
    Lmax = (n - 1) // (k - 1)
    out = []
    def rec(rem, lo, parts, left):
        if left == 0:
            if rem == 0:
                out.append(tuple(parts))
            return
        for l in range(lo, Lmax + 1):
            w = Fraction(1, k ** l)
            if w * left < rem:  # even all remaining at length l cannot reach rem
                break
            if w > rem:
                continue
            rec(rem - w, l, parts + [l], left - 1)
    rec(Fraction(1), 1, [], n)
    return out

def words(A, l):
    return ["".join(t) for t in itertools.product(A, repeat=l)]

def canon(X, A):
    best = None
    for perm in itertools.permutations(A):
        m = dict(zip(A, perm))
        Y = tuple(sorted(("".join(m[c] for c in x) for x in X), key=lambda w: (len(w), w)))
        if best is None or Y < best:
            best = Y
    return best

def is_prefix(X):
    return not any(x != y and y.startswith(x) for x in X for y in X)

def is_suffix(X):
    return not any(x != y and y.endswith(x) for x in X for y in X)

def classify(X):
    p, s = is_prefix(X), is_suffix(X)
    return "bifix" if p and s else "prefix" if p else "suffix" if s else "neither"

def codes(k, n):
    A = "abcdefgh"[:k]
    found = set()
    for ms in multisets(k, n):
        groups = [(l, ms.count(l)) for l in sorted(set(ms))]
        def rec(gi, chosen):
            if gi == len(groups):
                c = canon(chosen, A)
                found.add(c)
                return
            l, cnt = groups[gi]
            def pick(start, cur, need):
                if need == 0:
                    rec(gi + 1, cur)
                    return
                W = words(A, l)
                for i in range(start, len(W)):
                    Y = cur + [W[i]]
                    if is_code(Y):
                        pick(i + 1, Y, need - 1)
            pick(0, chosen, cnt)
        rec(0, [])
    return sorted(found)

if __name__ == "__main__":
    k = int(sys.argv[1])
    for n in map(int, sys.argv[2:]):
        if (n - 1) % (k - 1):
            print(f"k={k} n={n}: no Kraft-1 multiset (n != 1 mod k-1)")
            continue
        ms = multisets(k, n)
        C = codes(k, n)
        cls = {}
        for X in C:
            cls.setdefault(classify(X), []).append(X)
        print(f"k={k} n={n}: multisets {ms}")
        print(f"  maximal codes up to letter permutation: {len(C)}; " +
              ", ".join(f"{c} {len(v)}" for c, v in sorted(cls.items())))
        for X in cls.get("neither", []):
            print("  neither:", " ".join(X))
        if n <= 4:
            for X in C:
                print("  all:", classify(X), " ".join(X))
        sys.stdout.flush()
