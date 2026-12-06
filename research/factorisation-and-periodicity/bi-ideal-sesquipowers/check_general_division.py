"""Exhaustive cross-check of the generalised n-division criterion (LOG.md, HA3 aftermath).

Claim (proved in library/constructions/bi-ideal-sequences.md): for ANY sequence
(u_1..u_n) of nonempty words, it is an n-division iff u_{i+1}u_i < u_i u_{i+1}
for every i, iff u_1^w > u_2^w > ... > u_n^w (w = omega, infinite powers).
Checked here on all factorisations into n blocks of all words over {a,b} of
length <= 11 (n = 2..5) and over {a,b,c} of length <= 7 (n = 2..4), plus the
lemma uv < vu <=> u^w < v^w on all pairs of nonempty binary words of length <= 7.
"""
from itertools import product
from sesq import compositions, is_n_division, adjacent_criterion


def omega_prefix(u, L):
    return (u * (L // len(u) + 1))[:L]


def main():
    lines = []
    # lemma: compare uv vs vu with u^w vs v^w (prefix of length |u|+|v| suffices
    # by Fine-Wilf, but we compare on 2(|u|+|v|) letters to be safe)
    ws = ["".join(t) for L in range(1, 8) for t in product("ab", repeat=L)]
    bad = 0
    for u in ws:
        for v in ws:
            L = 2 * (len(u) + len(v))
            a = (u + v > v + u) - (u + v < v + u)
            b = (omega_prefix(u, L) > omega_prefix(v, L)) - (omega_prefix(u, L) < omega_prefix(v, L))
            bad += a != b
    lines.append(f"lemma uv<vu <=> u^w<v^w: pairs {len(ws)**2}, disagreements {bad}")
    for alpha, L, nmax in (("ab", 11, 5), ("abc", 7, 4)):
        tot = dis = div = 0
        for m in range(2, L + 1):
            for t in product(alpha, repeat=m):
                s = "".join(t)
                for n in range(2, min(nmax, m) + 1):
                    for u in compositions(s, n):
                        tot += 1
                        d = is_n_division(u)
                        div += d
                        dis += d != adjacent_criterion(u)
        lines.append(f"{alpha} len<= {L} n<= {nmax}: sequences {tot}, n-divisions {div}, disagreements {dis}")
    print("\n".join(lines))
    open("check_general_division.out", "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
