"""Worst-case floor fragmentation R_phi(k) along A^k in lex order (LOG.md section 2)."""

import itertools

from check import EVALS


def succ(u, alph):
    u = list(u)
    i = len(u) - 1
    while u[i] == alph[-1]:
        u[i] = alph[0]
        i -= 1
    u[i] = alph[alph.index(u[i]) + 1]
    return "".join(u)


def main():
    names = ["length", "first", "prefix2", "a_star", "rle_head", "rle_tag", "last", "parity_a"]
    g4_fail = 0
    for alph, kmax in [("ab", 16), ("abc", 9)]:
        print(f"alphabet {alph}: R_phi(k) for k = 1..{kmax}")
        for e in names:
            phi = EVALS[e][0]
            row = []
            for k in range(1, kmax + 1):
                words = ["".join(t) for t in itertools.product(alph, repeat=k)]
                vals = [phi(u) for u in words]
                r = sum(1 for i in range(len(vals)) if i == 0 or vals[i] != vals[i - 1])
                d = sum(1 for u in words if u != alph[-1] * k and phi(u) != phi(succ(u, alph)))
                if r != 1 + d:
                    g4_fail += 1
                row.append(r)
            print(f"  {e:10s} " + " ".join(map(str, row)))
    print(f"G4 recount failures: {g4_fail}")


if __name__ == "__main__":
    main()
