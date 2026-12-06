"""Independent second-reader checks for library/constructions/period-history-observation-bases.md.

Written without reading or importing the original observations.py / check.py.
Period sets come from the definition: p in P_i(x) iff x[j] == x[j+p] for all
0 <= j < i-p (positions 0-based here; the record is 1-based).  Every check
prints a labelled line; any failure raises AssertionError.
"""
from itertools import product
from math import ceil, log2
import sys


def periods(x, i):
    """Positive periods of the length-i prefix of x, by definition."""
    return frozenset(p for p in range(1, i + 1)
                     if all(x[j] == x[j + p] for j in range(i - p)))


def history(x):
    """Tuple indexed by prefix length 0..n (entries 0 and 1 trivial)."""
    return tuple(periods(x, i) for i in range(len(x) + 1))


def normalised(n):
    if n == 0:
        return [()]
    return [(0,) + t for t in product((0, 1), repeat=n - 1)]


def flip(x, k):  # k is 1-based
    y = list(x)
    y[k - 1] ^= 1
    return tuple(y)


# ---------------------------------------------------------------- decoder (A3), re-implemented from the record's prose
def decode(n, obs):
    """obs: dict i -> frozenset for selected i in 1..n.  Returns all normalised completions."""
    out = []
    if n == 0:
        return [()]

    def rec(prefix, P):
        i = len(prefix)
        if i == n:
            out.append(tuple(prefix))
            return
        j = i + 1  # next position, 1-based
        if j == 1:
            letters = (0,)
        elif j in obs:
            letters = (0,) if (j - 1) in obs[j] else (1,)
        else:
            letters = (0, 1)
        for a in letters:
            prefix.append(a)
            Q = frozenset({j} | {p for p in P if prefix[j - p - 1] == a})
            if j not in obs or obs[j] == Q:
                rec(prefix, Q)
            prefix.pop()

    rec([], frozenset())
    return out


def three_conditions(x, k, i, p):
    """Record's criterion: flipping x_k changes membership of p in P_i (1 <= p < i, k <= i)."""
    nbrs = [m for m in (k - p, k + p) if 1 <= m <= i]
    if not nbrs:
        return False
    for j in range(1, i - p + 1):  # edge j -- j+p, 1-based
        if j == k or j + p == k:
            continue
        if x[j - 1] != x[j + p - 1]:
            return False
    return len({x[m - 1] for m in nbrs}) == 1


