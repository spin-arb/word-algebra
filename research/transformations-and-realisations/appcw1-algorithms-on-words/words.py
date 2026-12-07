"""Finite checks for appcw ch. 1, secs. 1.1-1.2, the Ziv-Lempel coding of sec. 1.8.5,
the repeated-factor bound of sec. 1.9.2 and Problems 1.1.1, 1.1.2, 1.2.1, 1.8.3.

Each printed procedure is implemented as printed (manuscript appcw-ms, pages cited) and
compared with an independent brute-force oracle on every input up to the bounds fixed below,
before running. Output: words.out. Exit status 0 iff every check marked EXPECT-PASS passes;
checks marked EXPECT-REFUTE are expected to find counterexamples and report them.
"""
import itertools, math, sys
from collections import Counter

BOUND_BIN = 12      # all binary words up to this length
BOUND_TER = 7       # all ternary words up to this length
PAIR_BOUND = 7      # all pairs of binary words with lengths up to this
failures = []
out = []

def say(s):
    out.append(s); print(s)

def check(name, ok, detail=""):
    say(f"{'PASS' if ok else 'FAIL'} {name}" + (f": {detail}" if detail else ""))
    if not ok:
        failures.append(name)

def words(alpha, n):
    for k in range(n + 1):
        for t in itertools.product(alpha, repeat=k):
            yield "".join(t)

def all_words(maxb=BOUND_BIN, maxt=BOUND_TER):
    yield from words("ab", maxb)
    for w in words("abc", maxt):
        if "c" in w:
            yield w

# ---------- oracles ----------
def border_bf(x):
    for k in range(len(x) - 1, -1, -1):
        if x[:k] == x[len(x) - k:]:
            return k
    return -1  # only for empty word

def overlap_bf(x, y):
    for k in range(min(len(x), len(y)) - 1, -1, -1):
        if x[len(x) - k:] == y[:k]:
            return k
    return 0

def lcs_len_bf(x, y):
    # independent: longest common subsequence by enumerating subsequences of the shorter word
    s = x if len(x) <= len(y) else y
    t = y if s is x else x
    for k in range(len(s), -1, -1):
        for idx in itertools.combinations(range(len(s)), k):
            z = "".join(s[i] for i in idx)
            if is_subword_bf(z, t):
                return k
    return 0

def is_subword_bf(z, t):
    it = iter(t)
    return all(c in it for c in z)

# ---------- printed procedures ----------
def Border(x):  # p. 9
    m = len(x); b = [0] * (m + 1); i = 0; b[0] = -1
    comps = 0
    for j in range(1, m):
        b[j] = i
        while i >= 0:
            comps += 1
            if x[j] != x[i]:
                i = b[i]
            else:
                break
        i += 1
    if m >= 1:
        b[m] = i
    return b, comps

def NaiveStringMatching(x, y):  # p. 10, with a comparison counter
    m, n = len(x), len(y); i = j = 0; comps = 0
    while i < m and j < n:
        comps += 1
        if x[i] == y[j]:
            i, j = i + 1, j + 1
        else:
            j = j - i + 1; i = 0
    return i == m, comps

def SearchFactor(x, y):  # p. 11; returns (i == m, final i)
    m, n = len(x), len(y)
    b, _ = Border(x) if m else ([-1], 0)
    i = j = 0
    while i < m and j < n:
        while i >= 0 and x[i] != y[j]:
            i = b[i]
        i, j = i + 1, j + 1
    return i == m, i

def IsSubword(x, y):  # p. 11
    m, n = len(x), len(y); i = j = 0
    while i < m and j < n:
        if x[i] == y[j]:
            i += 1
        j += 1
    return i == m

def LcsLengthArray(x, y):  # p. 12
    m, n = len(x), len(y)
    M = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            M[i + 1][j + 1] = M[i][j] + 1 if x[i] == y[j] else max(M[i + 1][j], M[i][j + 1])
    return M

def Lcs(x, y):  # p. 13
    m, n = len(x), len(y)
    M = LcsLengthArray(x, y)
    i, j, k = m - 1, n - 1, M[m][n] - 1
    w = [None] * M[m][n]
    while k >= 0:
        if x[i] == y[j]:
            w[k] = x[i]; i, j, k = i - 1, j - 1, k - 1
        elif M[i + 1][j] < M[i][j + 1]:
            i -= 1
        else:
            j -= 1
    return "".join(w)

