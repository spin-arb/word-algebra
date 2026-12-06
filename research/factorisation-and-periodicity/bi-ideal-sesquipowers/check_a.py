"""Part A of LOG.md: exhaustive checks HA1-HA5 and the source examples."""
import sys
from itertools import product
from sesq import *


def words(alpha, maxlen):
    for L in range(1, maxlen + 1):
        for t in product(alpha, repeat=L):
            yield "".join(t)


def main():
    out = []
    say = lambda *a: (print(*a), out.append(" ".join(map(str, a))))

    # ---- source examples
    f = "abababababa"
    seqs = [s for s in bi_ideal_sequences(f) if len(s) == degree(f)]
    say("Ex p.120: degree(abababababa) =", degree(f), "max sequences:", seqs)
    seq = ("a", "aba", "ababaaba")
    say("Ex 4.2.1: is bi-ideal", is_bi_ideal(seq), "g =", middles(seq),
        "canonical", canonical(seq), "inverse", inverse_canonical(seq))
    say("Ex p.122: canonical factorisations of abababababa:",
        [canonical(s) for s in seqs])
    w = "ababbaba"
    say("Ex 4.2.3: 3-divisions of", w, n_divisions(w, 3), "4-divisions", n_divisions(w, 4),
        "inverse 3-division (a,ba,bbaba):", is_inverse_n_division(("a", "ba", "bbaba")))
    # Fibonacci bi-ideal subsequences, Example 4.1.1
    fib = ["b", "a"]
    for _ in range(14):
        fib.append(fib[-1] + fib[-2])
    ev = [fib[2 * k] for k in range(1, 7)]
    od = [fib[2 * k + 1] for k in range(0, 7)]
    say("Ex 4.1.1: even-index Fibonacci words bi-ideal:", is_bi_ideal(ev),
        "odd-index:", is_bi_ideal(od))

    # ---- HA1..HA4 exhaustive
    ranges = [("ab", 14), ("abc", 9)]
    stats = dict(words=0, seqs=0, ha2_n=0, ha2_inv=0)
    fails = []
    for alpha, L in ranges:
        for f in words(alpha, L):
            stats["words"] += 1
            for seq in bi_ideal_sequences(f):
                stats["seqs"] += 1
                n = len(seq)
                c, ci = canonical(seq), inverse_canonical(seq)
                phi = zimin_morphism(seq)
                ok = (is_bi_ideal(seq) and "".join(c) == f and "".join(ci) == f
                      and is_n_sequence(c) and is_inverse_n_sequence(ci)
                      and from_n_sequence(c) == seq
                      and from_inverse_n_sequence(ci) == seq
                      and from_zimin_morphism(phi, n) == seq
                      and phi[1] != "")
                # reciprocity, Prop 4.2.2: w'_1..w'_{i+1} = f_{i+1} = w_{n-i}..w_n
                for i in range(n):
                    if not ("".join(ci[:i + 1]) == seq[i] == "".join(c[n - i - 1:])):
                        ok = False
                if not ok:
                    fails.append(("HA1", f, seq))
                if 2 <= n <= 5:
                    stats["ha2_n"] += 1
                    if is_n_division(c) != adjacent_criterion(c):
                        fails.append(("HA2 canonical/4.2.5", f, c))
                    if is_inverse_n_division(c) != adjacent_criterion_inverse(c):
                        fails.append(("HA2 canonical/4.2.5 inverse", f, c))
                    stats["ha2_inv"] += 1
                    if is_n_division(ci) != adjacent_criterion(ci):
                        fails.append(("HA2 inverse canonical/4.2.6", f, ci))
                    if is_inverse_n_division(ci) != adjacent_criterion_inverse(ci):
                        fails.append(("HA2 inverse canonical/4.2.6 inverse", f, ci))
                    # Problem 4.2.1
                    p1 = all(((ci[i] + ci[i + 1] < ci[i + 1] + ci[i]) ==
                              (c[n - i - 1] + c[n - i - 2] < c[n - i - 2] + c[n - i - 1]))
                             for i in range(n - 1))
                    p2 = (is_n_division(c) == is_inverse_n_division(ci)) and \
                         (is_inverse_n_division(c) == is_n_division(ci))
                    if not (p1 and p2):
                        fails.append(("Problem 4.2.1", f, c, ci, p1, p2))
            # HA4: quasi-power degree vs borders
            qs = [s for s in quasi_sequences(f) if len(s) == quasi_degree(f)]
            bs = tuple(reversed(borders(f))) + (f,)
            if not (len(qs) == 1 and qs[0] == bs and quasi_degree(f) == 1 + len(borders(f))):
                fails.append(("HA4", f, qs, bs))
    say("HA1/HA2/HA4 range:", ranges, stats)

    # ---- HA3: adjacent criterion on arbitrary sequences, n = 3
    ce = None
    for total in range(3, 11):
        for s in words("ab", total):
            if len(s) != total:
                continue
            for u in compositions(s, 3):
                if adjacent_criterion(u) and not is_n_division(u):
                    ce = u
                    break
            if ce:
                break
        if ce:
            break
    say("HA3: shortest-total counterexample (adjacent criterion holds, not a 3-division):", ce,
        "is 3-sequence:", ce and is_n_sequence(ce),
        "perms not smaller:", ce and [p for p in __import__('itertools').permutations(range(3))
                                      if p != (0, 1, 2) and not "".join(ce[i] for i in p) < "".join(ce)])

    # ---- HA5: Problem 4.4.1
    lyn = sorted([w for w in words("ab", 5) if is_lyndon(w)])
    checked = 0
    from itertools import combinations
    for n in range(1, 5):
        for combo in combinations(sorted(lyn, reverse=True), n):  # strictly decreasing
            for ks in product((1, 2), repeat=n):
                u = tuple(l * k for l, k in zip(combo, ks))
                checked += 1
                if n >= 2 and not is_n_division(u):
                    fails.append(("HA5", combo, ks))
    say("HA5: Lyndon words over ab of length <=5:", len(lyn), "sequences checked:", checked)

    # ---- structural observation used in Part C: in an n-sequence, w_{i+1} is a
    # proper prefix of w_i for i < n-1, so strict decrease reduces to w_{n-1} != w_n.
    viol = 0
    for alpha, L in ranges:
        for f in words(alpha, L):
            for seq in bi_ideal_sequences(f):
                c = canonical(seq)
                dec = all(c[i] > c[i + 1] for i in range(len(c) - 1))
                if dec != (len(c) < 2 or c[-2] != c[-1]):
                    viol += 1
    say("Observation (decrease iff w_{n-1} != w_n, i.e. g_1 nonempty): violations", viol)

    say("FAILURES:", len(fails))
    for x in fails[:20]:
        say("  ", x)
    open("check_a.out", "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
