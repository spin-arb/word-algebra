"""Exhaustive verification on the frozen domain D (log.md section 0).  Prints a summary; exits 1 on
any failure.  Usage: python3 verify_all.py [--quick]"""
import random
import sys
from collections import Counter, deque
from itertools import combinations, product

from hulls import (END, _replay, _starts, _succ, check_certificate, comb_rank, delay_ambiguous,
                   factorisations, finite_witness, hull, is_code, is_omega_code, oracle_hull, rev,
                   sp_is_code, sp_is_omega_code)

MODES = ["free", "omega", "zeta", "ru"]


def words(alpha, maxlen):
    return ["".join(p) for n in range(1, maxlen + 1) for p in product(alpha, repeat=n)]


def domain(quick=False):
    doms = [("ab", 3, 4), ("ab", 4, 3), ("abc", 2, 3)]
    if quick:
        doms = [("ab", 3, 3), ("abc", 2, 2)]
    for alpha, L, K in doms:
        W = words(alpha, L)
        for k in range(1, K + 1):
            for X in combinations(W, k):
                yield (alpha, L, K), list(X)


def reach_end_from(X, st):
    seen = {st}
    q = deque([(st, [])])
    while q:
        s, mv = q.popleft()
        for z, nx in _succ(X, s):
            if nx == END:
                return mv + [(s, z)]
            if nx not in seen:
                seen.add(nx)
                q.append((nx, mv + [(s, z)]))
    return None


def dep_components(X):
    """Connected components of the dependency graph G_X (acow Prop. 6.2.3): x ~ x' iff
    x X* meets x' X*, i.e. iff x = x' or the start state of (x, x') reaches a finite meeting."""
    X = sorted(set(X))
    parent = {x: x for x in X}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for (x, y), st in _starts(X):
        if reach_end_from(X, st) is not None:
            parent[find(x)] = find(y)
    return len({find(x) for x in X})


def random_free_chooser(rng):
    def choose(S, mode):
        S = sorted(S)
        opts = []
        for pair, st in _starts(S):
            mv = reach_end_from(S, st)
            if mv is not None:
                opts.append((pair, mv))
        if not opts:
            return None
        pair, mv = rng.choice(opts)
        F0, F1 = _replay(pair, mv)
        x, y = F0[0], F1[0]
        return {"kind": "stab-finite", "x": x, "u": y, "w": x[len(y):], "v": F0[1:], "wv": F1[1:]}
    return choose


def first_factor(x, Y):
    f = factorisations(x, Y, 2)
    assert len(f) == 1
    return f[0][0], f[0][-1], set(f[0])


def main():
    quick = "--quick" in sys.argv
    rng = random.Random(20261206)
    fails = []
    stats = Counter()
    patterns = Counter()
    zeta_vs_ru = Counter()
    first_ru_fail = None
    strict_examples = {}
    for dom, X in domain(quick):
        stats["sets"] += 1
        c1, c2 = is_code(X), sp_is_code(X)
        if c1 != c2:
            fails.append(("code-tests", X))
        o1 = is_omega_code(X)
        o2 = sp_is_omega_code(X)
        if o1 != o2:
            fails.append(("omega-tests", X))
        if c1 and not o1 and len(X) <= 3 and not delay_ambiguous(X, 2):
            fails.append(("delay-spot", X))
        Ys = {}
        for m in MODES:
            Y, steps = hull(X, m)
            ok, msg = check_certificate(X, m, steps, Y)
            if not ok:
                fails.append(("cert-" + m, X, msg))
            if oracle_hull(X, m) != Y:
                fails.append(("oracle-" + m, X, Y))
            Ys[m] = Y
            stats["steps-" + m] += len(steps)
        r = comb_rank(X)
        n = len(X)
        ru, ro, rz, rf = (len(Ys[m]) for m in ["ru", "omega", "zeta", "free"])
        if not (r <= ru <= ro <= rf <= n):
            fails.append(("chain", X, (r, ru, ro, rf, n)))
        if not (rz <= ro):
            fails.append(("zeta<=omega", X))
        zeta_vs_ru[(rz > ru) - (rz < ru)] += 1
        patterns[tuple(b - a for a, b in [(r, ru), (ru, ro), (ro, rf), (rf, n)])] += 1
        key = tuple((a < b) for a, b in [(r, ru), (ru, ro), (ro, rf), (rf, n)])
        lg = sum(map(len, X))
        if key not in strict_examples or lg < strict_examples[key][0]:
            strict_examples[key] = (lg, X, (r, ru, ro, rf, n))
        # First / Last / Alph properties
        for m in ["free", "omega", "zeta"]:
            Y = Ys[m]
            firsts = {first_factor(x, Y)[0] for x in X}
            if firsts != set(Y):
                fails.append(("first-" + m, X))
        Yz = Ys["zeta"]
        if {first_factor(x, Yz)[1] for x in X} != set(Yz):
            fails.append(("last-zeta", X))
        Yu = Ys["ru"]
        alph = set().union(*(first_factor(x, Yu)[2] for x in X))
        if alph != set(Yu):
            fails.append(("alph-ru", X))
        if {first_factor(x, Yu)[0] for x in X} != set(Yu):
            stats["ru-first-not-surjective"] += 1
            if first_ru_fail is None or lg < sum(map(len, first_ru_fail)):
                first_ru_fail = X
        # defect statements
        if not c1:
            stats["noncode"] += 1
            if rf > n - 1:
                fails.append(("defect-free", X))
            if rf > dep_components(X):
                fails.append(("prop623", X))
            if dep_components(X) == rf:
                stats["prop623-tight"] += 1
        if not o1 and ro > n - 1:
            fails.append(("defect-omega", X))
        Xr = [rev(x) for x in X]
        if not (o1 and is_omega_code(Xr)) and rz > n - 1:
            fails.append(("defect-zeta", X))
        if c1 and not o1 and not is_omega_code(Xr):
            stats["thm634-cases"] += 1
            if rz > n - 2:
                fails.append(("thm634", X))
        # order independence (free hull) under random witness choice
        if not c1:
            Y2, st2 = hull(X, "free", choose=random_free_chooser(rng))
            if Y2 != Ys["free"] or not check_certificate(X, "free", st2, Y2)[0]:
                fails.append(("order", X))
    print("sets checked:", stats["sets"])
    for k in sorted(stats):
        print(f"  {k}: {stats[k]}")
    print("gap patterns (r_u-r, r_w-r_u, r_f-r_w, Card-r_f) -> count:")
    for k, v in sorted(patterns.items()):
        print("  ", k, v)
    print("zeta rank vs ru rank (-1 less, 0 equal, 1 greater):", dict(zeta_vs_ru))
    print("ru First not surjective, shortest:", first_ru_fail)
    print("shortest example per strictness pattern (r<r_u, r_u<r_w, r_w<r_f, r_f<Card):")
    for k, v in sorted(strict_examples.items()):
        print("  ", k, v)
    if fails:
        print("FAILURES", len(fails))
        for f in fails[:30]:
            print("  ", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