def main():
    stats = {}

    # A1 diagonal rule, A2 fibre bound, A3 decoder vs definition
    fibres = 0
    for n in range(0, 11):
        W = normalised(n)
        H = {w: history(w) for w in W}
        for w in W:
            for i in range(2, n + 1):
                assert ((i - 1) in H[w][i]) == (w[i - 1] == w[0]), ("A1", w, i)
        L = list(range(2, n + 1))
        for mask in range(1 << len(L)):
            S = [L[t] for t in range(len(L)) if mask >> t & 1]
            e = len(L) - len(S)
            groups = {}
            for w in W:
                groups.setdefault(tuple(H[w][i] for i in S), []).append(w)
            for key, ws in groups.items():
                fibres += 1
                assert len(ws) <= 2 ** e, ("A2", n, S)
            if not S:
                assert len(groups) == 1 and len(W) == 2 ** e, ("A2 attained", n)
            if n <= 9:
                for key, ws in groups.items():
                    obs = dict(zip(S, key))
                    if mask % 3 == 0:
                        obs[1] = frozenset({1}) if n >= 1 else frozenset()
                    assert sorted(decode(n, obs)) == sorted(ws), ("A3", n, S)
        # unrealisable inputs must give empty fibres
        if n >= 3:
            assert decode(n, {n: frozenset({n - 1})}) == []  # missing the length itself
            assert decode(n, {2: frozenset({2}), 3: frozenset({1, 2, 3})}) == []  # 01? cannot have period 1
    stats["A1-A3 fibres (n<=10; decoder n<=9)"] = fibres

    # A4 single-flip criterion; A6/A7
    flips = 0
    for n in range(1, 13):
        for w in normalised(n):
            for k in range(1, n + 1):
                y = flip(w, k)
                for i in range(k, n + 1):
                    Pw, Py = periods(w, i), periods(y, i)
                    for p in range(1, i):
                        flips += 1
                        changed = (p in Pw) != (p in Py)
                        assert changed == three_conditions(w, k, i, p), ("A4", w, k, i, p)
                        both = (p in Pw) and (p in Py)
                        if p in Pw and (k - p >= 1 or k + p <= i):
                            assert p not in Py, ("A6", w, k, i, p)
                        if both:
                            assert p > max(k - 1, i - k), ("A7", w, k, i, p)
                            assert i - p < min(k, i - k + 1), ("A7 border", w, k, i, p)
                        if p in Pw and p > max(k - 1, i - k):
                            assert both, ("A7 converse when present", w, k, i, p)
    stats["A4/A6/A7 flip triples (n<=12)"] = flips

    # A5 one-erasure recoverability, n <= 14
    ers = 0
    for n in range(2, 15):
        W = normalised(n)
        H = {w: history(w) for w in W}
        for w in W:
            for k in range(2, n + 1):
                ers += 1
                crit = any(three_conditions(w, k, i, p)
                           for i in range(k + 1, n + 1) for p in range(1, i))
                y = flip(w, k)
                y_n = y if y[0] == 0 else None
                assert y_n is not None
                same_elsewhere = all(H[w][i] == periods(y, i)
                                     for i in range(2, n + 1) if i != k)
                assert crit == (not same_elsewhere), ("A5", w, k)
    stats["A5 one-erasure cases (n<=14)"] = ers

    # A8-A10, plus reviewer corollary R1 (core), n <= 9 by exhaustive transversals
    bases_checked = 0
    for n in range(2, 10):
        W = normalised(n)
        H = {w: history(w) for w in W}
        L = list(range(2, n + 1))
        bit = {i: 1 << (i - 2) for i in L}
        full = (1 << len(L)) - 1
        for w in W:
            Ds = []
            for v in W:
                if v == w:
                    continue
                D = 0
                for i in L:
                    if H[w][i] != H[v][i]:
                        D |= bit[i]
                assert D, ("A10 nonempty", w, v)
                Ds.append(D)
            is_basis = [all(D & S for D in Ds) for S in range(full + 1)]
            minimal = [S for S in range(full + 1) if is_basis[S]
                       and all(not is_basis[S & ~bit[i]] for i in L if S & bit[i])]
            # A10: basis iff transversal is by construction of is_basis; cross-check with fibres
            for S in range(0, full + 1, 7):
                sel = [i for i in L if S & bit[i]]
                fib = [v for v in W if all(H[v][i] == H[w][i] for i in sel)]
                assert (fib == [w]) == is_basis[S], ("A10", w, S)
            # A8 deletion in both orders
            for order in (L, L[::-1]):
                S = full
                rivals = {}
                for i in order:
                    T = S & ~bit[i]
                    sel = [j for j in L if T & bit[j]]
                    alt = [v for v in W if v != w and all(H[v][j] == H[w][j] for j in sel)]
                    if alt:
                        rivals[i] = alt[0]
                    else:
                        S = T
                assert S in minimal, ("A8 minimal", w, order)
                for i, v in rivals.items():
                    assert S & bit[i]
                    assert all(H[v][j] == H[w][j] for j in L if S & bit[j] and j != i), ("A8 agree", w, i)
                    assert H[v][i] != H[w][i], ("A8 disagree", w, i)
                bases_checked += 1
            # R1: core (intersection of all minimal bases) equals the set of k whose
            # single flip changes no other observation; n is always in it.
            core = full
            for S in minimal:
                core &= S
            flipcore = 0
            for k in L:
                y = flip(w, k)
                if all(H[w][i] == periods(y, i) for i in L if i != k):
                    flipcore |= bit[k]
            assert core == flipcore, ("R1", w)
            assert core & bit[n], ("R1 last length", w)
            if w == (0, 1, 0, 0, 1, 1):
                mins = sorted(sorted(i for i in L if S & bit[i]) for S in minimal)
                stats["A9 minimal bases of 010011"] = mins
                assert [5, 6] in mins and [2, 4, 6] in mins
    stats["A8 deletion runs (n<=9, two orders)"] = bases_checked

    # A9 explicit rivals of the record
    w = (0, 1, 0, 0, 1, 1)
    Hw = history(w)

    def rival_ok(S, i, v):
        Hv = history(tuple(int(c) for c in v))
        return all(Hv[j] == Hw[j] for j in S if j != i) and Hv[i] != Hw[i]

    assert rival_ok([5, 6], 5, "000001") and rival_ok([5, 6], 6, "010010")
    assert rival_ok([2, 4, 6], 2, "001011") and rival_ok([2, 4, 6], 4, "010111")
    assert rival_ok([2, 4, 6], 6, "010010")

    def deletion(order):
        W = normalised(6)
        H = {v: history(v) for v in W}
        S = set(range(2, 7))
        for i in order:
            T = S - {i}
            if not [v for v in W if v != w and all(H[v][j] == Hw[j] for j in T)]:
                S = T
        return sorted(S)

    stats["A9 increasing / decreasing deletion"] = (deletion(range(2, 7)), deletion(range(6, 1, -1)))

    # A11 universal indispensability, A12 constant word
    for n in range(2, 41):
        for k in range(2, n + 1):
            u = (0,) * (k - 1) + (1,) * (n - k + 1)
            v = (0,) * k + (1,) * (n - k)
            Hu, Hv = history(u), history(v)
            assert [i for i in range(1, n + 1) if Hu[i] != Hv[i]] == [k], ("A11", n, k)
        z = (0,) * n
        if n <= 14:
            assert [v for v in normalised(n) if periods(v, n) == periods(z, n)] == [z], ("A12", n)
    stats["A11 pairs"] = "2<=k<=n<=40"

    # A13 promise family
    for n in range(1, 65):
        for r in range(1, n + 1):
            x = (0,) * r + (1,) * (n - r)
            for i in range(2, n + 1):
                expect = frozenset(range(1, i + 1)) if i <= r else frozenset({i})
                assert periods(x, i) == expect, ("A13 threshold", n, r, i)
    for n in range(1, 13):  # unique minimal certificates by brute force
        L = list(range(2, n + 1))
        for r in range(1, n + 1):
            ans = {i: (r >= i) for i in L}
            certs = []
            for mask in range(1 << len(L)):
                S = [L[t] for t in range(len(L)) if mask >> t & 1]
                cons = [s for s in range(1, n + 1) if all((s >= i) == ans[i] for i in S)]
                if cons == [r]:
                    certs.append(set(S))
            mins = [S for S in certs if not any(T < S for T in certs)]
            if n == 1:
                want = set()
            elif r == 1:
                want = {2}
            elif r == n:
                want = {n}
            else:
                want = {r, r + 1}
            assert mins == [want], ("A13 certificate", n, r, mins)
    depth = {1: 0}
    for m in range(2, 1025):  # an interval of m candidates; any split 1..m-1 is a legal threshold
        depth[m] = 1 + min(max(depth[a], depth[m - a]) for a in range(1, m))
        assert depth[m] == ceil(log2(m)), ("A13 depth", m)
    stats["A13 optimal adaptive depth = ceil(log2 n)"] = "n<=1024 (interval DP)"

    for k, v in stats.items():
        print(f"{k}: {v}")
    print("PASS")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
