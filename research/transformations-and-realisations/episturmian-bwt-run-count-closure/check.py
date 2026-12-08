"""Finite checks for C1-C3 of episturmian-bwt-run-count-closure (LOG.md).
Naive reference: check_lib.py of the run-count investigation (imported unmodified by path).
Run from the repository root: python3 -I research/transformations-and-realisations/episturmian-bwt-run-count-closure/check.py > .../check.out
"""
import itertools
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "episturmian-bwt-run-count"))
from check_lib import mu, bwt, runs, ch, chc, r_formula  # noqa: E402


def materialise_seed(delta, s):
    w = s
    for x in reversed(delta):
        w = mu(x, w)
    return w


def primitive(w):
    n = len(w)
    return all(w != w[d:] + w[:d] for d in range(1, n) if n % d == 0)


def lw_rw(delta, s, order):
    rk = {c: i for i, c in enumerate(order)}
    lo = min(rk[c] for c in s)
    hi = max(rk[c] for c in s)
    L, R = [], []
    for i in range(len(delta) - 1, -1, -1):
        x = rk[delta[i]]
        if x > lo:
            L.append(delta[i])
        if x < hi:
            R.append(delta[i])
        lo, hi = min(lo, x), max(hi, x)
    L.reverse()
    return "".join(L), "".join(R)


def r_c3(delta, s, order):
    L, R = lw_rw(delta, s, order)
    return runs(L + bwt(s, order) + R)


def r_c3_split(delta, s, order):
    L, R = lw_rw(delta, s, order)
    B = bwt(s, order)
    return runs(L) + runs(B) + runs(R) - (bool(L) and L[-1] == B[0]) - (bool(R) and R[0] == B[-1])


def c1_parts(u, p, s, order):
    rk = {c: i for i, c in enumerate(order)}
    letters = set(u + p + s)
    m = min(letters, key=rk.get)
    M = max(letters, key=rk.get)
    X = "".join(c for c in u if rk[c] > rk[m])
    Y = "".join(c for c in u if rk[c] < rk[M])[::-1]
    L, R = lw_rw(u + p, s, order)
    T = L + bwt(s, order) + R
    D = 0
    if X:
        D += (X[-1] != T[0]) - (X[-1] != X[0])
    if Y:
        D += (T[-1] != Y[0]) - (Y[-1] != Y[0])
    return T, X, Y, D, m, M


def c1_predict(u, p, s, order, N):
    T, X, Y, D, m, M = c1_parts(u, p, s, order)
    return runs(T) + (N - 1) * (chc(X) + chc(Y)) + (D if N >= 2 else 0)


def words(alpha, n):
    return ("".join(t) for t in itertools.product(alpha, repeat=n))


def seeds(alpha, maxlen):
    out = []
    for n in range(1, maxlen + 1):
        for w in words(alpha, n):
            if primitive(w) and min(w[i:] + w[:i] for i in range(n)) == w:  # one per conjugacy class
                out.append(w)
    return out


def part_c3():
    print("== C3: general primitive seed, naive BWT ==")
    for alpha, dmax, smax in (("abc", 6, 4), ("abcd", 5, 3)):
        t = time.time()
        cases = fails = 0
        S = seeds(alpha, smax)
        for order in itertools.permutations(alpha):
            order = "".join(order)
            for s in S:
                for n in range(0, dmax + 1):
                    for delta in words(alpha, n):
                        naive = runs(bwt(materialise_seed(delta, s), order))
                        a = r_c3(delta, s, order)
                        b = r_c3_split(delta, s, order)
                        cases += 1
                        if not (naive == a == b):
                            fails += 1
                            if fails <= 5:
                                print("  FAIL", alpha, order, delta, s, naive, a, b)
        print(f"  k={len(alpha)} |delta|<={dmax} seeds={len(S)} (primitive necklaces, length<={smax}) all orders: {cases} cases, {fails} failures ({time.time()-t:.1f}s)")


def part_c1():
    print("== C1: junction defect, naive BWT ==")
    from collections import Counter
    for alpha, umax, pmax, smax in (("abc", 4, 2, 2), ("abcd", 3, 1, 2)):
        t = time.time()
        cases = fails = 0
        Dhist = Counter()
        zero_rule_viol = 0
        S = seeds(alpha, smax)
        for order in itertools.permutations(alpha):
            order = "".join(order)
            for s in S:
                for nu in range(1, umax + 1):
                    for u in words(alpha, nu):
                        for npp in range(0, pmax + 1):
                            for p in words(alpha, npp):
                                T, X, Y, D, m, M = c1_parts(u, p, s, order)
                                Dhist[D] += 1
                                if m in set(p + s) and M in set(p + s) and D != 0:
                                    zero_rule_viol += 1
                                for N in (1, 2, 3):
                                    naive = runs(bwt(materialise_seed(u * N + p, s), order))
                                    cases += 1
                                    if naive != c1_predict(u, p, s, order, N):
                                        fails += 1
                                        if fails <= 5:
                                            print("  FAIL", order, u, p, s, N, naive, c1_predict(u, p, s, order, N))
        print(f"  k={len(alpha)} |u|<={umax} |p|<={pmax} seeds len<={smax}, N=1..3, all orders: {cases} cases, {fails} failures; "
              f"D histogram {dict(sorted(Dhist.items()))}; D!=0 with m,M in p+s: {zero_rule_viol} ({time.time()-t:.1f}s)")
    # witness and extreme defects
    print("  witness u=ab p='' z=c (a<b<c):", c1_parts("ab", "", "c", "abc")[3], [runs(bwt(materialise_seed("ab" * N, "c"), "abc")) for N in (1, 2, 3, 4)])


def part_c2():
    print("== C2: maximum r over delta of length m with alph(delta) = A (via R1, letter seeds, all orders by relabelling) ==")
    for k, mmax in ((2, 10), (3, 12), (4, 8), (5, 7)):
        alpha = "abcdefg"[:k]
        order = alpha  # all letters occur, so every order is a relabelling of the standard one
        row = []
        for m in range(1, mmax + 1):
            best = None
            for delta in words(alpha, m):
                if len(set(delta)) < k:
                    continue
                for z in alpha:
                    r = r_formula(delta, z, order)
                    if best is None or r > best[0]:
                        best = (r, delta, z)
            row.append((m, best))
        print(f"  k={k}: " + ", ".join(f"m={m}: {b[0] if b else '-'}" for m, b in row))
        for m, b in row:
            if b:
                print(f"     m={m}: r={b[0]} e.g. delta={b[1]} z={b[2]}")
    print("  extremal family k>=4: delta = k v 1, z = k, v alternating middle letters covering all of them (naive BWT for small m)")
    for k in range(4, 8):
        alpha = "abcdefg"[:k]
        mids = alpha[1:-1]
        for m in range(k, k + 6):
            vlen = m - 2
            v = (mids * vlen)[:vlen]
            if len(mids) == 2:
                v = (mids * vlen)[:vlen]
            delta = alpha[-1] + v + alpha[0]
            z = alpha[-1]
            rf = r_formula(delta, z, alpha)
            nv = runs(bwt(materialise_seed(delta, z), alpha)) if len(materialise_seed(delta, z)) < 200000 else None
            ok = rf == 2 * m - 1 and (nv is None or nv == rf)
            print(f"   k={k} m={m} delta={delta} z={z}: R1 r={rf}, naive r={nv}, 2m-1={2*m-1} {'ok' if ok else 'MISMATCH'}")


if __name__ == "__main__":
    t0 = time.time()
    part_c2()
    part_c1()
    part_c3()
    print(f"total {time.time()-t0:.1f}s")
