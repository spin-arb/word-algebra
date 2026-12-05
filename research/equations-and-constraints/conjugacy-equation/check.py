#!/usr/bin/env python3
"""Exhaustive finite checks for the canonical parametrisation of xz = zy.

Claims checked (see library/laws/conjugacy-equation.md):
  C1  every (u, v, k) with v nonempty gives a solution (uv, vu, (uv)^k u);
  C2  every solution with x nonempty arises this way, from exactly one (u, v, k);
  C3  inverse formula: k = |z| div |x|, u = prefix of x of length |z| mod |x|;
  C4  counting: for each nonempty x and each m >= 0 exactly one (y, z) with |z| = m,
      namely z = prefix of x^omega of length m and y = rotation of x by m mod |x|;
  C5  transport: for a nonerasing morphism h, canonical parameters of
      (h x, h y, h z) are (h u, h v, k);
  C6  an erasing morphism can break C5 (witness printed);
  C7  reversal: (x, y, z) solution iff (rev y, rev x, rev z) is, with parameters (rev u, rev v, k);
  C8  x = y iff uv = vu (commutation case);
  C9  x empty: solutions are exactly (empty, empty, z) for every z;
  C10 for conjugate x, y in A+ with primitive roots p, q, the set Z(x, y) = {z : xz = zy}
      equals p* u0 = u0 q*, where (u0, v0) is the unique pair with p = u0 v0, q = v0 u0,
      v0 nonempty; so Z(x, y) meets A^m iff m = |u0| mod |p|, in one word.
Only the standard library is used. Exit status 0 iff every check passes.
"""
import itertools, random, sys

def words(alpha, n):
    return (''.join(t) for t in itertools.product(alpha, repeat=n))

def param(u, v, k):
    return (u + v, v + u, (u + v) * k + u)

def inverse(x, y, z):
    n = len(x); k, r = divmod(len(z), n)
    return (x[:r], x[r:], k)

def rev(w):
    return w[::-1]

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

