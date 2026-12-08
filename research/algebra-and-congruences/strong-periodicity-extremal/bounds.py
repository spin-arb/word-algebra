#!/usr/bin/env python3
"""Check the two proved upper bounds on sp (LOG.md, record) on every semigroup of order <= 5.

(1) ideal inequality: sp(S) <= sp(I) * sp(S/I) for every ideal I of S (S/I the Rees quotient);
(2) J-class bound: sp(S) <= 2^(number of non-regular J-classes) * prod over regular J of (|J| - |E(J)| + 1).
Run: python3 -I bounds.py PATH_TO_finiteness.py PATH_TO_stack.py
"""
import importlib.util
import itertools
import sys


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ideals(t):
    n = len(t)
    out = []
    for r in range(1, n + 1):
        for c in itertools.combinations(range(n), r):
            A = set(c)
            if all(t[a][x] in A and t[x][a] in A for a in A for x in range(n)):
                out.append(sorted(A))
    return out


def restrict(t, A):
    ix = {a: i for i, a in enumerate(A)}
    return [[ix[t[a][b]] for b in A] for a in A]


def rees(t, A):
    B = [x for x in range(len(t)) if x not in A]
    ix = {b: i for i, b in enumerate(B)}
    z = len(B)

    def m(x, y):
        if x == z or y == z:
            return z
        p = t[B[x]][B[y]]
        return ix.get(p, z)

    return [[m(x, y) for y in range(z + 1)] for x in range(z + 1)]


def jbound(t):
    n = len(t)
    ideal = []
    for x in range(n):
        J = {x} | {t[x][y] for y in range(n)} | {t[y][x] for y in range(n)}
        J |= {t[t[y][x]][z] for y in range(n) for z in range(n)}
        ideal.append(frozenset(J))
    classes = {}
    for x in range(n):
        classes.setdefault(ideal[x], []).append(x)
    b = 1
    for J in classes.values():
        e = sum(1 for x in J if t[x][x] == x)
        b *= (len(J) - e + 1) if e else 2
    return b, len(classes)


def rbound(t):
    """Recursive bound of LOG.md addendum 2: (|T - I| + 1)(|J| - |E(J)| + 1) rbound(I - J)."""
    n = len(t)
    if n == 0:
        return 1
    U = range(n)
    E = [e for e in U if t[e][e] == e]
    one = lambda x: [x] + [t[y][x] for y in U]
    I = set()
    for e in E:
        for a in one(e):
            I.add(a)
            I.update(t[a][y] for y in U)
    top = n - len(I) + 1
    jid = {}
    for x in U:
        J = {x} | {t[x][y] for y in U} | {t[y][x] for y in U} | {t[t[y][x]][z] for y in U for z in U}
        jid[x] = frozenset(J)
    # maximal J-class inside I: a J-class whose principal ideal is not strictly inside another's (within I)
    cands = [x for x in I if not any(jid[x] < jid[y] for y in I)]
    x0 = cands[0]
    J = {y for y in I if jid[y] == jid[x0]}
    eJ = sum(1 for y in J if t[y][y] == y)
    assert eJ >= 1, "maximal J-class of I without idempotent"
    rest = sorted(I - J)
    R = set(rest)
    assert all(t[a][y] in R and t[y][a] in R for a in R for y in U), "I - J not an ideal"
    return top * (len(J) - eJ + 1) * rbound(restrict(t, rest))


def g_table(M):
    g = [1] + [0] * M
    for N in range(1, M + 1):
        g[N] = max((r + 1) * s * g[N - r - s] for r in range(N) for s in range(1, N - r + 1))
    return g


def main(argv):
    fin = load("finiteness", argv[1])
    st = load("stack", argv[2])
    sp = st.sp
    fail1 = fail2 = npairs = 0
    tight2 = {}
    for n in range(1, 6):
        _, reps = fin.iso_classes(n)
        for tb in reps:
            t = [list(r) for r in tb]
            s = sp(t)
            for A in ideals(t):
                npairs += 1
                if s > sp(restrict(t, A)) * sp(rees(t, A)):
                    fail1 += 1
                    print("FAIL ideal", tb, A)
            b, _ = jbound(t)
            if s > b:
                fail2 += 1
                print("FAIL jbound", tb, s, b)
            if s == b:
                tight2[n] = tight2.get(n, 0) + 1
        print(f"order {n}: classes {len(reps)}; cumulative ideal pairs {npairs}; failures ideal {fail1}, jbound {fail2}; jbound tight in {tight2.get(n, 0)} classes")
    print("part 3 (addendum 2): recursive bound on every class of order <= 5; g(N) closed form for N <= 200")
    g = g_table(200)
    f3 = 0
    for n in range(1, 6):
        _, reps = fin.iso_classes(n)
        tight = 0
        for tb in reps:
            t = [list(r) for r in tb]
            s, b = sp(t), rbound(t)
            if not s <= b <= g[n]:
                f3 += 1
                print("FAIL rbound", tb, s, b, g[n])
            tight += s == b
        print(f"  order {n}: sp <= rbound <= g({n}) = {g[n]} on all {len(reps)} classes unless failures above; rbound tight in {tight}")
    cf = all(g[N] == (4 ** (N // 3) if N % 3 == 0 else 6 * 4 ** (N // 3 - 1) if N % 3 == 1 else 9 * 4 ** (N // 3 - 1)) for N in range(3, 201))
    print(f"  g(1..15) = {g[1:16]}; closed form holds for 3 <= N <= 200: {cf}; part 3 failures {f3}")
    print("stacks of order <= 9: J-class bound vs sp")
    for N in range(1, 10):
        worst = 0
        for s_ in st.stacks(N):
            t = st.build(s_)
            b, _ = jbound(t)
            v = st.predicted(s_)
            if v > b:
                print("FAIL stack jbound", s_)
            worst = max(worst, b / v)
        print(f"  N={N}: max bound/sp over stacks {worst:.3f}")


if __name__ == "__main__":
    main(sys.argv)
