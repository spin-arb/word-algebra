"""Copy complexity versus factor complexity: exhaustive checks C0-C6 (see LOG.md).

Every function is written from the definitions (appcw p. 82 and pp. 410-411; KNP
arXiv:1910.02151v3 Definition II.1 and Definition II.3), independently of any
algorithm in the sources. Positions are 0-based; w[i:j] is the factor at [i, j).

Usage: python3 cx.py [section ...]   sections: c0 c1-c5 gamma fib (default: all)
"""
import itertools
import math
import sys
from fractions import Fraction

# --------------------------------------------------------------- measures

def p(w, k):
    """Factor complexity: number of distinct factors of length k."""
    return len({w[i:i + k] for i in range(len(w) - k + 1)})


def delta(w):
    """delta(w) = max_k p_w(k)/k, k in [1..n] (KNP Def. II.1)."""
    return max(Fraction(p(w, k), k) for k in range(1, len(w) + 1))


def earlier(w, i, j, overlap):
    """Does w[i:j] occur starting before i?  With overlap the occurrence may run into
    [i, j) (it must end before j: 'other than as a suffix', p. 410); without overlap
    it must end by i."""
    return w[i:j] in (w[:j - 1] if overlap else w[:i])


def s_fact(w, overlap=True):
    """s-factorisation (p. 410): fresh letter, else the longest factor with an earlier copy."""
    out, i, n = [], 0, len(w)
    while i < n:
        if w[i] not in w[:i]:
            L = 1
        else:
            L = 1
            while i + L < n and earlier(w, i, i + L + 1, overlap):
                L += 1
        out.append(w[i:i + L])
        i += L
    return out


def lz_fact(w, overlap=True):
    """Lempel-Ziv factorisation (p. 411): the shortest factor with no earlier copy;
    the last factor may be a remainder that has one."""
    out, i, n = [], 0, len(w)
    while i < n:
        L = 1
        while i > 0 and i + L <= n and earlier(w, i, i + L, overlap):
            L += 1
        L = min(L, n - i)
        out.append(w[i:i + L])
        i += L
    return out


def lz78_fact(w):
    """Dictionary factorisation of p. 82: x_i shortest prefix of the rest not in
    {x_0, ..., x_{i-1}} (x_0 empty); a final remainder u is a prefix of some x_i."""
    seen, out, i, n = {""}, [], 0, len(w)
    while i < n:
        L = 1
        while i + L <= n and w[i:i + L] in seen:
            L += 1
        if i + L > n:  # remainder, already a dictionary word
            out.append(w[i:])
            break
        seen.add(w[i:i + L])
        out.append(w[i:i + L])
        i += L
    return out


def opt_parse(w, overlap=True):
    """Minimum number of phrases, each a single letter or a factor of length >= 2 with
    an earlier copy (overlapping or not)."""
    n = len(w)
    best = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        b = 1 + best[i + 1]
        L = 2
        while i + L <= n and earlier(w, i, i + L, overlap):
            b = min(b, 1 + best[i + L])
            L += 1
        best[i] = b
    return best[0]


def runs(w):
    """Maximal repetitions (exponent >= 2) with their least period: {(start, end_excl): p}."""
    n, R = len(w), {}
    for q in range(1, n // 2 + 1):
        j = 0
        while j < n - q:
            if w[j] != w[j + q]:
                j += 1
                continue
            a = j
            while j < n - q and w[j] == w[j + q]:
                j += 1
            if j - a >= q:  # [a, j + q) has period q and length >= 2q
                key = (a, j + q)
                if key not in R:
                    R[key] = q
    return R


def forced(w):
    """Overlapping s-factors with no non-overlapping earlier copy:
    list of (start, length, least copy distance)."""
    out, i = [], 0
    for f in s_fact(w, True):
        L = len(f)
        if L >= 2 and f not in w[:i]:
            d = min(d for d in range(1, i + 1) if w[i - d:i - d + L] == f)
            out.append((i, L, d))
        i += L
    return out


def is_attractor(w, G):
    G = set(G)
    for u in {w[i:j] for i in range(len(w)) for j in range(i + 1, len(w) + 1)}:
        k = len(u)
        if not any(w[s:s + k] == u and any(s <= g < s + k for g in G) for s in range(len(w) - k + 1)):
            return False
    return True


def gamma(w):
    """Smallest string attractor (KNP Def. II.3), as a hitting set of occurrence unions."""
    n = len(w)
    masks = set()
    for u in {w[i:j] for i in range(n) for j in range(i + 1, n + 1)}:
        k, m = len(u), 0
        for s in range(n - k + 1):
            if w[s:s + k] == u:
                m |= ((1 << k) - 1) << s
        masks.add(m)
    masks = [m for m in masks if not any(o != m and o & m == o for o in masks)]
    for size in range(1, n + 1):
        for G in itertools.combinations(range(n), size):
            g = sum(1 << x for x in G)
            if all(g & m for m in masks):
                return size
    return n


def ends(fs):
    out, i = [], 0
    for f in fs:
        i += len(f)
        out.append(i - 1)
    return out


def clog2(x):
    """ceil(log2 x) for a Fraction x >= 1."""
    k = 0
    while 2 ** k < x:
        k += 1
    return k

# --------------------------------------------------------------- checks

FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + info if info else ""))
    if not ok:
        FAILS.append(name)


