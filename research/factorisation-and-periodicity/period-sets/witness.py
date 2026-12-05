"""Computational witness for the period-set investigation.

Implements the frozen rules E1-E3 of log.md, entry 1. Prints one line per
rule and length, and exits non-zero on any failure. Standard library only.
Run: python3 -I witness.py [--quick]
"""
import itertools
import math
import sys

N_BINARY = 18
N_ALL = 11
E3_BINARY = 14
E3_TERNARY = 8


def borders(word):
    """Lengths of all borders of word, longest first, ending with 0 (KMP)."""
    n = len(word)
    fail = [0] * (n + 1)
    fail[0] = -1
    k = -1
    for i in range(n):
        while k >= 0 and word[k] != word[i]:
            k = fail[k]
        k += 1
        fail[i + 1] = k
    out = []
    b = n
    while b > 0:
        b = fail[b]
        out.append(b)
    return out  # proper borders, longest first, last is 0


def period_set(word):
    """{0} together with every period p, 1 <= p <= |word|."""
    n = len(word)
    return frozenset([0] + [n - b for b in borders(word)]) if n else frozenset([0])


def least_period(word):
    n = len(word)
    return n - borders(word)[0] if n else 0


def _deltas(pi):
    p = sorted(pi)
    return p, [None] + [p[h] - p[h - 1] for h in range(1, len(p))]


def condition3(pi, n):
    p, d = _deltas(pi)
    s = len(p) - 1
    if p[0] != 0 or p[-1] != n:
        return False
    for h in range(1, s + 1):
        if d[h] <= n - p[h]:
            for k in range(1, (n - p[h]) // d[h] + 1):
                if p[h] + k * d[h] not in pi:
                    return False
            if d[h + 1] < d[h] and not (d[h] + d[h + 1] > n - p[h] + math.gcd(d[h], d[h + 1])):
                return False
    return True


def condition4(pi, n):
    p, d = _deltas(pi)
    s = len(p) - 1
    if p[0] != 0 or p[-1] != n:
        return False
    for h in range(1, s + 1):
        if d[h] <= n - p[h]:
            if p[h] + d[h] not in pi:
                return False
            if d[h] % d[h + 1] == 0 and d[h] // d[h + 1] != 1:
                return False
    return True


def candidate_sets(n):
    """Every set containing 0 and n inside {0..n}."""
    if n == 0:
        yield frozenset([0])
        return
    inner = range(1, n)
    for r in range(len(inner) + 1):
        for c in itertools.combinations(inner, r):
            yield frozenset((0, n) + c)


def realise(pi, a="a", b="b"):
    """Explicit binary word with period set pi (pi must satisfy condition 4).

    Builds w_s = empty, then w_{h-1} from w_h for h = s, ..., 1, where
    |w_h| = n - p_h. Case 1 (delta_h > n - p_h): w_h c^m w_h with
    m = delta_h - |w_h| and c = a unless that word has a period < delta_h,
    in which case c = b; for empty w_h, the unbordered word a b^(m-1).
    Case 2: (prefix of length delta_h of w_h) w_h.
    """
    p = sorted(pi)
    n = p[-1]
    w = ""
    for h in range(len(p) - 1, 0, -1):
        delta = p[h] - p[h - 1]
        if delta > n - p[h]:
            m = delta - len(w)
            if not w:
                w = a + b * (m - 1)
            else:
                cand = w + a * m + w
                if least_period(cand) != delta:
                    cand = w + b * m + w
                w = cand
        else:
            w = w[:delta] + w
    return w


def rgs(n):
    """Restricted-growth strings of length n (one word per renaming class)."""
    if n == 0:
        yield ()
        return
    def rec(prefix, mx):
        if len(prefix) == n:
            yield tuple(prefix)
            return
        for c in range(mx + 2):
            prefix.append(c)
            yield from rec(prefix, max(mx, c))
            prefix.pop()
    yield from rec([0], 0)


def main():
    quick = "--quick" in sys.argv
    nb = 12 if quick else N_BINARY
    na = 8 if quick else N_ALL
    ok = True
    counts = []
    for n in range(nb + 1):
        binary = {period_set("".join(t)) for t in itertools.product("ab", repeat=n)}
        c3 = set()
        c4 = set()
        for pi in candidate_sets(n):
            if condition3(pi, n):
                c3.add(pi)
            if condition4(pi, n):
                c4.add(pi)
        e1 = binary == c3 == c4
        e2 = all(period_set(realise(pi)) == pi and set(realise(pi)) <= {"a", "b"} for pi in c4)
        allalpha = None
        if n <= na:
            allalpha = {period_set(t) for t in rgs(n)}
            e1 = e1 and allalpha == binary
        ok = ok and e1 and e2
        counts.append(len(binary))
        print(f"n={n:2d} period_sets={len(binary):4d} cond3={len(c3):4d} cond4={len(c4):4d} "
              f"all_alphabets={'-' if allalpha is None else len(allalpha):>4} E1={'pass' if e1 else 'FAIL'} E2={'pass' if e2 else 'FAIL'}")
    print("counts n=0..%d: %s" % (nb, ",".join(map(str, counts))))
    # E3
    for alphabet, maxlen, extra in (("ab", 8 if quick else E3_BINARY, 3), ("abc", 6 if quick else E3_TERNARY, 2)):
        checked = 0
        fails = []
        for k in range(1, maxlen + 1):
            for t in itertools.product(alphabet, repeat=k):
                w = "".join(t)
                for m in range(1, k + extra + 1):
                    for x, y in itertools.permutations(alphabet, 2):
                        checked += 1
                        if least_period(w + x * m + w) != k + m and least_period(w + y * m + w) != k + m:
                            fails.append((w, m, x, y))
        ok = ok and not fails
        print(f"E3 alphabet={alphabet} |w|<={maxlen} cases={checked} failures={len(fails)} {fails[:3]}")
    print("ALL PASS" if ok else "FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
