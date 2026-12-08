"""Confirmation rules C1-C5 of LOG.md (frozen before this file was written).

Independent of acow8-remaining-problems/rp.py. Words are rows of an integer array;
point i (1 <= i <= n-1) cuts w[0..i) | w[i..n). rho(w, i) is the least q >= 1 with
w[t] = w[t+q] for all t in [i-q, i) with 0 <= t and t+q < n.
Usage: python3 check.py C1|C2|C3|C4|C5
"""
import sys
from itertools import permutations, product
import numpy as np


def all_words(k, n):
    """every word of length n over {0..k-1}, as an (k^n, n) int8 array."""
    idx = np.arange(k ** n, dtype=np.int64)
    out = np.empty((k ** n, n), dtype=np.int8)
    for j in range(n - 1, -1, -1):
        out[:, j] = idx % k
        idx //= k
    return out


def periods(A):
    N, n = A.shape
    p = np.full(N, n, dtype=np.int32)
    for q in range(n - 1, 0, -1):
        ok = np.all(A[:, :n - q] == A[:, q:], axis=1)
        p[ok] = q
    return p


def rho_all(A):
    """rho[:, i] for points i = 0..n (columns 0 and n unused)."""
    N, n = A.shape
    rho = np.zeros((N, n + 1), dtype=np.int32)
    for q in range(1, n + 1):
        if n - q > 0:
            mis = (A[:, :n - q] != A[:, q:]).astype(np.int32)
            cs = np.concatenate([np.zeros((N, 1), np.int32), np.cumsum(mis, axis=1)], axis=1)
        for i in range(1, n):
            lo, hi = max(0, i - q), min(i, n - q)
            if hi <= lo:
                sq = np.ones(N, bool)
            else:
                sq = (cs[:, hi] - cs[:, lo]) == 0
            sel = (rho[:, i] == 0) & sq
            rho[sel, i] = q
    return rho


def cyclic_rho(A, p):
    """rho_W(k) for k = 0..p-1, W = (A[:, :p])^Z, via the middle copy of r^3."""
    V = np.tile(A[:, :p], 3)
    r = rho_all(V)
    return r[:, p:2 * p]


def profiles(k, n):
    A = all_words(k, n)
    p = periods(A)
    r = rho_all(A)
    return A, p, r


def crit_list(r_row, p, n):
    return [i for i in range(1, n) if r_row[i] == p]


def C1C2(k, n):
    A, p, r = profiles(k, n)
    f1 = f2 = checked1 = checked2 = 0
    W = {}
    for pp in np.unique(p):
        rows = np.where(p == pp)[0]
        W[pp] = (rows, cyclic_rho(A[rows], int(pp)))
    wrho = np.zeros((len(A), n), dtype=np.int32)
    for pp, (rows, cr) in W.items():
        for i in range(n):
            wrho[rows, i] = cr[:, i % pp]
    for x in range(len(A)):
        P = int(p[x])
        row = r[x]
        C = crit_list(row, P, n)
        for kk in range(1, n):
            q = int(row[kk])
            if q < P and q > n - kk:
                checked1 += 1
                if any(row[k2] > q for k2 in range(kk + 1, n)):
                    f1 += 1
            if q < P and q > kk:
                checked1 += 1
                if any(row[k2] > q for k2 in range(1, kk)):
                    f1 += 1
        if C:
            for kk in range(C[0], C[-1] + 1):
                checked2 += 1
                if int(row[kk]) != min(int(wrho[x, kk]), P):
                    f2 += 1
    return checked1, f1, checked2, f2


def lyndon_start(r, order):
    """index s such that the rotation r[s:]+r[:s] is the least rotation under `order`."""
    key = {c: order.index(c) for c in set(r)}
    p = len(r)
    rots = [tuple(key[r[(s + t) % p]] for t in range(p)) for s in range(p)]
    return min(range(p), key=lambda s: rots[s])


def C3(k, n):
    A = all_words(k, n)
    p = periods(np.tile(A, 2)[:, :n])  # not used for primitivity; check below
    cr = cyclic_rho(A, n)
    bad = checked = 0
    for x in range(len(A)):
        r = tuple(int(c) for c in A[x])
        if any(r == r[d:] + r[:d] for d in range(1, n)):
            continue  # not primitive
        crit = {s for s in range(n) if cr[x, s] == n}
        letters = sorted(set(r))
        for order in permutations(range(k)):
            s = lyndon_start(r, list(order))
            checked += 1
            if s not in crit:
                bad += 1
        if len(crit) < len(letters):
            bad += 1
    return checked, bad


def C4(n):
    A, p, r = profiles(2, n)
    tight = agree = bad = far_bad = 0
    for x in range(len(A)):
        P = int(p[x])
        if P < 3:
            continue
        w = [int(c) for c in A[x]]
        row = r[x]
        C = crit_list(row, P, n)
        gaps = [(a, b) for a, b in zip(C, C[1:]) if b - a == P - 1]
        root = w[:P]
        ds = [d for d in (0, 1) if root.count(d) == 1 and w.count(d) >= 2]
        h2 = bool(ds)
        t = bool(gaps)
        if t != h2:
            bad += 1
            continue
        agree += 1
        Cs = set(C)
        far = [(a, a + P - 1) for a in C if a + P - 1 in Cs]
        if h2:
            tight += 1
            d = ds[0]
            j = root.index(d)
            pred = [(j + kk * P + 1, j + (kk + 1) * P) for kk in range(n) if j + (kk + 1) * P <= n - 1]
            if gaps != pred or len(pred) != w.count(d) - 1 or far != pred:
                bad += 1
        elif far:
            far_bad += 1
    return tight, agree, bad, far_bad


def C5(k, n):
    A, p, r = profiles(k, n)
    found = 0
    for x in range(len(A)):
        if len(set(A[x].tolist())) < 3:
            continue
        P = int(p[x])
        if P < 3:
            continue
        C = crit_list(r[x], P, n)
        if any(b - a == P - 1 for a, b in zip(C, C[1:])):
            found += 1
    return found


if __name__ == "__main__":
    which = sys.argv[1]
    if which in ("C1", "C2"):
        for k, N in ((2, 16), (3, 10), (4, 8)):
            for n in range(2, N + 1):
                c1, f1, c2, f2 = C1C2(k, n)
                print(f"k={k} n={n}: overhang instances {c1} failures {f1}; transfer points {c2} failures {f2}", flush=True)
    elif which == "C3":
        for k, N in ((2, 14), (3, 9), (4, 7)):
            for n in range(2, N + 1):
                c, b = C3(k, n)
                print(f"k={k} p={n}: (word, order) pairs {c} failures {b}", flush=True)
    elif which == "C4":
        for n in range(3, 21):
            t, a, b, fb = C4(n)
            print(f"n={n}: p>=3 words agreeing {a}; interior-tight {t}; failures {b}; distance-(p-1) pairs outside H2 {fb}", flush=True)
    elif which == "C5":
        for k, N in ((3, 13), (4, 9)):
            for n in range(3, N + 1):
                print(f"k={k} n={n}: interior-tight words using >= 3 letters {C5(k, n)}", flush=True)