def words(alpha, n):
    for t in itertools.product(alpha, repeat=n):
        yield "".join(t)


def c0():
    print("== C0 printed examples")
    w = "1100101010000"
    bar = lambda fs: "|".join(fs)
    check("p. 411 s-factorisation", bar(s_fact(w)) == "1|1|0|0|10|1010|000", bar(s_fact(w)))
    check("p. 411 s-factorisation, non-overlapping", bar(s_fact(w, False)) == "1|1|0|0|10|10|100|00", bar(s_fact(w, False)))
    check("p. 411 LZ factorisation", bar(lz_fact(w)) == "1|10|01|010100|00", bar(lz_fact(w)))
    check("p. 411 LZ factorisation, non-overlapping", bar(lz_fact(w, False)) == "1|10|01|010|1000|0", bar(lz_fact(w, False)))
    f = fib_word(200)
    got = lz78_fact(f)[:9]
    check("p. 82 dictionary factorisation of the Fibonacci word",
          got == ["a", "b", "aa", "ba", "baa", "baab", "ab", "aab", "aba"], str(got))


def per_word(w, stats):
    n = len(w)
    zs, zso = s_fact(w, True), s_fact(w, False)
    zl, zlo = lz_fact(w, True), lz_fact(w, False)
    a, b, c, d = len(zs), len(zso), len(zl), len(zlo)
    m78 = len(lz78_fact(w))
    # C1 greedy optimality
    if opt_parse(w, True) != a or opt_parse(w, False) != b:
        stats["C1"].append(w)
    # C2 sandwich
    if not (c <= a <= 2 * c and d <= b <= 2 * d):
        stats["C2"].append(w)
    if not (a <= 2 * c - 1 and b <= 2 * d - 1 and c <= d):
        stats["C2-sharp"].append(w)
    if c > m78:
        stats["C2-78"].append(w)
    # C3 delta <= z_LZ (gamma separately); attractor property of phrase ends
    dl = delta(w)
    if not dl <= c:
        stats["C3"].append(w)
    if n <= 12 and not (is_attractor(w, ends(zl)) and is_attractor(w, ends(zs))):
        stats["C2-attr"].append(w)
    # C4 periodicity charge
    R = runs(w)
    F = forced(w)
    hosts = []
    extra = 0
    for (i, L, dd) in F:
        e = Fraction(L + dd, dd)
        extra += clog2(e) - 1
        hs = [(s, t) for (s, t), q in R.items() if s <= i - dd and t >= i + L and dd % q == 0]
        if len(hs) != 1 or Fraction(hs[0][1] - hs[0][0], R[hs[0]]) <= 2:
            stats["C4-host"].append(w)
        hosts += hs
    if len(set(hosts)) != len(hosts):
        stats["C4-inj"].append(w)
    run_extra = sum(clog2(Fraction(t - s, q)) - 1 for (s, t), q in R.items() if Fraction(t - s, q) > 2)
    if not (a <= b <= a + extra <= a + run_extra):
        stats["C4"].append(w)
    stats["gap"] = max(stats["gap"], (b - a, w))
    if b == a + extra and extra > 0:
        stats["C4-tight"] += 1
    # C5 growth
    E = max([Fraction(t - s, q) for (s, t), q in R.items()], default=Fraction(0))
    base = max(Fraction(2), E)
    if not Fraction(n) <= base ** (a - 1):
        stats["C5"].append(w)
    # extremes
    stats["maxratio_s_lz"] = max(stats["maxratio_s_lz"], (Fraction(a, c), w))
    stats["max_z_over_delta"] = max(stats["max_z_over_delta"], (Fraction(a) / dl, w))


