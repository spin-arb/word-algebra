"""Finite checks V1-V6 for Lothaire II ch. 9 (frozen in log.md before the first run).

Computational evidence over k = F_P, P = 2^31 - 1; not proofs.
Run: python3 check.py  (writes nothing; results.txt is its captured output).
"""
from __future__ import annotations

import itertools
import random
import sys

from ncalg import (P, add, primitive_root, commutator, deg, degree_profile, divide, leader,
                   centralizer_upto, mul, omega_cmp, omega_max_root, power,
                   project_powers, scal, span_rank, word, words_upto)

SEED = 20261207
rng = random.Random(SEED)
FAIL = []


def report(name, ok, detail):
    print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAIL.append(name)


def rand_poly(alphabet, dmin, dmax, terms, const=True):
    a = {}
    for _ in range(terms):
        n = rng.randint(dmin, dmax)
        w = tuple(rng.choice(alphabet) for _ in range(n))
        a[w] = rng.randrange(1, P)
    if not const:
        a.pop((), None)
    return {w: c for w, c in a.items() if c}


def poly_in(z, coeffs):
    out = {}
    for i, c in enumerate(coeffs):
        if c:
            out = add(out, scal(c, power(z, i)))
    return out


# ---------------------------------------------------------------- V1
def v1():
    n_inst, n_steps = 0, 0
    ok = True
    for trial in range(400):
        A = [0, 1] if trial % 2 == 0 else [0, 1, 2]
        w = rand_poly(A, 0, 3, rng.randint(1, 3))
        s = rand_poly(A, 1, 3, rng.randint(1, 3), const=False)
        if not w or not s:
            continue
        F = [rng.randrange(P) for _ in range(rng.randint(1, 4))]
        G = [rng.randrange(P) for _ in range(rng.randint(1, 4))]
        u, v = poly_in(s, F), poly_in(s, G)
        if not u or not v:
            continue
        a, b = mul(w, u), mul(w, v)
        # hypothesis: a v = b u with v, u nonzero (common right multiple)
        assert add(mul(a, v), mul(b, u), -1) == {}
        tr = []
        res = divide(a, b, tr)
        n_inst += 1
        n_steps += sum(1 for t in tr if t[0] == "step")
        if res is None:
            ok = False
            print("  V1 non-prefix step", a, b, tr[-1])
            continue
        q, r = res
        if add(a, add(mul(b, q), r), -1) != {} or deg(r) >= deg(b):
            ok = False
    report("V1 Euclidean division (Thm 9.2.1)", ok,
           f"{n_inst} instances a=wF(s), b=wG(s); {n_steps} leader steps, every leader(b) a prefix; a=bq+r, deg r<deg b")
    # hypothesis necessity: a = yx, b = x have no nonzero common right multiple
    a, b = word(1, 0), word(0)
    tr = []
    res = divide(a, b, tr)
    # no q, r with deg r < 1: x q has every word starting with x, yx does not
    report("V1b necessity of the common-multiple hypothesis", res is None and tr[-1][0] == "non-prefix",
           "a=yx, b=x: first leader step fails (x not a prefix of yx); yx not in x k<X> + k")


# ---------------------------------------------------------------- V2
def v2(L=8):
    words = [w for n in range(1, L + 1) for w in itertools.product((0, 1), repeat=n)]
    pairs = viol = 0
    for u in words:
        for v in words:
            if len(u) + len(v) > L + 2:
                continue
            pairs += 1
            cu, cv = omega_cmp(u, v), 0
            uv = u + v
            lo, hi = (u, v) if cu <= 0 else (v, u)
            c1, c2 = omega_cmp(lo, uv), omega_cmp(uv, hi)
            if cu == 0:
                good = c1 == 0 and c2 == 0
            else:
                good = c1 < 0 and c2 < 0
            if not good:
                viol += 1
    report("V2 omega-mediant lemma (proof of Thm 9.4.1)", viol == 0,
           f"{pairs} ordered pairs of nonempty binary words, |u|,|v|<={L}, |u|+|v|<={L+2}: min(u^w,v^w) < (uv)^w < max strictly, equal iff u^w=v^w; violations {viol}")


