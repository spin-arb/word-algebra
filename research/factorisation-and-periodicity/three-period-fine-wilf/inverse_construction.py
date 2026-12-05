#!/usr/bin/env python3
"""Run the induction of ACoW Thm 8.1.7 backwards to build extremal words.

W(1,1,1) = empty word.  For a good triple p != (1,1,1) with p1 >= 1, let
p' = O(p1, p2-p1, p3-p1) and v = W(p'); W(p) = x v where |x| = p1,
x[i] = v[i] for i < min(p1, |v|) and x[i] is a fresh letter for |v| <= i < p1.
Checks, for every good triple with 2 <= p1 <= p2 <= p3 <= B:
  |W| = f(p) - 1; W has periods p1, p2 (and p3 whenever p3 <= |W|) in the
  source's sense (positive p <= |w|); W lacks period 1; the number of letters;
  the number of coincidence classes at that length (from three_periods.py).
"""
import sys
from three_periods import O, R, S, g, h, f, classes


def has_period(w, p):
    return 1 <= p <= len(w) and all(w[i] == w[i + p] for i in range(len(w) - p))


def W(p):
    p = O(p)
    if p == (1, 1, 1):
        return []
    p1 = p[0]
    assert p1 >= 1
    v = W(S(p))
    fresh = max(v, default=-1) + 1
    x = []
    for i in range(p1):
        if i < len(v):
            x.append(v[i])
        else:
            x.append(fresh)
            fresh += 1
    return x + v


def word(w):
    return "".join("abcdefghijklmnopqrstuvwxyz"[c] for c in w)


if __name__ == "__main__":
    B = int(sys.argv[1])
    print("p1\tp2\tp3\tf\tlen\tp3_le_len\tperiods_ok\tlacks_1\tletters\tclasses\tword")
    bad = 0
    for p1 in range(2, B + 1):
        for p2 in range(p1, B + 1):
            for p3 in range(p2, B + 1):
                t = (p1, p2, p3)
                if not (g(t) == 1 and h(t) == 1):
                    continue
                w = W(t)
                F = f(t) // 2
                n = len(w)
                strict3 = p3 <= n
                ok = has_period(w, p1) and has_period(w, p2) and (has_period(w, p3) or not strict3)
                lacks1 = not has_period(w, 1)
                letters = len(set(w))
                c = classes(n, t)[0]
                if not (n == F - 1 and ok and lacks1):
                    bad += 1
                print(f"{p1}\t{p2}\t{p3}\t{F}\t{n}\t{int(strict3)}\t{int(ok)}\t{int(lacks1)}\t{letters}\t{c}\t{word(w) if n <= 60 else '-'}")
    print(f"# failures: {bad}", file=sys.stderr)