def c1_c5(alpha, nmax):
    print(f"== C1-C5 over all words on {alpha!r}, n = 1..{nmax}")
    for n in range(1, nmax + 1):
        stats = {k: [] for k in ["C1", "C2", "C2-sharp", "C2-78", "C2-attr", "C3", "C4-host", "C4-inj", "C4", "C5"]}
        stats.update(gap=(0, ""), maxratio_s_lz=(Fraction(0), ""), max_z_over_delta=(Fraction(0), ""), **{"C4-tight": 0})
        cnt = 0
        for w in words(alpha, n):
            per_word(w, stats)
            cnt += 1
        bad = {k: v for k, v in stats.items() if isinstance(v, list) and v}
        check(f"C1-C5 |A|={len(alpha)} n={n} ({cnt} words)", not bad,
              "; ".join(f"{k}: {len(v)} e.g. {v[0]}" for k, v in bad.items()) +
              f" | max z_no - z = {stats['gap'][0]} at {stats['gap'][1]}; max z_s/z_LZ = {stats['maxratio_s_lz'][0]} at {stats['maxratio_s_lz'][1]};"
              f" max z_s/delta = {stats['max_z_over_delta'][0]} at {stats['max_z_over_delta'][1]}; C4 bound attained with extra>0 on {stats['C4-tight']} words")


def c_gamma(alpha, nmax):
    print(f"== C3 delta <= gamma <= z_LZ on {alpha!r}, n = 1..{nmax}")
    for n in range(1, nmax + 1):
        bad, eq_dg, eq_gz, strict = [], 0, 0, None
        for w in words(alpha, n):
            g, dl, zl = gamma(w), delta(w), len(lz_fact(w))
            if not (dl <= g <= zl):
                bad.append(w)
            eq_gz += g == zl
            if dl < g and math.ceil(dl) < g and strict is None:
                strict = (w, dl, g)
        check(f"C3 |A|={len(alpha)} n={n}", not bad,
              f"{len(bad)} failures; gamma = z_LZ on {eq_gz} words; first word with ceil(delta) < gamma: {strict}")


def fib_word(n):
    a, b = "a", "ab"
    while len(b) < n:
        a, b = b, b + a
    return b[:n]


def c6():
    print("== C6 Fibonacci word")
    N = 3000
    f = fib_word(N)
    zs = s_fact(f)
    lens = [len(x) for x in zs]
    F = [1, 2]
    while F[-1] < N:
        F.append(F[-1] + F[-2])
    # literature: 'a', 'b', 'a', then reversals of finite Fibonacci words (Fici remark after Prop. 9)
    exp_lens = [1, 1, 1] + F[2:]
    full = lens[:-1]
    check("C6 s-factor lengths 1,1,1,3,5,8,... (all complete factors)", full == exp_lens[:len(full)], str(lens[:14]))
    fw = ["a", "ab"]
    while len(fw[-1]) < N:
        fw.append(fw[-1] + fw[-2])
    rev_ok = all(zs[k] == fw[k - 1][::-1] for k in range(3, len(zs) - 1))
    check("C6 s-factors from the 4th on are reversed finite Fibonacci words", rev_ok,
          " ".join(zs[:7]))
    ds = [delta(f[:n]) for n in range(2, 400)]
    check("C6 delta = 2 on every prefix of length 2..399", all(x == 2 for x in ds))
    rows = []
    for n in [10, 30, 100, 300, 1000, 3000]:
        w = f[:n]
        rows.append((n, len(s_fact(w)), len(s_fact(w, False)), len(lz_fact(w)), len(lz_fact(w, False)), len(lz78_fact(w)),
                     len(forced(w)), round(math.log(n, (1 + 5 ** .5) / 2), 2)))
    print("  n, z_s, z_s^no, z_LZ, z_LZ^no, dictionary, forced, log_phi n")
    for r in rows:
        print("  ", r)
    R = runs(f[:3000])
    big = max(Fraction(t - s, q) for (s, t), q in R.items())
    check("C6 the length-3000 prefix has runs of exponent >= 3 yet no forced s-factor",
          big >= 3 and not forced(f[:3000]), f"largest run exponent {big} = {float(big):.4f}")
    g = [(n, gamma(f[:n])) for n in range(2, 15)]
    check("C6 gamma(prefix) = 2 for prefixes of length 2..14", all(x == 2 for _, x in g), str(g))


if __name__ == "__main__":
    secs = sys.argv[1:] or ["c0", "c1-c5", "gamma", "fib"]
    if "c0" in secs:
        c0()
    if "c1-c5" in secs:
        c1_c5("ab", 16)
        c1_c5("abc", 10)
    if "gamma" in secs:
        c_gamma("ab", 12)
        c_gamma("abc", 7)
    if "fib" in secs:
        c6()
    print("FAILURES:", FAILS if FAILS else "none")
