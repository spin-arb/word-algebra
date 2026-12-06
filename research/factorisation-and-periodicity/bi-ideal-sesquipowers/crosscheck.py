"""Independent cross-check of small thresholds from thresholds.py.

Uses only the definitional functions of sesq.py (bi_ideal_sequences, canonical,
is_n_sequence, is_lyndon, is_n_division by brute force over permutations) and checks,
by enumerating ALL words of length T-1 and T over the k-letter alphabet, that some
word of length T-1 avoids the property and that every word of length T has it.
"""
from itertools import product
from sesq import bi_ideal_sequences, canonical, is_lyndon, compositions, is_n_division


def factors(w):
    return {w[i:j] for i in range(len(w)) for j in range(i + 1, len(w) + 1)}


def is_power(s, p):
    L = len(s)
    return L % p == 0 and s == s[:L // p] * p


def prop(mode, s, n, p):
    if mode == "sesq":
        return any(len(q) >= n for q in bi_ideal_sequences(s))
    if mode == "zimin":
        return any(len(q) >= n for q in bi_ideal_sequences(s, strict=True))
    if is_power(s, p):
        return True
    if mode == "shirshov-bi":
        for q in bi_ideal_sequences(s):
            if len(q) == n:
                w = canonical(q)
                if all(is_lyndon(x) for x in w) and all(w[i] > w[i + 1] for i in range(n - 1)) \
                        and is_n_division(w):
                    return True
        return False
    if mode == "shirshov":
        return any(is_n_division(u) for u in compositions(s, n))


def has(mode, w, n, p):
    return any(prop(mode, f, n, p) for f in factors(w))


def check(mode, k, n, p, T):
    alpha = "abc"[:k]
    below = any(not has(mode, "".join(t), n, p) for t in product(alpha, repeat=T - 1))
    at = all(has(mode, "".join(t), n, p) for t in product(alpha, repeat=T))
    return below and at


CASES = [  # (mode, k, n, p, claimed threshold)
    ("sesq", 2, 2, None, 3), ("sesq", 3, 2, None, 4), ("sesq", 2, 3, None, 13),
    ("zimin", 2, 2, None, 5), ("zimin", 3, 2, None, 7),
    ("shirshov-bi", 2, 2, 3, 7), ("shirshov-bi", 2, 2, 4, 10), ("shirshov-bi", 3, 2, 2, 8),
    ("shirshov-bi", 2, 4, 2, 4),
    ("shirshov", 2, 2, 3, 5), ("shirshov", 2, 2, 4, 7), ("shirshov", 2, 3, 3, 8),
    ("shirshov", 2, 3, 4, 11), ("shirshov", 2, 4, 3, 14), ("shirshov", 3, 2, 2, 4),
    ("shirshov", 3, 2, 3, 7), ("shirshov", 3, 3, 2, 8),
]

if __name__ == "__main__":
    lines = []
    for mode, k, n, p, T in CASES:
        r = check(mode, k, n, p, T)
        lines.append(f"{mode} k={k} n={n} p={p} threshold={T}: confirmed={r}")
        print(lines[-1], flush=True)
    open("crosscheck.out", "w").write("\n".join(lines) + "\n")