# ---------------------------------------------------------------- V3
def v3():
    n_sets = n_prod = 0
    ok = True
    for trial in range(150):
        A = [0, 1] if trial % 3 else [0, 1, 2]
        Y = [rand_poly(A, 1, 3, rng.randint(1, 3), const=bool(trial % 2)) for _ in range(rng.randint(1, 3))]
        Y = [y for y in Y if y and deg(y) > 0]
        if not Y:
            continue
        m = omega_max_root(Y)
        n_sets += 1
        nontriv = any(len(w) > 0 for y in Y for w in project_powers(y, m))
        if not nontriv:
            ok = False
        mons = [{(): 1}]
        for k in (1, 2):
            for t in itertools.product(range(len(Y)), repeat=k):
                e = {(): 1}
                for i in t:
                    e = mul(e, Y[i])
                mons.append(e)
        for a in mons:
            for b in mons:
                lhs = project_powers(mul(a, b), m)
                rhs = mul(project_powers(a, m), project_powers(b, m))
                n_prod += 1
                if add(lhs, rhs, -1) != {}:
                    ok = False
    report("V3 omega-maximal projection is a nontrivial homomorphism (Thm 9.4.1)", ok,
           f"{n_sets} random generating sets; f(ab)=f(a)f(b) on {n_prod} products of generator monomials of length <=2 each")
    # control: projecting onto the powers of a root that is not omega-maximal
    fails = tried = 0
    example = None
    for trial in range(150):
        A = [0, 1]
        Y = [rand_poly(A, 1, 3, rng.randint(1, 3), const=False) for _ in range(rng.randint(2, 3))]
        Y = [y for y in Y if y]
        m = omega_max_root(Y)
        roots = {primitive_root(w) for yy in Y for w in yy if w} - {m}
        for r in sorted(roots):
            tried += 1
            bad = None
            for s_ in Y:
                for t_ in Y:
                    if add(project_powers(mul(s_, t_), r), mul(project_powers(s_, r), project_powers(t_, r)), -1) != {}:
                        bad = (s_, t_)
            if bad:
                fails += 1
                example = example or (Y, r)
    report("V3b control: roots that are not omega-maximal", fails > 0,
           f"{tried} (set, non-maximal root) choices; projection not multiplicative on generator pairs in {fails}; first: Y={example[0] if example else None}, root={example[1] if example else None}")


