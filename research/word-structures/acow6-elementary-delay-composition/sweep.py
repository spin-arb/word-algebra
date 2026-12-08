"""Sweeps S1-S5 of LOG.md. Usage: python3 sweep.py S1|S2|S4|S5 A card Lmax
S1: D1 vs D2 agreement and D1-finite <=> omega-code (Prop. 6.1.9).
S2: Problem 6.2.8 on elementary sets: delay <= Lg(X) - Card(X); extremes per (Card, Lg).
S4: Problem 6.2.6: two-element codes are omega-codes; maximal delay per Lg.
S5: Problems 6.2.10(a), 6.2.11: minimal number of prefix/suffix factors per (Card, Lg).
"""
import sys
import time
from collections import defaultdict

import lib

mode, A, card, Lmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
t0 = time.time()
fails = 0
stats = defaultdict(lambda: [0, None, None])  # count, max value, example
for L in range(card, Lmax + 1):
    for X in lib.sets_by_total_length(A, card, L):
        if not lib.is_code(X):
            if mode == "S4":
                pass
            continue
        if mode == "S1":
            d1 = lib.delay_graph(X)
            om = lib.is_omega_code(X)
            if (d1 != lib.INF) != om:
                fails += 1
                print("FAIL 6.1.9", sorted(X), d1, om)
            if d1 != lib.INF:
                d2 = lib.delay_brute(X, d1 + 1)
                if d2 != d1:
                    fails += 1
                    print("FAIL D1/D2", sorted(X), d1, d2)
            else:
                # brute force must find witnesses for every d up to a cap
                if lib.delay_brute(X, 4) is not None:
                    fails += 1
                    print("FAIL D2 finds bounded delay for non-omega", sorted(X))
            k = (L, "inf" if d1 == lib.INF else "fin")
            stats[k][0] += 1
        elif mode == "S2":
            if not lib.is_elementary(X):
                continue
            d = lib.delay_graph(X)
            bound = L - card
            if d > bound:
                fails += 1
                print("FAIL 6.2.8", sorted(X), d, bound)
            s = stats[L]
            s[0] += 1
            if s[1] is None or d > s[1]:
                s[1], s[2] = d, sorted(X)
        elif mode == "S4":
            om = lib.is_omega_code(X)
            if not om:
                fails += 1
                print("FAIL 6.2.6a", sorted(X))
            d = lib.delay_graph(X)
            s = stats[L]
            s[0] += 1
            if s[1] is None or d > s[1]:
                s[1], s[2] = d, sorted(X)
        elif mode == "S5":
            m = lib.ps_min(frozenset(X))
            key = (L, m)
            s = stats[key]
            s[0] += 1
            if s[2] is None:
                s[2] = sorted(X)
            if card == 2 and m == lib.INF:
                fails += 1
                print("FAIL 6.2.10a", sorted(X))
            if card >= 3 and m != lib.INF and m > 2 * card - 3:
                fails += 1
                print("FAIL 6.2.11a", sorted(X), m)
    print(f"# L={L} done {time.time()-t0:.1f}s", flush=True)
for k in sorted(stats, key=str):
    print(mode, A, card, k, stats[k][0], stats[k][1], stats[k][2])
print(f"{mode} A={A} card={card} Lmax={Lmax} failures={fails} time={time.time()-t0:.1f}s")
