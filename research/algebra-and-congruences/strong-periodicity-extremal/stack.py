#!/usr/bin/env python3
"""Trivial-action stacking and the strong-periodicity index sp (acow-ms p. 137).

Frozen rule: LOG.md.  Run: python3 -I stack.py PATH_TO_finiteness.py
A stack is a list of layers from the bottom up: ('G', q) is the cyclic group Z_q,
('C', r) the chain a, .., a^r with a^{r+1} the identity of everything below.
Every new layer acts as the identity on everything below it.
"""
import itertools
import importlib.util
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)


def sp(t):
    """Least m such that every m-sequence has an idempotent factor."""
    n = len(t)
    idem = frozenset(x for x in range(n) if t[x][x] == x)
    memo, path = {}, set()

    def f(st):
        if st in memo:
            return memo[st]
        if st in path:
            raise RuntimeError("cycle: infinite avoiding sequence")
        path.add(st)
        b = 0
        for s in range(n):
            nx = frozenset({t[x][s] for x in st} | {s})
            if not nx & idem:
                b = max(b, 1 + f(nx))
        path.discard(st)
        memo[st] = b
        return b

    return 1 + f(frozenset())


def assoc(t):
    r = range(len(t))
    return all(t[t[a][b]][c] == t[a][t[b][c]] for a in r for b in r for c in r)


def identity(t):
    n = len(t)
    for e in range(n):
        if all(t[e][x] == x and t[x][e] == x for x in range(n)):
            return e
    return None


def put_group(t, q):
    """Z_q above T, acting trivially; its identity becomes the identity of the whole."""
    n = len(t)
    N = n + q
    m = [[None] * N for _ in range(N)]
    for x in range(N):
        for y in range(N):
            if x < n and y < n:
                m[x][y] = t[x][y]
            elif x < n:
                m[x][y] = x
            elif y < n:
                m[x][y] = y
            else:
                m[x][y] = n + ((x - n) + (y - n)) % q
    return m


def put_chain(t, r):
    """a, .., a^r above a monoid M, a^{r+1} = 1_M, a acting trivially on M."""
    u = identity(t)
    assert u is not None, "chain needs a monoid below"
    n = len(t)
    N = n + r
    m = [[None] * N for _ in range(N)]
    for x in range(N):
        for y in range(N):
            if x < n and y < n:
                m[x][y] = t[x][y]
            elif x < n:
                m[x][y] = x
            elif y < n:
                m[x][y] = y
            else:
                d = (x - n + 1) + (y - n + 1)
                m[x][y] = n + d - 1 if d <= r else u
    return m


def build(layers):
    t = []
    for kind, k in layers:
        t = put_group(t, k) if kind == "G" else put_chain(t, k)
    return t


def predicted(layers):
    p = 1
    for kind, k in layers:
        p *= k if kind == "G" else k + 1
    return p


def stacks(N):
    """All valid stacks of order N: bottom a group, no chain directly above a chain."""
    out = []

    def rec(rem, acc):
        if rem == 0:
            out.append(tuple(acc))
            return
        for k in range(1, rem + 1):
            rec(rem - k, acc + [("G", k)])
            if acc and acc[-1][0] == "G":
                rec(rem - k, acc + [("C", k)])

    rec(N, [])
    return [s for s in out if s and s[0][0] == "G"]


@lru_cache(None)
def best_product(N):
    return max(predicted(s) for s in stacks(N))


def main(argv):
    spec = importlib.util.spec_from_file_location("finiteness", argv[1])
    fin = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fin)

    print("part A: every stack of order <= 9: associative, sp (two routines) = predicted product")
    fails = 0
    for N in range(1, 10):
        ss = stacks(N)
        for s in ss:
            t = build(s)
            a = assoc(t)
            v = sp(t)
            v2 = fin.sp_inv(fin.Semigroup(t))[0] if N <= 8 else v
            if not (a and v == predicted(s) == v2):
                fails += 1
                print("FAIL", s, a, v, v2, predicted(s))
        b = max(predicted(s) for s in ss)
        arg = [s for s in ss if predicted(s) == b]
        print(f"N={N}: stacks {len(ss)}, best product {b}, floor((N+1)^2/4) = {(N + 1) ** 2 // 4}, attained by {arg}")
    print("part A failures:", fails)

    print("part B: best stack product for N <= 15 (prediction only, from the proved formula)")
    print(" ".join(f"{N}:{best_product(N)}" for N in range(1, 16)))

    print("part C: Z_q (q <= 3) over every semigroup T of order <= 3; chain r <= 3 over every monoid of order <= 4")
    fails = cnt = 0
    for n in range(1, 4):
        for tb in fin.enumerate_semigroups(n):
            T = [list(r) for r in tb]
            s0 = sp(T)
            for q in range(1, 4):
                cnt += 1
                t = put_group(T, q)
                if not (assoc(t) and sp(t) == q * s0):
                    fails += 1
                    print("FAIL G", tb, q)
    for n in range(1, 5):
        for tb in fin.enumerate_semigroups(n):
            T = [list(r) for r in tb]
            if identity(T) is None:
                continue
            s0 = sp(T)
            for r in range(1, 4):
                cnt += 1
                t = put_chain(T, r)
                if not (assoc(t) and sp(t) == (r + 1) * s0):
                    fails += 1
                    print("FAIL C", tb, r)
    print(f"part C: {cnt} cases, failures {fails}")


if __name__ == "__main__":
    main(sys.argv)
