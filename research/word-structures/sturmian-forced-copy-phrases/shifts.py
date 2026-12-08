"""V4: forced phrases of non-characteristic Sturmian words (shifts T^k c)."""
import sys, collections
from sfc import std_word, sfact, is_forced, least_dist

def run(ds, K=2000, n=5000, show=8):
    w, _ = std_word(ds, n + K)
    withf = 0; maxf = 0; diffs = collections.Counter(); ex = []
    for k in range(K):
        u = w[k:k + n]
        fs = sfact(u)
        F = [(i, l, least_dist(u, i, l)) for (i, l) in fs if i + l < n and is_forced(u, i, l)]
        E = sum(l for (i, l) in fs if i + l < n)
        fn = sfact(u, False)
        zno = sum(1 for (i, l) in fn if i < E); zs = sum(1 for (i, l) in fs if i < E)
        diffs[zno - zs] += 1
        if F:
            withf += 1; maxf = max(maxf, len(F))
            if len(ex) < show: ex.append((k, u[:24], F[:4]))
    print(f"directive {ds[:6]}...: shifts 0..{K-1}, prefix {n}: {withf} with a forced phrase, "
          f"max forced per word {maxf}; z_s^no - z_s on the complete-phrase prefix: {dict(sorted(diffs.items()))}")
    for e in ex: print("   k=%d %s... forced (start, length, least distance) %s" % e)

for ds in ([1], [2], [1, 2], [2, 1, 3, 1, 2]):
    run(ds)

def fib_transient(K=2000, n=60000):
    """For Fibonacci shifts: number of forced phrases, end of the last forced
    phrase, and whether every complete phrase after it has Fibonacci length
    and is unforced."""
    w, _ = std_word([1], n + K)
    fibs = {1, 2}
    a, b = 1, 2
    while b < 10 * n: a, b = b, a + b; fibs.add(b)
    nof = []; cnt = collections.Counter(); worst = (0, 0); tail_ok = 0
    for k in range(K):
        u = w[k:k + n]
        fs = [(i, l) for (i, l) in sfact(u) if i + l < n]
        F = [(i, l) for (i, l) in fs if is_forced(u, i, l)]
        cnt[len(F)] += 1
        if not F: nof.append(k); last = 0
        else: last = F[-1][0] + F[-1][1]
        worst = max(worst, (last, k))
        after = [l for (i, l) in fs if i >= last]
        if after and all(l in fibs for l in after[1:]) and len(after) >= 3: tail_ok += 1
    print(f"Fibonacci shifts 0..{K-1}, prefix {n}: no forced phrase at k = {nof}; "
          f"forced-count distribution {dict(sorted(cnt.items()))}; "
          f"latest end of a forced phrase {worst[0]} (k = {worst[1]})")

fib_transient()
