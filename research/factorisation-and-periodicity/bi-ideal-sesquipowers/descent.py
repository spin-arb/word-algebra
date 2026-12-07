"""Part D of LOG.md: the alphabet derivation in the proof of acow Theorem 4.4.4
(manuscript pp. 128-130), run on finite prefixes.

Level i word x_i over a totally ordered alphabet Sigma_i (letters are ints, order is
the int order after re-ranking). b_i = min letter. The code X_i = b_i^+ (Sigma_i - b_i)^+:
x_i is cut immediately before every occurrence of b_i that follows a letter != b_i.
Blocks touching either end of the finite prefix are discarded (they may be incomplete).
The distinct blocks become the letters of Sigma_{i+1}, ordered by the lexicographic
order of their images over Sigma_i (a proper prefix is smaller). delta_{i+1} maps a
level-(i+1) letter to its block.

Output: w_n = b_1 (as a level-1 word) and w_{n-i+1} = delta_2(...delta_i(b_i)...) for
i = 2..n+1, giving w_0, w_1, ..., w_n; s = w_1...w_n. The source proves that
(w_1..w_n) is an n-sequence of Lyndon words, w_1 > ... > w_n, an n-division, and
that s (indeed w_0) is a factor of x. All of this is re-checked here on the finite data.
"""
import sys
from itertools import permutations
from sesq import is_n_sequence, is_lyndon, is_n_division, adjacent_criterion


def fibonacci(N):
    a, b = "a", "ab"  # standard Fibonacci word abaababaab... (f_{n+1} = f_n f_{n-1})
    while len(b) < N:
        a, b = b, b + a
    return b[:N]


def thue_morse(N):
    return "".join("ab"[bin(i).count("1") % 2] for i in range(N))


def sturmian_sqrt2(N):
    """Characteristic Sturmian word of slope alpha = sqrt(2) - 1: letter n (n >= 1) is
    floor((n+1)alpha) - floor(n alpha), written b for 1 and a for 0. Exact integer
    arithmetic via isqrt."""
    from math import isqrt
    fl = lambda m: isqrt(2 * m * m) - m  # floor(m*(sqrt2-1)) for m >= 1
    return "".join("ab"[fl(n + 1) - fl(n)] for n in range(1, N + 1))


def factors(word, L):
    return {tuple(word[i:i + L]) for i in range(len(word) - L + 1)}


def derive(x, max_levels=20):
    """x: level-1 word as a string. Returns list of levels; each level is
    (letters_as_level1_strings_sorted, word_as_ranks)."""
    alpha = sorted(set(x))
    level_words = {r: c for r, c in enumerate(alpha)}  # rank -> level-1 string
    word = [alpha.index(c) for c in x]
    levels = [(dict(level_words), word, None)]
    # image of a level-(i) letter as a tuple over level-(i-1) ranks, for ordering
    for _ in range(max_levels):
        if len(set(word)) < 2:
            break
        b = 0  # ranks are re-ranked so that min letter is 0
        cuts = [j for j in range(1, len(word)) if word[j] == b and word[j - 1] != b]
        if len(cuts) < 3:
            break
        blocks = [tuple(word[cuts[t]:cuts[t + 1]]) for t in range(len(cuts) - 1)]
        distinct = sorted(set(blocks))  # tuple order = lexicographic order over ranks
        rank = {blk: r for r, blk in enumerate(distinct)}
        new_level_words = {r: "".join(level_words[c] for c in blk) for blk, r in rank.items()}
        word = [rank[blk] for blk in blocks]
        level_words = new_level_words
        levels.append((dict(level_words), word, distinct))
    return levels


def witnesses(x, levels, n):
    """w_0..w_n from the first n+1 levels; requires len(levels) >= n+1."""
    if len(levels) < n + 1:
        return None
    w = {}
    for i in range(1, n + 2):  # level i (1-based) = levels[i-1]; b_i = rank 0
        if i - 1 >= len(levels):
            return None
        w[n - i + 1] = levels[i - 1][0][0]
    return [w[j] for j in range(0, n + 1)]


def check(name, x, nmax):
    levels = derive(x)
    rows = []
    for li, (lw, word, _) in enumerate(levels, start=1):
        rows.append(f"{name} level {li}: |Sigma|={len(lw)} |x_i|={len(word)} "
                    f"letters(as level-1 words, by rank)={[lw[r] for r in sorted(lw)][:6]}"
                    f"{' ...' if len(lw) > 6 else ''}")
    # the derivation morphisms delta_{i+1} as words over level-i ranks
    for li in range(1, len(levels)):
        distinct = levels[li][2]
        if len(levels[li][1]) < 50:
            break
        rows.append(f"{name} delta_{li+1}: " + ", ".join(
            f"{r}->{''.join(map(str, blk))}" for r, blk in enumerate(distinct)))
    # self-similarity: does level i+1 (renamed by rank) have the same factors of
    # length <= 12 as level i, for i >= 2? (finite evidence only)
    for li in range(1, len(levels) - 1):
        a, b = levels[li][1], levels[li + 1][1]
        if len(b) < 400:
            break
        same = all(factors(a, L) == factors(b, L) for L in range(1, 13))
        sub = all(factors(b, L) <= factors(a, L) for L in range(1, 13))
        rows.append(f"{name} levels {li+1}->{li+2}: same factors up to length 12 (rank-renamed): {same}; "
                    f"level {li+2} factors subset of level {li+1}: {sub}")
    for n in range(2, nmax + 1):
        ws = witnesses(x, levels, n)
        if ws is None:
            rows.append(f"{name} n={n}: not enough levels in this prefix (unknown)")
            continue
        w0, wl = ws[0], ws[1:]
        s = "".join(wl)
        res = dict(
            n_sequence=is_n_sequence(wl),
            lyndon=all(is_lyndon(u) for u in wl),
            decreasing=all(wl[i] > wl[i + 1] for i in range(n - 1)),
            adjacent=adjacent_criterion(wl),
            n_division=is_n_division(wl) if n <= 7 else "not brute-forced",
            s_factor=s in x,
            w0_factor=w0 in x,
            w0_prefix_s=w0.startswith(s),
        )
        rows.append(f"{name} n={n}: |s|={len(s)} block lengths={[len(u) for u in wl]} "
                    + " ".join(f"{k}={v}" for k, v in res.items())
                    + (f" w=({', '.join(wl)})" if len(s) <= 80 else ""))
    return rows


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
    out = []
    out += check("fibonacci", fibonacci(N), 9)
    out += check("thue-morse", thue_morse(N), 9)
    out += check("sturmian-sqrt2", sturmian_sqrt2(N), 9)
    # level 1 vs level 2 for the Fibonacci word: compare the rank-renamed level-2 word
    # with the Fibonacci word itself
    fl = derive(fibonacci(N))
    x2 = "".join("ab"[r] for r in fl[1][1])
    fib = fibonacci(N)
    out.append("fibonacci: level-2 word (rank 0 -> a) factors of length <= 20 equal Fibonacci factors: "
               + str(all(factors(x2, L) == factors(fib[:len(x2)], L) for L in range(1, 21))))
    print("\n".join(out))
    open("descent.out", "w").write(f"prefix length N={N}\n" + "\n".join(out) + "\n")


if __name__ == "__main__":
    main()
