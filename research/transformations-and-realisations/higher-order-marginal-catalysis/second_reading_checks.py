"""Integration-time checks (7 December 2026) of two finite consequences, using toolkit.solve_profile_direct.

C1: exact kappa_j <= sum_{c<j} comaj(pi_c) + sum_{c>=j} maj(pi_c) for every tuple and cut on
    (2,2),(2,3),(3,2),(3,3),(3,4),(4,3),(4,4),(2,2,2),(2,3,2),(3,2,3); also the variant
    sum_{c<=j} comaj + sum_{c>j} maj (the earlier TOML wording). Exact kappa: least n_* realised.
C2: exact (kappa_bot, kappa_mid, kappa_top)(rev_m, fwd_m) = (m-2, 2m-5, m-2) for m = 3..7.
A search that exhausts its node budget is reported, never counted as a pass or a failure.
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toolkit import single_cycles, comaj, maj, rev_cycle, fwd_cycle, solve_profile_direct


def kappa(parikh, tup, cut, cap, budget):
    for ns in range(0, cap + 1):
        if ns == 0:
            p, tp = tuple(parikh), tuple(tup)
        else:
            p = tuple(parikh[:cut]) + (ns,) + tuple(parikh[cut:])
            tp = tuple(tup[:cut]) + (None,) + tuple(tup[cut:])
        sols, _, exhausted = solve_profile_direct(p, tp, limit=1, node_budget=budget)
        if sols:
            return ns
        if exhausted:
            return "exhausted"
    return None


def main():
    checked = over_body = over_toml = unresolved = 0
    for parikh in [(2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 3), (4, 4), (2, 2, 2), (2, 3, 2), (3, 2, 3)]:
        k = len(parikh)
        for tup in itertools.product(*[single_cycles(m) for m in parikh]):
            for cut in range(k + 1):
                b_body = sum(comaj(tup[c]) for c in range(cut)) + sum(maj(tup[c]) for c in range(cut, k))
                b_toml = sum(comaj(tup[c]) for c in range(min(cut + 1, k))) + sum(maj(tup[c]) for c in range(cut + 1, k))
                kap = kappa(parikh, tup, cut, b_body + 1, 2_000_000)
                checked += 1
                if not isinstance(kap, int):
                    unresolved += 1
                    continue
                over_body += kap > b_body
                over_toml += kap > b_toml
    print(f"C1: {checked} (tuple, cut) cases; exceed body bound {over_body}; exceed TOML-variant bound {over_toml}; unresolved {unresolved}")
    ok = over_body == 0 and unresolved == 0
    for m in range(3, 8):
        got = tuple(kappa((m, m), (rev_cycle(m), fwd_cycle(m)), cut, 2 * m + 1, 5_000_000) for cut in (0, 1, 2))
        want = (m - 2, 2 * m - 5, m - 2)
        print(f"C2: m={m} (bot, mid, top) = {got}; expected {want}")
        ok &= got == want
    print("ALL PASS" if ok else "FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
