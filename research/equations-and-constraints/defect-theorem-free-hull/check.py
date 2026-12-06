"""Checks for the free-hull record.  Run: python3 -I check.py  (standard library only, deterministic).

Independent references (do not reuse hull.py's search):
- sp_is_code: the classical Sardinas-Patterson set iteration U_1 = Y^-1 Y - {1}, U_{n+1} = Y^-1 U_n u U_n^-1 Y.
- brute_hull: among all codes C made of factors of X with Card C <= Card X and X in C*, the unique one
  whose C* is contained in every other such C'* (acow Prop 6.2.2 / 6.2.11 guarantee the hull base
  consists of factors of X and has at most Card X elements).
"""
import itertools
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hull import (apply_morphism, completion, defect_step, dependency_components, factorise,  # noqa
                  free_hull, hull_factorisation, is_code, rank)

FAIL = []


def ok(cond, label):
    if not cond:
        FAIL.append(label)
        if len(FAIL) < 20:
            print("FAIL", label)


def words(alpha, maxlen, minlen=1):
    for n in range(minlen, maxlen + 1):
        for t in itertools.product(alpha, repeat=n):
            yield "".join(t)


def left_quot(U, V):
    return {v[len(u):] for u in U for v in V if v.startswith(u)}


def sp_is_code(Y):
    Y = set(Y)
    U = left_quot(Y, Y) - {""}
    seen = set()
    while True:
        if "" in U:
            return False
        key = frozenset(U)
        if key in seen or not U:
            return True
        seen.add(key)
        U = left_quot(Y, U) | left_quot(U, Y)


def in_star(x, C):
    return len(factorise(x, C)) > 0


def factors(X):
    return {x[i:j] for x in X for i in range(len(x)) for j in range(i + 1, len(x) + 1)}


def brute_hull(X):
    F = sorted(factors(X), key=lambda s: (len(s), s))
    cands = []
    for k in range(1, len(X) + 1):
        for C in itertools.combinations(F, k):
            if all(in_star(x, C) for x in X) and sp_is_code(C):
                cands.append(frozenset(C))
    mins = [C for C in cands if all(all(in_star(c, D) for c in C) for D in cands)]
    assert len(mins) == 1, (X, mins)
    return mins[0]


def lg(X):
    return sum(len(x) for x in X)


def alph(X):
    return set("".join(X))


# ---------------------------------------------------------------- H1, H2 on the exhaustive range
def check_core(X):
    X = frozenset(X)
    Y, trace = free_hull(X)
    ok(sp_is_code(Y), ("hull output not a code", X, Y))
    ok(is_code(X) == sp_is_code(X), ("decision disagrees with SP", X))
    ok(Y == brute_hull(X), ("hull != brute hull", X, Y))
    ok(len(trace) <= lg(X) - len(alph(X)), ("step bound", X, len(trace)))
    # certificates: each step is a genuine relation and w is a factor
    cur = set(X)
    for (y, y2, w, q, r) in trace:
        ok(y in cur and y2 in cur and y2 == y + w and w != "", ("cert shape", X))
        ok(all(t in cur for t in q + r), ("cert alphabet", X))
        ok(y + "".join(r) == y2 + "".join(q), ("cert relation", X))
        cur.discard(y2)
        cur.add(w)
    # defect theorem and acow 6.2.2 / 6.2.3
    if not sp_is_code(X):
        ok(len(Y) <= len(X) - 1, ("defect", X))
    first = {factorise(x, Y)[0][0] for x in X}
    ok(first == set(Y), ("First_Y(X) != Y", X))
    comps = dependency_components(X)
    ok(len(Y) <= len(comps), ("6.2.3", X))
    # H3: hull factorisation
    Yb, phi, Z = hull_factorisation(X)
    ok({apply_morphism(phi, z) for z in Z} == set(X), ("X != phi(Z)", X))
    Bz, _ = free_hull(Z)
    ok(Bz == frozenset(phi), ("Z not hull-full", X, Z, Bz))
    return Y, comps, trace