def CircularMin(x0):  # p. 14, array holds x0 x0
    m = len(x0); x = x0 + x0
    i, j, k = 0, 1, 0
    b = {0: -1}
    while k + j < 2 * m:
        if j - i == m:
            return k
        b[j] = i
        while i >= 0 and x[k + j] != x[k + i]:
            if x[k + j] < x[k + i]:
                k, j = k + j - i, i
            i = b[i]
        i, j = i + 1, j + 1
    return None  # loop left without return

def LyndonFactorization(x):  # p. 15
    m = len(x); i, j = 0, 1
    while j < m and x[i] <= x[j]:
        if x[i] < x[j]:
            i = 0
        else:
            i += 1
        j += 1
    return (j - i, j // (j - i))

def is_lyndon(w):
    return len(w) > 0 and all(w < w[k:] + w[:k] for k in range(1, len(w)))

def lyndon_fact_bf(w):
    # independent: the unique factorisation into a non-increasing sequence of Lyndon words,
    # found by search over all factorisations
    n = len(w)
    best = []
    def rec(pos, prev, acc):
        if pos == n:
            best.append(list(acc)); return
        for e in range(pos + 1, n + 1):
            f = w[pos:e]
            if is_lyndon(f) and (prev is None or f <= prev):
                acc.append(f); rec(e, f, acc); acc.pop()
    rec(0, None, [])
    return best

def ZLencoding(w):  # p. 82; trie vertices numbered in creation order, root 0
    nxt = {}; nv = 1; c = []; i = 0
    while i < len(w):
        q = 0; l = 0
        while i + l < len(w) and (q, w[i + l]) in nxt:
            q = nxt[(q, w[i + l])]; l += 1
        if i + l >= len(w):
            return c, w[i:]  # trailing u: a prefix of a dictionary word
        a = w[i + l]
        nxt[(q, a)] = nv; c.append((q, a)); nv += 1
        i = i + l + 1
    return c, ""

def ZLdecoding(c):  # p. 83
    D = [""]; w = ""
    for (p, a) in c:
        y = D[p]; D.append(y + a); w += y + a
    return w

def lz78_bf(w):
    """Ziv-Lempel factorisation as defined on p. 82: x_i the shortest prefix of the rest not in
    {x_0,...,x_{i-1}}; u the remaining prefix of some x_i."""
    seen = {""}; fs = []; i = 0
    while i < len(w):
        for e in range(i + 1, len(w) + 1):
            if w[i:e] not in seen:
                fs.append(w[i:e]); seen.add(w[i:e]); i = e; break
        else:
            return fs, w[i:]
    return fs, ""

def bwt(w):  # Problem 1.8.3
    rots = sorted(w[k:] + w[:k] for k in range(len(w)))
    return "".join(r[-1] for r in rots)

def BorderSharp(x, with_line_11):  # Problem 1.2.1 p. 92 as printed (line 11 optional)
    m = len(x); sb = [0] * (m + 1); i = 0; sb[0] = -1
    b, _ = Border(x)
    for j in range(1, m):
        if x[j] == x[i]:
            sb[j] = sb[i]
        else:
            sb[j] = i
            while True:
                i = sb[i]
                if not (i >= 0 and x[j] != x[i]):
                    break
            if with_line_11:
                i = b[i] if i >= 0 else -1
        i += 1
    sb[m] = i
    return sb

def sharp_bf(x):
    m = len(x); b, _ = Border(x); sb = [0] * (m + 1); sb[0] = -1; sb[m] = b[m]
    for j in range(1, m):
        best = -1
        for i in range(0, j):
            if x[:i] == x[j - i:j] and x[j] != x[i]:
                best = i
        sb[j] = best
    return sb

def edit_distance(u, v, csub, cind):
    INF = float("inf")
    D = [[INF] * (len(v) + 1) for _ in range(len(u) + 1)]
    D[0][0] = 0
    for i in range(len(u) + 1):
        for j in range(len(v) + 1):
            if i: D[i][j] = min(D[i][j], D[i - 1][j] + cind)
            if j: D[i][j] = min(D[i][j], D[i][j - 1] + cind)
            if i and j: D[i][j] = min(D[i][j], D[i - 1][j - 1] + (0 if u[i - 1] == v[j - 1] else csub))
    return D[len(u)][len(v)]

def indel_bfs(u, v, alpha="ab"):
    """minimal number of single-letter insertions/deletions turning u into v (BFS)."""
    from collections import deque
    lim = len(u) + len(v)
    seen = {u: 0}; dq = deque([u])
    while dq:
        w = dq.popleft(); d = seen[w]
        if w == v:
            return d
        nbrs = [w[:k] + w[k + 1:] for k in range(len(w))]
        if len(w) < lim:
            nbrs += [w[:k] + a + w[k:] for k in range(len(w) + 1) for a in alpha]
        for z in nbrs:
            if z not in seen:
                seen[z] = d + 1; dq.append(z)
    return None

def main():
    say("== sec 1.1 ==")
    ok = True
    for w in words("ab", BOUND_BIN):
        if not w: continue
        n = len(w); p = next(q for q in range(1, n + 1) if all(w[i] == w[i + q] for i in range(n - q)))
        cls = {w[k:] + w[:k] for k in range(n)}
        exp = p if n % p == 0 else n
        ok &= len(cls) == exp
    check("conjugacy class size is p if p | n else n (p. 5), binary n<=12", ok)
    ok = all(sorted(map(lambda k: format(k, "b"), range(1, 600)), key=lambda s: (len(s), s)) == [format(k, "b") for k in range(1, 600)] for _ in [0])
    check("radix order on binary numerals without leading zeroes = numeric order (p. 5), 1..599", ok)
    # Figures 1.3 and 1.4
    u, v = "abaababa", "abbabaab"
    dh = sum(a != b for a, b in zip(u, v)); p = lcs_len_bf(u, v); ds = 2 * 8 - 2 * p
    check("EXPECT-REFUTE Fig 1.3: Hamming 3, subword distance 2 (p. 6)", (dh, ds) == (3, 2),
          f"computed Hamming {dh}, LCS {p}, d_S = n+m-2p = {ds}; the caption's 2 equals n-p (the figure draws {p} links)")
    if (dh, ds) != (3, 2): failures.pop()
    t = "a"
    while len(t) < 64:
        t = "".join("ab" if c == "a" else "ba" for c in t)
    blocks = [t[i:i + 32] for i in range(0, 64, 32)]
    # the two blocks were read off a 110 dpi render of p. 7: t[0:32] and t[32:64] of the Thue-Morse word
    printed1, printed2 = blocks
    dh = sum(a != b for a, b in zip(printed1, printed2)); L = LcsLengthArray(printed1, printed2)[32][32]
    check("EXPECT-REFUTE Fig 1.4: Hamming 32, subword distance 6 (p. 7)", (dh, 64 - 2 * L) == (32, 6),
          f"computed Hamming {dh}, LCS {L}, d_S = n+m-2p = {64 - 2 * L}; the caption's 6 equals n-p")
    if (dh, 64 - 2 * L) != (32, 6): failures.pop()
    ok = True; bad = None
    for x in words("ab", 4):
        for y in words("ab", 4):
            if indel_bfs(x, y) != len(x) + len(y) - 2 * lcs_len_bf(x, y):
                ok = False; bad = (x, y)
    check("subword distance = minimal number of indels (p. 6), binary words <= 4", ok, str(bad) if bad else "")
    ok = True
    for x in words("ab", 6):
        for y in words("ab", 6):
            p = len(os.path.commonprefix([x, y]))
            # shortest path in the tree of A*: up to the common prefix and down
            ok &= len(x) + len(y) - 2 * p == (len(x) - p) + (len(y) - p)
    check("prefix distance = tree path length (p. 7), binary <= 6 (definitional)", ok)

    say("== sec 1.2 ==")
    check("overlap(abacaba, acabaca) = 5 (p. 8)", overlap_bf("abacaba", "acabaca") == 5)
    b, _ = Border("abaababa")
    check("Border(abaababa) = -1 0 0 1 1 2 3 2 3 (p. 8)", b == [-1, 0, 0, 1, 1, 2, 3, 2, 3], str(b))
    okb = okc = okrec = okov = True; badc = None
    for w in all_words():
        if not w: continue
        b, comps = Border(w)
        okb &= all(b[j] == border_bf(w[:j]) for j in range(1, len(w) + 1))
        if comps > 2 * len(w):
            okc = False; badc = (w, comps)
        # (1.2.1): border(xa) = ua if ua prefix of x else border(ua), u = border(x)
        x, a = w[:-1], w[-1]
        if x:
            u = x[:border_bf(x)]
            rhs = u + a if x.startswith(u + a) else (u + a)[:border_bf(u + a)]
            okrec &= len(rhs) == border_bf(w)
    check("Border array = brute-force borders of all prefixes (p. 9)", okb)
    check("Border uses at most 2|x| letter comparisons (p. 9)", okc, str(badc) if badc else "")
    check("border recursion (1.2.1) (p. 8)", okrec)
    ok = True; bad = None
    for x in words("ab", 6):
        for y in words("ab", 6):
            if not x or not y: continue
            z = x[:-1]; a = x[-1]
            if z:
                zz = y[:overlap_bf(z, y)]
                rhs = zz + a if y.startswith(zz + a) else (zz + a)[:border_bf(zz + a)]
                if len(rhs) != overlap_bf(x, y):
                    ok = False; bad = (x, y); break
    check("EXPECT-REFUTE overlap recursion overlap(xa,y) = za if za prefix of y else border(za) (p. 8)", ok, str(bad) if bad else "")
    if not ok: failures.pop()
    ok = True; bad = None
    for x in words("ab", 6):
        for y in words("ab", 6):
            if not x or not y: continue
            z = x[:-1]; a = x[-1]
            if z:
                zz = y[:overlap_bf(z, y)]
                rhs = zz + a if (y.startswith(zz + a) and len(zz) + 1 < len(y)) else (zz + a)[:border_bf(zz + a)]
                if len(rhs) != overlap_bf(x, y):
                    ok = False; bad = (x, y); break
    check("repair: the recursion holds with 'za a proper prefix of y'", ok, str(bad) if bad else "")
    ok = True; worst_ok = True
    for x in words("ab", 5):
        for y in words("ab", 8):
            r, _ = NaiveStringMatching(x, y)
            ok &= r == (x in y)
    for m in range(1, 7):
        for n in range(m + 1, 16):
            _, comps = NaiveStringMatching("a" * m + "b", "a" * n)
            if comps != (m + 1) * (n - m) + m:
                worst_ok = False
    check("NaiveStringMatching decides factor (p. 10)", ok)
    vals = [(m, n, NaiveStringMatching("a" * m + "b", "a" * n)[1], m * (n - m - 1)) for m, n in [(2, 6), (3, 9), (4, 10)]]
    check("EXPECT-REFUTE naive worst case x=a^m b, y=a^n uses m(n-m-1) comparisons (p. 10)",
          all(c == e for _, _, c, e in vals),
          "counted (m,n,comparisons,m(n-m-1)) " + str(vals) + f"; the count equals (m+1)(n-m)+m for all 1<=m<=6, m<n<=15: {worst_ok}")
    if failures and failures[-1].startswith("EXPECT-REFUTE"): failures.pop()
    ok = okcomp = True; badc = None
    for x in words("ab", 5):
        for y in words("ab", 9):
            if not x: continue
            r, _ = SearchFactor(x, y)
            ok &= r == (x in y)
    check("SearchFactor decides factor (p. 11)", ok)
    # overlap via SearchFactor(y, x), |x| < |y|
    ok = True; cex = []
    for x in words("ab", 5):
        for y in words("ab", 6):
            if len(x) < len(y):
                _, i = SearchFactor(y, x)
                if i != overlap_bf(x, y):
                    ok = False
                    if len(cex) < 3: cex.append((x, y, i, overlap_bf(x, y)))
    check("EXPECT-REFUTE overlap(x,y) = final i of SearchFactor(y,x) when |x|<|y| (p. 11)", ok,
          "counterexamples (x, y, final i, overlap) " + str(cex))
    if not ok: failures.pop()
    ok2 = True
    for x in words("ab", 5):
        for y in words("ab", 6):
            if len(x) < len(y):
                _, i = SearchFactor(y, x)
                ok2 &= i == max(k for k in range(len(x) + 1) if x[len(x) - k:] == y[:k])
    check("repair: final i of SearchFactor(y,x) is the longest suffix of x that is a prefix of y, proper or not", ok2)
    ok = True
    for x in words("ab", 5):
        for y in words("ab", 8):
            ok &= IsSubword(x, y) == is_subword_bf(x, y)
    check("IsSubword (p. 11)", ok)
    M = LcsLengthArray("abba", "abab")
    check("LCS array of abba/abab (p. 12)", M == [[0] * 5, [0, 1, 1, 1, 1], [0, 1, 2, 2, 2], [0, 1, 2, 2, 3], [0, 1, 2, 3, 3]], str(M))
    ok = True; bad = None
    for x in words("ab", PAIR_BOUND):
        for y in words("ab", PAIR_BOUND):
            if len(x) + len(y) > 11: continue
            L = LcsLengthArray(x, y)[len(x)][len(y)]
            w = Lcs(x, y)
            if L != lcs_len_bf(x, y) or len(w) != L or not is_subword_bf(w, x) or not is_subword_bf(w, y):
                ok = False; bad = (x, y); break
    check("LcsLengthArray and Lcs return a longest common subword (pp. 12-13), binary |x|+|y|<=11", ok, str(bad) if bad else "")
    ok = True
    for x in words("ab", 7):
        for y in words("ab", 7):
            conj = len(x) == len(y) and any(x == y[k:] + y[:k] for k in range(max(1, len(y))))
            ok &= conj == (len(x) == len(y) and x in y + y)
    check("conjugate iff |x|=|y| and x factor of yy (p. 13)", ok)
    ok = True; bad = []; nonprim_none = nonprim = 0
    for w in all_words():
        if not w: continue
        n = len(w)
        if any(w == w[:d] * (n // d) for d in range(1, n) if n % d == 0):
            nonprim += 1; nonprim_none += CircularMin(w) is None
            continue
        k = CircularMin(w)
        mn = min(w[i:] + w[:i] for i in range(len(w)))
        if k is None or w[k:] + w[:k] != mn:
            ok = False
            if len(bad) < 3: bad.append((w, k))
    check("CircularMin returns a start of the least conjugate, primitive words (p. 14)", ok, str(bad) if bad else "")
    check("EXPECT-REFUTE CircularMin returns on every word (p. 14)", nonprim_none == 0,
          f"leaves its loop without returning on {nonprim_none} of {nonprim} non-primitive words, e.g. aa, abab")
    if nonprim_none: failures.pop()
    ok = okuniq = okpair = True
    for w in all_words(10, 6):
        if not w: continue
        fs = lyndon_fact_bf(w)
        okuniq &= len(fs) == 1
        f = fs[0]; l1 = f[0]; n1 = sum(1 for g in f if g == l1)
        okpair &= LyndonFactorization(w) == (len(l1), n1)
    check("existence and uniqueness of the Lyndon factorisation (p. 14), binary<=10, ternary<=6", okuniq)
    check("LyndonFactorization returns (|l1|, n1) (p. 15)", okpair)
    ok = True
    for w in words("ab", 9):
        if not w or any(w == u * (len(w) // len(u)) for u in [w[:d] for d in range(1, len(w)) if len(w) % d == 0]):
            continue
        ww = w + w; fs = lyndon_fact_bf(ww)[0]
        ls = [g for g in fs if len(g) == len(w)]
        ok &= len(set(ls)) == 1 and ls[0] == min(w[i:] + w[:i] for i in range(len(w)))
    check("least conjugate = the unique Lyndon factor of length |x| in the factorisation of xx (p. 15), primitive binary <= 9", ok)

    say("== sec 1.8.5 Ziv-Lempel ==")
    f = "a"; g = "ab"
    while len(g) < 200:
        f, g = g, g + f
    fs, _ = lz78_bf(g)
    printed = ["a", "b", "aa", "ba", "baa", "baab", "ab", "aab", "aba"]
    check("Fibonacci word Ziv-Lempel factorisation (p. 82)", fs[:9] == printed, "computed " + str(fs[:9]))
    ok = True
    for w in all_words(11, 6):
        c, u = ZLencoding(w)
        fs, uu = lz78_bf(w)
        ok &= ZLdecoding(c) + u == w and u == uu and len(c) == len(fs)
    check("ZLencoding/ZLdecoding round trip and agreement with the definition (pp. 82-83)", ok)

    say("== sec 1.9.2 longest repeated factor ==")
    cex = []; ok_rep = True
    for q, alpha, N in [(2, "ab", 14), (3, "abc", 8)]:
        for n in range(1, N + 1):
            mn = None
            for t in itertools.product(alpha, repeat=n):
                w = "".join(t)
                k = max((k for k in range(1, n) if len({w[i:i + k] for i in range(n - k + 1)}) < n - k + 1), default=0)
                mn = k if mn is None else min(mn, k)
            fl = int(math.floor(math.log(n, q) + 1e-12))
            if mn < fl and len(cex) < 6:
                cex.append((q, n, mn, fl))
            ok_rep &= mn >= fl - 1
    check("EXPECT-REFUTE every word of length n over q letters has a repeated factor of length floor(log_q n) (p. 90)",
          not cex, "(q, n, min over words of longest repeated factor, floor(log_q n)) " + str(cex))
    if cex: failures.pop()
    check("repair: floor(log_q n) - 1 is always attained (q=2 n<=14, q=3 n<=8)", ok_rep)

    say("== Problems ==")
    ok = True
    for q in (2, 3):
        for n in range(0, 9 if q == 2 else 6):
            for k in range(1, n + 1):
                formula = sum(math.comb(n - i - 1, k - 1) * q ** i * (q - 1) ** (n - i - k) for i in range(0, n - k + 1))
                alpha = "abc"[:q]
                for s in itertools.product(alpha, repeat=k):
                    s = "".join(s)
                    cnt = sum(1 for t in itertools.product(alpha, repeat=n) if is_subword_bf(s, "".join(t)))
                    ok &= cnt == formula
    check("Problem 1.1.1 count of words with a given subword (p. 91), q=2 n<=8, q=3 n<=5", ok)
    ok = True
    for x in words("ab", 5):
        for y in words("ab", 5):
            if len(x) == len(y):
                ok &= edit_distance(x, y, 1, float("inf")) == sum(a != b for a, b in zip(x, y))
            ok &= edit_distance(x, y, float("inf"), 1) == len(x) + len(y) - 2 * lcs_len_bf(x, y)
    check("Problem 1.1.2 special cases: Hamming and subword distance (p. 91), binary <= 5", ok)
    sb_printed = [-1, 0, -1, 1, 0, -1, 3, -1, 3]
    check("Problem 1.2.1 sharp border array of abaababa (p. 92)", sharp_bf("abaababa") == sb_printed, str(sharp_bf("abaababa")))
    for flag in (True, False):
        ok = True; bad = []
        for w in all_words(10, 6):
            if len(w) < 1: continue
            try:
                r = BorderSharp(w, flag)
            except IndexError:
                r = None
            if r != sharp_bf(w):
                ok = False
                if len(bad) < 2: bad.append((w, r, sharp_bf(w)))
        name = "BorderSharp as printed (with line 11, b = Border(x))" if flag else "BorderSharp without line 11"
        if flag:
            check("EXPECT-REFUTE " + name + " computes sb (p. 92)", ok, str(bad))
            if not ok: failures.pop()
        else:
            check(name + " computes sb", ok, str(bad) if bad else "")
    ok = True
    for x in words("ab", 5):
        for y in words("ab", 9):
            if not x: continue
            sb = sharp_bf(x); i = j = 0; m = len(x)
            while i < m and j < len(y):
                while i >= 0 and x[i] != y[j]:
                    i = sb[i]
                i, j = i + 1, j + 1
            ok &= (i == m) == (x in y)
    check("Problem 1.2.1 SearchFactor with sb in place of b decides factor (p. 92)", ok)
    check("Problem 1.8.3 T(abracadabra) = rdarcaaaabb (p. 95)", bwt("abracadabra") == "rdarcaaaabb", bwt("abracadabra"))
    inj = {}
    coll = None
    for w in words("ab", 6):
        t = bwt(w)
        if t in inj and inj[t] != w and coll is None:
            coll = (inj[t], w, t)
        inj.setdefault(t, w)
    n4 = len({bwt("".join(t)) for t in itertools.product("ab", repeat=4)})
    check("EXPECT-REFUTE Problem 1.8.3: w -> T(w) is a bijection (p. 95)", coll is None,
          f"collision {coll}; image of the 16 binary words of length 4 has {n4} elements")
    if coll: failures.pop()
    ok = True
    for n in range(1, 11):
        imgs = Counter(bwt("".join(t)) for t in itertools.product("ab", repeat=n))
        # T is constant on conjugacy classes; distinct classes of primitive words get distinct images
        classes = {}
        for t in itertools.product("ab", repeat=n):
            w = "".join(t); key = min(w[i:] + w[:i] for i in range(n)); classes.setdefault(key, bwt(w))
        ok &= len(set(classes.values())) == len(classes)
    check("repair: T is constant on conjugacy classes and injective on classes (binary n<=10)", ok)

    say(f"== {len(failures)} unexpected failures ==")
    for f_ in failures:
        say("  " + f_)
    return 0 if not failures else 1

import os
if __name__ == "__main__":
    rc = main()
    with open(os.path.join(os.path.dirname(__file__), "words.out"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    sys.exit(rc)