def run(alpha, N, M):
    count = 0
    sols = set()
    for n in range(0, N + 1):
        for x in words(alpha, n):
            for m in range(0, M + 1):
                found = [(y, z) for z in words(alpha, m) for y in words(alpha, n) if x + z == z + y]
                for y, z in found:
                    sols.add((x, y, z))
                if n == 0:
                    check(len(found) == len(alpha) ** m, f"C9 count x=eps m={m}")
                    check(all(y == '' for y, _ in found), "C9 y")
                    continue
                # C4
                check(len(found) == 1, f"C4 x={x} m={m} found={found}")
                xw = x * (m // n + 1)
                r = m % n
                check(found == [(x[r:] + x[:r], xw[:m])], f"C4 formula x={x} m={m}")
                for y, z in found:
                    u, v, k = inverse(x, y, z)
                    check(len(v) > 0, "C3 v nonempty")
                    check(param(u, v, k) == (x, y, z), f"C2/C3 x={x} y={y} z={z}")
                    # C8
                    check((x == y) == (u + v == v + u), f"C8 {x} {y}")
                    # C7: reversal maps to (rev y, rev x, rev z)
                    X, Y, Z = rev(y), rev(x), rev(z)
                    check(X + Z == Z + Y, "C7 solution")
                    U, V, K = inverse(X, Y, Z)
                    check((U, V, K) == (rev(u), rev(v), k), f"C7 params {x},{y},{z} -> {(U,V,K)} vs {(rev(u),rev(v),k)}")
                    count += 1
    # C1 and C2 uniqueness: injectivity of param on the bounded domain
    seen = {}
    for a in range(0, N + 1):
        for b in range(1, N + 1 - a):
            for u in words(alpha, a):
                for v in words(alpha, b):
                    for k in range(0, M + 1):
                        x, y, z = param(u, v, k)
                        check(x + z == z + y, "C1")
                        if len(z) <= M:
                            key = (x, y, z)
                            check(key not in seen, f"C2 injectivity {key} from {seen.get(key)} and {(u,v,k)}")
                            seen[key] = (u, v, k)
    nonempty = {s for s in sols if s[0]}
    check(set(seen) == nonempty, f"C2 image mismatch {len(seen)} vs {len(nonempty)}")
    return count

def root(w):
    for d in range(1, len(w) + 1):
        if len(w) % d == 0 and w[:d] * (len(w) // d) == w:
            return w[:d]

def coset_checks(alpha, N, M):
    for n in range(1, N + 1):
        for x in words(alpha, n):
            p = root(x)
            for y in set(x[i:] + x[:i] for i in range(n)):
                q = root(y)
                pairs = [(p[:i], p[i:]) for i in range(len(p)) if p[i:] + p[:i] == q]
                check(len(pairs) == 1, f"C10 unique pair {x} {y} {pairs}")
                u0, v0 = pairs[0]
                Z = {z for m in range(M + 1) for z in words(alpha, m) if x + z == z + y}
                P = {p * i + u0 for i in range(M + 1) if len(p) * i + len(u0) <= M}
                Q = {u0 + q * i for i in range(M + 1) if len(q) * i + len(u0) <= M}
                check(Z == P == Q, f"C10 coset {x} {y}")
            # non-conjugate y: no solution
            for y in words(alpha, n):
                if y not in set(x[i:] + x[:i] for i in range(n)):
                    check(all(x + z != z + y for m in range(M + 1) for z in words(alpha, m)), f"C10 nonconj {x} {y}")

def morphism_checks(alpha, N, M, trials, rng):
    erasing_witness = None
    for t in range(trials):
        # random morphism alpha -> {a,b}*, nonerasing or not
        nonerasing = t % 2 == 0
        lo = 1 if nonerasing else 0
        h = {c: ''.join(rng.choice('ab') for _ in range(rng.randint(lo, 3))) for c in alpha}
        H = lambda w: ''.join(h[c] for c in w)
        for n in range(1, N + 1):
            for x in words(alpha, n):
                m = rng.randint(0, M)
                u, v, k = inverse(x, None, (x * (m // n + 1))[:m])
                y, z = v + u, (u + v) * k + u
                hx, hy, hz = H(x), H(y), H(z)
                check(hx + hz == hz + hy, "C5 image is a solution")
                if not hx:
                    continue
                got = inverse(hx, hy, hz)
                if nonerasing:
                    check(got == (H(u), H(v), k), f"C5 h={h} x={x} z={z}")
                elif got != (H(u), H(v), k) and erasing_witness is None:
                    erasing_witness = (h, x, y, z, (u, v, k), got)
    check(erasing_witness is not None, "C6 no erasing witness found")
    return erasing_witness

if __name__ == '__main__':
    rng = random.Random(20261205)
    total = 0
    for alpha, N, M in [('ab', 7, 9), ('abc', 4, 6)]:
        total += run(alpha, N, M)
        print(f"alphabet {alpha}: |x|<= {N}, |z| <= {M}: checks done")
    coset_checks('ab', 6, 8); coset_checks('abc', 3, 6)
    print("C10 coset checks done")
    w = morphism_checks('abc', 5, 8, 200, rng)
    print("C6 erasing witness:", w)
    # the specific minimal erasing witness used in the record
    h = {'a': 'a', 'b': ''}
    H = lambda s: ''.join(h[c] for c in s)
    x, y, z = 'ab', 'ba', 'a'          # u = 'a', v = 'b', k = 0
    print("record witness:", (H(x), H(y), H(z)), "canonical", inverse(H(x), H(y), H(z)), "image of params", (H('a'), H('b'), 0))
    check(inverse(H(x), H(y), H(z)) != (H('a'), H('b'), 0), "C6 record witness")
    print(f"solutions with nonempty x examined: {total}")
    if fails:
        print("FAILURES", len(fails)); print('\n'.join(fails[:20])); sys.exit(1)
    print("ALL CHECKS PASS")