# ---------------------------------------------------------------- V4
def centralizer_check(label, p, alphabet, D, expect_d=None):
    basis = centralizer_upto(p, alphabet, D)
    # Cor 9.1.3: commutative
    comm = all(commutator(a, b) == {} for a, b in itertools.combinations(basis, 2))
    ech = degree_profile(basis)
    degs = sorted(len(leader(e)) for e in ech)
    pos = [d for d in degs if d > 0]
    d = min(pos) if pos else None
    ap = d is not None and degs == list(range(0, D + 1, d))
    dim_ok = d is not None and len(basis) == D // d + 1
    span_ok = False
    if d is not None:
        z = next(e for e in ech if len(leader(e)) == d)
        pw = [power(z, i) for i in range(D // d + 1)]
        span_ok = span_rank(pw + basis) == len(basis) == span_rank(pw)
    ok = comm and ap and dim_ok and span_ok and (expect_d is None or d == expect_d)
    report(f"V4 {label}", ok,
           f"deg p={deg(p)}, D={D}: dim Z<=D={len(basis)}, degrees attained={degs}, d={d}"
           f"{'' if expect_d is None else f' (expected {expect_d})'}; commutative={comm}; powers of one degree-d element span={span_ok}")
    return ok


def v4():
    x, y, zl = 0, 1, 2
    cases = []
    # words: centralizer is k[primitive root]
    for w, root_len in (((0, 1, 0, 1), 2), ((0, 1, 1), 3), ((0, 0, 0), 1), ((0, 1, 0, 1, 0, 1), 2)):
        cases.append((f"word {''.join('xy'[c] for c in w)}", {w: 1}, [0, 1], 8, root_len))
    # homogeneous: (xy+yx)^2 and p = q^3 for q = xy - 2yx
    q = add(word(x, y), scal(-2, word(y, x)))
    cases.append(("homogeneous q^3, q=xy-2yx", power(q, 3), [0, 1], 8, 2))
    cases.append(("homogeneous xy+yx squared", power(add(word(x, y), word(y, x)), 2), [0, 1], 8, 2))
    # inhomogeneous with a hidden generator z: p = z^2 + 3z, z = x + xy
    z = add(word(x), word(x, y))
    cases.append(("p=z^2+3z, z=x+xy", add(power(z, 2), scal(3, z)), [0, 1], 8, 2))
    z = add(add(word(x, y), word(y)), {(): 5})
    cases.append(("p=z^3, z=xy+y+5", power(z, 3), [0, 1], 8, 2))
    # random polynomials, expectation unknown (no expect_d)
    for i in range(6):
        p = rand_poly([0, 1], 1, 3, rng.randint(2, 4))
        if deg(p) > 0:
            cases.append((f"random #{i}", p, [0, 1], 7, None))
    # three letters
    cases.append(("word xzxz on 3 letters", {(0, 2, 0, 2): 1}, [0, 1, 2], 5, 2))
    z = add(word(x, zl), word(y))
    cases.append(("3 letters p=z^2-z, z=xz+y", add(power(z, 2), scal(-1, z)), [0, 1, 2], 5, 2))
    allok = True
    for label, p, A, D, e in cases:
        allok &= centralizer_check(label, p, A, D, e)
    return allok


# ---------------------------------------------------------------- V5
def free_rank_test(Pp, Qq, n):
    """Are the evaluations of all words of length <= n in two letters
    linearly independent?"""
    evals = []
    for k in range(n + 1):
        for t in itertools.product((0, 1), repeat=k):
            e = {(): 1}
            for i in t:
                e = mul(e, Pp if i == 0 else Qq)
            evals.append(e)
    return span_rank(evals) == len(evals), len(evals)


def v5():
    x, y = 0, 1
    pairs = [
        ("x, y", word(x), word(y)),
        ("xy, yx", word(x, y), word(y, x)),
        ("x, xy", word(x), word(x, y)),
        ("xy+y, x", add(word(x, y), word(y)), word(x)),
        ("commuting: z, z^2+z for z=x+xy", add(word(x), word(x, y)),
         add(power(add(word(x), word(x, y)), 2), add(word(x), word(x, y)))),
        ("commuting words: xyxy, xy", word(x, y, x, y), word(x, y)),
    ]
    for i in range(10):
        a = rand_poly([0, 1], 1, 2, rng.randint(1, 3), const=False)
        b = rand_poly([0, 1], 1, 2, rng.randint(1, 3), const=False)
        if a and b:
            pairs.append((f"random #{i}", a, b))
    ok = True
    lines = []
    for label, a, b in pairs:
        comm = commutator(a, b) == {}
        free, nwords = free_rank_test(a, b, 4)
        ok &= (free == (not comm))  # Thm 9.6.1 and the relation uv - vu
        lines.append(f"    {label}: commute={comm}, independent up to length 4={free}")
    report("V5 two-generator freeness (Thm 9.6.1)", ok,
           f"{len(pairs)} pairs; independent ({31} words of length <=4) exactly when PQ != QP")
    print("\n".join(lines))


# ---------------------------------------------------------------- V6
def v6():
    x, y, z = 0, 1, 2
    f = add(word(x, y, x, z), word(x, y))
    g = word(x, y, x)
    h = add(word(z, x, y, x), word(y, x))
    rel = add(mul(f, g), mul(g, h), -1) == {}
    res = divide(f, g)
    div_ok = res is not None and res[0] == word(z) and res[1] == word(x, y)
    fact = (mul(word(x, y), word(x)) == g and mul(word(x), word(y, x)) == g
            and add(h, mul(word(z), g), -1) == word(y, x))
    # sanity: f, g, h generate a non-free subalgebra; relation uv - vw at length 2
    evals = [mul(a, b) for a in (f, g, h) for b in (f, g, h)]
    nonfree = span_rank(evals) < len(evals)
    report("V6 Bergman's example (sec 9.6)", rel and div_ok and fact and nonfree,
           f"fg=gh {rel}; f = g*z + xy with deg 2 < 3 {div_ok}; g=(xy)x=x(yx), h-zg=yx {fact}; products of pairs dependent {nonfree}")


if __name__ == "__main__":
    print(f"k = F_P, P = {P}; seed {SEED}")
    v1()
    v2()
    v3()
    v4()
    v5()
    v6()
    print(f"\n{'ALL PASS' if not FAIL else 'FAILURES: ' + ', '.join(FAIL)}")
    sys.exit(1 if FAIL else 0)