def iter_sets():
    W4 = list(words("ab", 4))
    for k in (1, 2, 3):
        for X in itertools.combinations(W4, k):
            yield X
    W3 = list(words("ab", 3))
    for X in itertools.combinations(W3, 4):
        yield X


def main():
    n = 0
    strict = []          # H5: Card Y < c(X)
    nonmono = []         # H5: c(G_Y) increases along a flattening step
    stats = {"codes": 0, "noncodes": 0}
    for X in iter_sets():
        n += 1
        Y, comps, trace = check_core(X)
        stats["codes" if not trace else "noncodes"] += 1
        if len(Y) < len(comps):
            strict.append((X, len(Y), len(comps)))
        cur = set(X)
        cprev = len(dependency_components(cur))
        for (y, y2, w, q, r) in trace:
            cur.discard(y2)
            cur.add(w)
            c = len(dependency_components(cur))
            if c > cprev:
                nonmono.append((X, cprev, c))
            cprev = c
    print("exhaustive sets over {a,b}:", n, stats)
    strict.sort(key=lambda t: (lg(t[0]), len(t[0]), t[0]))
    print("H5 strict Card Y < c(X):", len(strict), "minimal by Lg:", strict[:3])
    by_card = sorted(strict, key=lambda t: (len(t[0]), lg(t[0]), t[0]))
    print("H5 strict, minimal by cardinality:", by_card[:3])
    print("H5 c(G) increases along a flattening step:", len(nonmono), nonmono[:3])

    # random three-letter sets
    rng = random.Random(20261206)
    W = list(words("abc", 4))
    for _ in range(2000):
        X = rng.sample(W, rng.randint(2, 4))
        check_core(X)
    print("random {a,b,c} sets: 2000 checked")

    # H4 transport along morphisms
    rng = random.Random(7)
    inj_fail = None
    for t in range(300):
        theta = {c: "".join(rng.choice("ab") for _ in range(rng.randint(0, 3))) for c in "ab"}
        X = rng.sample(list(words("ab", 3)), rng.randint(1, 3))
        HX, _ = free_hull(X)
        tX = {apply_morphism(theta, x) for x in X} - {""}
        tHX = {apply_morphism(theta, y) for y in HX} - {""}
        A = free_hull(tX)[0] if tX else frozenset()
        B = free_hull(tHX)[0] if tHX else frozenset()
        ok(A == B, ("H(tX) != H(t H X)", theta, X))
        injective = "" not in theta.values() and theta["a"] != theta["b"] and sp_is_code(theta.values())
        if injective:
            # theta(H(X)) is generated by theta(Y); it equals H(theta X) iff theta(Y) is the base
            ok(A == frozenset(tHX), ("injective transport", theta, X))
        elif A != frozenset(tHX) and inj_fail is None:
            inj_fail = (theta, X, sorted(HX), sorted(tHX), sorted(A))
    print("H4 morphisms: 300 checked; non-injective counterexample to theta.H = H.theta:", inj_fail)

    # H3 converse: Y o Z with Y a code and Z hull-full has hull base Y
    rng = random.Random(11)
    done = 0
    while done < 300:
        Yc = rng.sample(list(words("ab", 3)), rng.randint(1, 3))
        if not sp_is_code(Yc):
            continue
        B = "xyz"[:len(Yc)]
        pool = list(words(B, 3))
        Z = set(rng.sample(pool, rng.randint(1, min(4, len(pool)))))
        if free_hull(Z)[0] != frozenset(B):
            continue
        phi = dict(zip(B, Yc))
        X = {apply_morphism(phi, z) for z in Z}
        ok(free_hull(X)[0] == frozenset(Yc), ("converse H3", Yc, Z))
        # a hull-full code is the alphabet itself
        if sp_is_code(Z):
            ok(set(Z) == set(B), ("hull-full code not alphabet", Z))
        done += 1
    print("H3 converse: 300 composed sets checked")

    # H6 rank laws on pairs of small sets
    mono = sub = None
    W = list(words("ab", 3))
    rng = random.Random(3)
    for _ in range(3000):
        X1 = set(rng.sample(W, rng.randint(1, 3)))
        X2 = set(rng.sample(W, rng.randint(1, 3)))
        U = X1 | X2
        ok(rank(U) <= rank(X1) + rank(X2), ("subadditive", X1, X2))
        if X1 <= U and rank(X1) > rank(U) and mono is None:
            mono = (sorted(X1), rank(X1), sorted(U), rank(U))
        I = X1 & X2
        rI = rank(I) if I else 0
        if rank(U) + rI > rank(X1) + rank(X2) and sub is None:
            sub = (sorted(X1), sorted(X2), rank(U), rI, rank(X1), rank(X2))
    print("H6 monotonicity counterexample:", mono)
    print("H6 submodularity counterexample:", sub)

    # H6 explicit submodularity counterexample: I = {aa,ab,ba,bb}, X1 = I + {a}, X2 = I + {b}
    I = {"aa", "ab", "ba", "bb"}
    r_u, r_i, r1, r2 = rank(I | {"a", "b"}), rank(I), rank(I | {"a"}), rank(I | {"b"})
    ok((r_u, r_i, r1, r2) == (2, 4, 2, 2), ("submodularity witness", r_u, r_i, r1, r2))
    print("H6 submodularity fails: r(U) + r(I) = %d > r(X1) + r(X2) = %d" % (r_u + r_i, r1 + r2))

    # H7 conjugacy hull: x = uv, y = vu, z = (uv)^k u canonical (v != ''), X = {x, y, z} - {''}.
    # Claim: hull base is {u, v} if uv != vu; else u = t^i, v = t^j (t primitive) and the base is
    # {t^gcd(i, j)} (gcd(0, j) = j).  (First frozen expectation "{primitive root of x}" was wrong
    # for the commuting case, e.g. u = v = aa: hull of {aaaa, aa} is {aa}; see log.)
    def proot(x):
        n = len(x)
        for d in range(1, n + 1):
            if n % d == 0 and x[:d] * (n // d) == x:
                return x[:d]
    cnt = 0
    for u in words("ab", 3, 0):
        for v in words("ab", 3):
            for k in range(3):
                x, y, z = u + v, v + u, (u + v) * k + u
                X = {x, y, z} - {""}
                if u + v != v + u:
                    exp = frozenset({u, v})
                else:
                    t = proot(x)
                    g = math.gcd(len(u) // len(t), len(v) // len(t))
                    exp = frozenset({t * g})
                ok(free_hull(X)[0] == exp, ("conjugacy hull", u, v, k))
                cnt += 1
    print("H7 conjugacy hull: %d canonical triples checked" % cnt)

    # Card X <= 3 implies Card Y = c(X) (proved); exhaustive range already shows no strict case below card 4

    # minimal non-injective witness: X = {a, b}, theta(a) = aa, theta(b) = aaa
    th = {"a": "aa", "b": "aaa"}
    ok(free_hull(["a", "b"])[0] == frozenset({"a", "b"}), "hull {a,b}")
    ok(free_hull(["aa", "aaa"])[0] == frozenset({"a"}), "H(theta X) = a*")
    ok(sp_is_code(["aa", "aaa"]) is False, "theta(H X) = {aa,aaa}* is not free")

    # source examples
    ok(not sp_is_code(["a", "ab", "ba"]) and free_hull(["a", "ab", "ba"])[0] == frozenset({"a", "b"}),
       "cow Ex 1.2.2 / acow Ex 6.1.1 Y")
    ok(sp_is_code(["aa", "ba", "baa", "bb", "bba"]), "cow Ex 1.2.2 Z is a code")
    ok(len(dependency_components(["a", "ab", "ba"])) == 2, "acow Ex 6.1.1 two components")
    ok(free_hull(["a", "abc", "abcbc"])[0] == frozenset({"a", "abc", "abcbc"}), "acow Ex 6.2.8 code")

    print("ALL CHECKS PASS" if not FAIL else "FAILURES: %d" % len(FAIL))


if __name__ == "__main__":
    main()
