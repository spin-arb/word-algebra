"""Driver for complete.c: maximisers of sp by order, from the structure lemmas of LOG.md.

Usage: python3 classify.py NMAX
For each N = 3..NMAX, runs complete.c on every (r, s, K) with (r+1) s g(m) = g(N),
m = N - r - s, K over the maximisers of order m found earlier (orders <= 2 by brute force),
reduces the maximisers up to isomorphism and compares them with the predicted stacks.
"""
import itertools
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "complete")


def g(N):
    best = [1] + [0] * N
    for n in range(1, N + 1):
        best[n] = max((r + 1) * s * best[n - r - s] for r in range(n) for s in range(1, n - r + 1))
    return best


def is_assoc(t):
    n = len(t)
    return all(t[t[x][y]][z] == t[x][t[y][z]] for x in range(n) for y in range(n) for z in range(n))


def sp_py(t):
    n = len(t)
    E = sum(1 << e for e in range(n) if t[e][e] == e)
    memo = {}

    def L(P):
        if P in memo:
            return memo[P]
        best = 0
        for x in range(n):
            Q = 1 << x
            for i in range(n):
                if P >> i & 1:
                    Q |= 1 << t[i][x]
            if Q & E:
                continue
            best = max(best, 1 + L(Q))
        memo[P] = best
        return best

    return L(0) + 1


def all_tables(n):
    for flat in itertools.product(range(n), repeat=n * n):
        t = [list(flat[i * n:(i + 1) * n]) for i in range(n)]
        if is_assoc(t):
            yield t


# ---- isomorphism canonical form (partition refinement, then brute force within cells)

def invariants(t):
    n = len(t)
    inv = []
    for x in range(n):
        powers = [x]
        while True:
            y = t[powers[-1]][x]
            if y in powers:
                idx = powers.index(y)
                break
            powers.append(y)
        inv.append((t[x][x] == x, len(powers), idx,
                    len({t[x][y] for y in range(n)}), len({t[y][x] for y in range(n)}),
                    len({t[y][t[x][z]] for y in range(n) for z in range(n)})))
    keys = sorted(set(inv))
    col = [keys.index(v) for v in inv]
    for _ in range(n):
        sig = [(col[x], tuple(sorted((col[y], col[t[x][y]], col[t[y][x]]) for y in range(n))))
               for x in range(n)]
        keys = sorted(set(sig))
        new = [keys.index(v) for v in sig]
        if len(set(new)) == len(set(col)):
            col = new
            break
        col = new
    return col


def canon(t):
    n = len(t)
    col = invariants(t)
    classes = {}
    for x in range(n):
        classes.setdefault(col[x], []).append(x)
    keys = sorted(classes)
    blocks = [classes[k] for k in keys]
    best = None
    for perms in itertools.product(*[itertools.permutations(b) for b in blocks]):
        order = [x for p in perms for x in p]  # new label i -> old element order[i]
        pos = {old: i for i, old in enumerate(order)}
        rel = tuple(tuple(pos[t[order[i]][order[j]]] for j in range(n)) for i in range(n))
        if best is None or rel < best:
            best = rel
    return best


# ---- predicted stacks

def group_on_top(Tt, s):
    """Z_s above T with trivial action; new labels: Z_s first (0 is identity), then T."""
    m = len(Tt)
    n = s + m
    t = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < s and y < s:
                t[x][y] = (x + y) % s
            elif x < s:
                t[x][y] = y
            elif y < s:
                t[x][y] = x
            else:
                t[x][y] = s + Tt[x - s][y - s]
    return t


def identity_of(t):
    n = len(t)
    for u in range(n):
        if all(t[u][x] == x and t[x][u] == x for x in range(n)):
            return u
    return None


def chain_on_top(Tt, r):
    m = len(Tt)
    u = identity_of(Tt)
    assert u is not None
    n = r + m
    t = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            if x < r and y < r:
                k = (x + 1) + (y + 1)
                t[x][y] = k - 1 if k <= r else r + u
            elif x < r:
                t[x][y] = y
            elif y < r:
                t[x][y] = x
            else:
                t[x][y] = r + Tt[x - r][y - r]
    return t


def stack(pairs):
    """pairs read from the top: [(r1, s1), ..., (rk, sk)]."""
    t = None
    for r, s in reversed(pairs):
        t = [[(x + y) % s for y in range(s)] for x in range(s)] if t is None else group_on_top(t, s)
        if r:
            t = chain_on_top(t, r)
    return t


PAIR = {3: [(1, 2)], 4: [(1, 3), (2, 2)], 5: [(2, 3)]}


def optimal_compositions(N):
    gv = g(N)[N]
    out = []

    def rec(rem, acc):
        if rem == 0:
            v = 1
            for c in acc:
                v *= (c + 1) ** 2 // 4
            if v == gv:
                out.append(tuple(acc))
            return
        for c in (3, 4, 5):
            if c <= rem:
                rec(rem - c, acc + [c])

    rec(N, [])
    return out


def predicted(N):
    preds = set()
    for comp in optimal_compositions(N):
        for pairs in itertools.product(*[PAIR[c] for c in comp]):
            t = stack(list(pairs))
            assert is_assoc(t) and sp_py(t) == g(N)[N], pairs
            preds.add(canon(t))
    return preds


def main():
    NMAX = int(sys.argv[1])
    G = g(NMAX)
    maxi = {0: [None]}
    for n in (1, 2):
        tabs = list(all_tables(n))
        best = max(sp_py(t) for t in tabs)
        assert best == G[n]
        maxi[n] = sorted({canon(t) for t in tabs if sp_py(t) == best})
    print(f"order 1: {len(maxi[1])} maximiser class(es); order 2: {len(maxi[2])}")
    report = {}
    for N in range(3, NMAX + 1):
        found = set()
        jobs = 0
        stats = []
        for r in range(0, N):
            for s in range(1, N - r + 1):
                m = N - r - s
                if (r + 1) * s * G[m] != G[N]:
                    continue
                assert s <= 3, "group of order s > 3 would need non-cyclic groups too"
                for K in maxi.get(m, []):
                    jobs += 1
                    inp = f"{N} {r} {s} {m} {G[N]}\n"
                    if K is not None:
                        inp += "\n".join(" ".join(map(str, row)) for row in K) + "\n"
                    out = subprocess.run([BIN], input=inp, capture_output=True, text=True, check=True).stdout
                    for line in out.splitlines():
                        if line.startswith("T "):
                            vals = list(map(int, line.split()[1:]))
                            t = [vals[i * N:(i + 1) * N] for i in range(N)]
                            assert is_assoc(t)
                            assert sp_py(t) == G[N]  # independent sp cross-check
                            found.add(canon(t))
                        elif line.startswith("STAT") or line.startswith("H"):
                            stats.append(f"  (r,s,m)=({r},{s},{m}) {line}")
        preds = predicted(N)
        maxi[N] = sorted(found)
        extra = found - preds
        missing = preds - found
        print(f"N={N} g={G[N]} jobs={jobs} maximiser classes={len(found)} predicted={len(preds)} "
              f"not-stack={len(extra)} missing={len(missing)}")
        for s_ in stats:
            print(s_)
        for t in sorted(extra):
            print("  NON-STACK MAXIMISER:", json.dumps(t))
        report[N] = {"found": len(found), "predicted": len(preds), "extra": len(extra), "missing": len(missing)}
        sys.stdout.flush()
    print("SUMMARY", json.dumps(report))


if __name__ == "__main__":
    main()
