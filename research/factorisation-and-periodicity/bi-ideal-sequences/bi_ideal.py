#!/usr/bin/env python3
"""Bi-ideal sequences, canonical factorisations and n-divisions (acow ch. 4, sec. 4.1-4.2).

Exhaustive checks of the hypotheses frozen in LOG.md. Words are Python strings
over 'a' < 'b' < 'c'; comparison of equal-length strings is lexicographic order.
Run: python3 bi_ideal.py [section ...]   sections: examples degree corr division boundary census
"""
import itertools
import sys
from functools import lru_cache


def words(alpha, n):
    return ("".join(t) for t in itertools.product(alpha, repeat=n))


def border_lengths(f):
    """Lengths of nonempty proper borders of f, decreasing (failure-function chain)."""
    m = len(f)
    pi = [0] * m
    k = 0
    for i in range(1, m):
        while k and f[i] != f[k]:
            k = pi[k - 1]
        if f[i] == f[k]:
            k += 1
        pi[i] = k
    out = []
    b = pi[-1] if m else 0
    while b:
        out.append(b)
        b = pi[b - 1]
    return out


# ---------- degree ----------

def degree_greedy(f):
    """H2: walk the border chain once, each time taking the longest border of length <= half the current one."""
    chain = border_lengths(f)
    cur, d = len(f), 1
    for b in chain:  # decreasing
        if 2 * b <= cur:
            cur, d = b, d + 1
    return d


@lru_cache(maxsize=None)
def degree_recursive(f):
    """H1: the definition read backwards (max over all short borders)."""
    best = 0
    for b in border_lengths(f):
        if 2 * b <= len(f):
            best = max(best, degree_recursive(f[:b]))
    return 1 + best


def degree_forward(alpha, L):
    """Independent forward computation: build every bi-ideal step u -> u g u, |ugu| <= L.

    Returns dict word -> maximal order of a bi-ideal sequence ending at it."""
    deg = {}
    for ell in range(1, L + 1):
        for u in words(alpha, ell):
            deg.setdefault(u, 1)
    for ell in range(1, L // 2 + 1):  # increasing length: deg[u] final before u is extended
        for u in words(alpha, ell):
            du = deg[u]
            for glen in range(0, L - 2 * ell + 1):
                for g in words(alpha, glen):
                    w = u + g + u
                    if deg[w] < du + 1:
                        deg[w] = du + 1
    return deg


# ---------- correspondences ----------

def bi_ideal_sequences(f):
    """All bi-ideal sequences (f_1, ..., f_n = f) of every order, as tuples."""
    out = [(f,)]
    for b in border_lengths(f):
        if 2 * b <= len(f):
            for s in bi_ideal_sequences(f[:b]):
                out.append(s + (f,))
    return out


def is_bi_ideal(seq):
    if not seq or not seq[0]:
        return False
    for u, v in zip(seq, seq[1:]):
        if not (v.startswith(u) and v.endswith(u) and 2 * len(u) <= len(v)):
            return False
    return True


def compositions(f, n):
    """All factorisations of f into n nonempty words."""
    m = len(f)
    for cuts in itertools.combinations(range(1, m), n - 1):
        idx = (0,) + cuts + (m,)
        yield tuple(f[idx[i]:idx[i + 1]] for i in range(n))


def is_n_sequence(w):
    return all(w[i].startswith("".join(w[i + 1:])) for i in range(len(w) - 1))


def is_inverse_n_sequence(w):
    return all(w[i + 1].endswith("".join(w[:i + 1])) for i in range(len(w) - 1))


def canonical(seq):
    """Bi-ideal sequence -> canonical factorisation (w_1..w_n): w_n = f_1, w_{n-i} = f_i g_i."""
    n = len(seq)
    w = [None] * n
    w[n - 1] = seq[0]
    for i in range(1, n):
        fi, fnext = seq[i - 1], seq[i]
        g = fnext[len(fi):len(fnext) - len(fi)]
        w[n - 1 - i] = fi + g
    return tuple(w)


def inverse_canonical(seq):
    """Bi-ideal sequence -> inverse canonical factorisation: w'_1 = f_1, w'_{i+1} = g_i f_i."""
    w = [seq[0]]
    for i in range(1, len(seq)):
        fi, fnext = seq[i - 1], seq[i]
        g = fnext[len(fi):len(fnext) - len(fi)]
        w.append(g + fi)
    return tuple(w)


def from_n_sequence(w):
    n = len(w)
    return tuple("".join(w[n - i:]) for i in range(1, n + 1))


def from_inverse_n_sequence(w):
    return tuple("".join(w[:i]) for i in range(1, len(w) + 1))


def zimin_morphism(seq):
    """Bi-ideal sequence -> h with h(x_1) = f_1, h(x_{i+1}) = g_i (may be empty)."""
    h = [seq[0]]
    for i in range(1, len(seq)):
        fi, fnext = seq[i - 1], seq[i]
        h.append(fnext[len(fi):len(fnext) - len(fi)])
    return tuple(h)


def zimin_image(h):
    z = h[0]
    for g in h[1:]:
        z = z + g + z
    return z


def zimin_preimages(f, n):
    """All h = (h_1 nonempty, h_2..h_n possibly empty) with h(Z_n) = f, by length search."""
    m = len(f)
    out = []
    # |h(Z_n)| = 2^{n-1}|h_1| + sum_{i>=2} 2^{n-i}|h_i|
    weights = [2 ** (n - 1)] + [2 ** (n - i) for i in range(2, n + 1)]

    def rec(i, rem, lens):
        if i == n:
            if rem == 0:
                yield tuple(lens)
            return
        lo = 1 if i == 0 else 0
        for ell in range(lo, rem // weights[i] + 1):
            yield from rec(i + 1, rem - ell * weights[i], lens + [ell])

    for lens in rec(0, m, []):
        h = [f[:lens[0]]]
        cur = h[0]
        ok = True
        for ell in lens[1:]:
            g = f[len(cur):len(cur) + ell]
            cur = cur + g + cur
            if not f.startswith(cur):
                ok = False
                break
            h.append(g)
        if ok and cur == f:
            out.append(tuple(h))
    return out


# ---------- n-divisions ----------

def is_division_brute(w, inverse=False):
    base = "".join(w)
    for perm in itertools.permutations(range(len(w))):
        if perm == tuple(range(len(w))):
            continue
        p = "".join(w[i] for i in perm)
        if inverse:
            if not p > base:
                return False
        elif not p < base:
            return False
    return True


def adjacent_criterion(w, inverse=False):
    for i in range(len(w) - 1):
        a, b = w[i + 1] + w[i], w[i] + w[i + 1]
        if inverse:
            if not a > b:
                return False
        elif not a < b:
            return False
    return True


# ---------- sections ----------

def sec_examples():
    print("== H5 source examples ==")
    f = "abababababa"
    seqs = [s for s in bi_ideal_sequences(f) if len(s) == degree_greedy(f)]
    print("abababababa degree", degree_greedy(f), "max-order sequences", seqs)
    print("  canonical factorisations", [canonical(s) for s in seqs])
    s = ("a", "aba", "ababaaba")
    print("Ex 4.2.1 bi-ideal", is_bi_ideal(s), "canonical", canonical(s), "inverse", inverse_canonical(s))
    w = "ababbaba"
    for n in (3, 4):
        divs = [c for c in compositions(w, n) if is_division_brute(c)]
        print(f"Ex 4.2.3 {w}: {n}-divisions", divs)
    print("  (ababb,ab,a) is n-seq", is_n_sequence(("ababb", "ab", "a")),
          "; (a,ba,bbaba) inverse 3-division", is_division_brute(("a", "ba", "bbaba"), inverse=True),
          "inverse n-seq", is_inverse_n_sequence(("a", "ba", "bbaba")))
    fib = ["b", "a"]
    while len(fib) < 16:
        fib.append(fib[-1] + fib[-2])
    ok_even = all(fib[2 * k] == fib[2 * k - 2] + fib[2 * k - 3] + fib[2 * k - 2] for k in range(2, 8))
    ok_odd = all(fib[2 * k + 1] == fib[2 * k - 1] + fib[2 * k - 2] + fib[2 * k - 1] for k in range(1, 7))
    even = tuple(fib[2 * k] for k in range(1, 8))
    odd = tuple(fib[2 * k + 1] for k in range(0, 7))
    print("Ex 4.1.1 Fibonacci identities even", ok_even, "odd", ok_odd,
          "bi-ideal even", is_bi_ideal(even), "odd", is_bi_ideal(odd))
    print("  degrees of f_n, n=1..15:", [degree_greedy(fib[n]) for n in range(1, 16)])


def sec_degree(alpha, L):
    fwd = degree_forward(alpha, L)
    bad = []
    hist = {}
    for ell in range(1, L + 1):
        for f in words(alpha, ell):
            g, r, d = degree_greedy(f), degree_recursive(f), fwd[f]
            if not (g == r == d):
                bad.append((f, g, r, d))
            hist[(ell, d)] = hist.get((ell, d), 0) + 1
    degree_recursive.cache_clear()
    print(f"== H1/H2 degree, alphabet {alpha}, lengths 1..{L}: {sum(hist.values())} words, mismatches {len(bad)}")
    if bad:
        print("  first", sorted(bad, key=lambda t: (len(t[0]), t[0]))[:5])
    return hist


def sec_corr(alpha, L):
    checked = mism = 0
    for ell in range(1, L + 1):
        for f in words(alpha, ell):
            seqs = bi_ideal_sequences(f)
            dmax = max(len(s) for s in seqs)
            for n in range(1, dmax + 2):  # one beyond the degree: all sets must be empty there
                bis = sorted(s for s in seqs if len(s) == n)
                nseq = sorted(c for c in compositions(f, n) if is_n_sequence(c))
                iseq = sorted(c for c in compositions(f, n) if is_inverse_n_sequence(c))
                zim = sorted(zimin_preimages(f, n))
                ok = (sorted(canonical(s) for s in bis) == nseq
                      and sorted(inverse_canonical(s) for s in bis) == iseq
                      and sorted(zimin_morphism(s) for s in bis) == zim
                      and all(from_n_sequence(canonical(s)) == s for s in bis)
                      and all(from_inverse_n_sequence(inverse_canonical(s)) == s for s in bis)
                      and all(zimin_image(h) == f for h in zim)
                      and all(is_bi_ideal(from_n_sequence(c)) for c in nseq)
                      and all(is_bi_ideal(from_inverse_n_sequence(c)) for c in iseq))
                # reciprocity, Prop 4.2.2: w'_1..w'_{i+1} = f_{i+1} = w_{n-i}..w_n
                for s in bis:
                    w, wp = canonical(s), inverse_canonical(s)
                    for i in range(n):
                        if not ("".join(wp[:i + 1]) == s[i] == "".join(w[n - 1 - i:])):
                            ok = False
                checked += 1
                if not ok:
                    mism += 1
                    if mism <= 3:
                        print("  MISMATCH", f, n)
    print(f"== H3 correspondences, alphabet {alpha}, lengths 1..{L}: (word, n) pairs {checked}, mismatches {mism}")


def sec_division(alpha, L, ns=(2, 3, 4)):
    stats = {}
    for n in ns:
        for kind, test in (("n-seq", is_n_sequence), ("inv-n-seq", is_inverse_n_sequence)):
            tot = mism = divs = invdivs = 0
            for ell in range(n, L + 1):
                for f in words(alpha, ell):
                    for c in compositions(f, n):
                        if not test(c):
                            continue
                        tot += 1
                        for inv in (False, True):
                            b, a = is_division_brute(c, inv), adjacent_criterion(c, inv)
                            if b != a:
                                mism += 1
                                if mism <= 3:
                                    print("  MISMATCH", kind, c, "inverse" if inv else "")
                            if b:
                                if inv:
                                    invdivs += 1
                                else:
                                    divs += 1
            stats[(n, kind)] = (tot, divs, invdivs, mism)
            print(f"== H4 {kind} n={n}, alphabet {alpha}, product length <= {L}: sequences {tot}, "
                  f"divisions {divs}, inverse divisions {invdivs}, mismatches {mism}")
    return stats


def sec_boundary(alpha, L, ns=(3, 4)):
    """Exploratory: drop the n-sequence hypothesis."""
    for n in ns:
        tot = fp = fn_ = 0
        first = None
        for ell in range(n, L + 1):
            for f in words(alpha, ell):
                for c in compositions(f, n):
                    tot += 1
                    b, a = is_division_brute(c), adjacent_criterion(c)
                    if a and not b:
                        fp += 1
                        if first is None:
                            first = c
                    if b and not a:
                        fn_ += 1
        print(f"== boundary n={n}, alphabet {alpha}, all compositions with product length <= {L}: {tot}; "
              f"adjacent-true but not division {fp} (first {first}); division but adjacent-false {fn_}")


def sec_census(alpha, L):
    hist = sec_degree(alpha, L)
    maxd = max(d for (_, d) in hist)
    print(f"== census alphabet {alpha}: words of length m by degree d (rows m, columns d = 1..{maxd})")
    for ell in range(1, L + 1):
        print(ell, [hist.get((ell, d), 0) for d in range(1, maxd + 1)])


if __name__ == "__main__":
    secs = sys.argv[1:] or ["examples", "degree", "corr", "division", "boundary"]
    for s in secs:
        if s == "examples":
            sec_examples()
        elif s == "degree":
            sec_degree("ab", 20)
            sec_degree("abc", 12)
        elif s == "corr":
            sec_corr("ab", 14)
            sec_corr("abc", 9)
        elif s == "division":
            sec_division("ab", 12)
            sec_division("abc", 8)
        elif s == "boundary":
            sec_boundary("ab", 10)
        elif s == "census":
            sec_census("ab", 20)
        elif s == "extended":
            pass  # run after definitions below


# ---------- extension (appended after the frozen run; see LOG.md deviations) ----------

def n_sequences_upto(alpha, n, L):
    """All n-sequences with product length <= L, built backwards: w_n any word, w_i = (w_{i+1}..w_n) x."""
    def rec(suffix_words, suffix_len):
        if len(suffix_words) == n:
            yield tuple(suffix_words)
            return
        tail = "".join(suffix_words)
        # new w = tail + x, |x| >= 0, product length suffix_len + |w| <= L
        for xl in range(0, L - suffix_len - len(tail) + 1):
            for x in words(alpha, xl):
                w = tail + x
                yield from rec([w] + suffix_words, suffix_len + len(w))
    for ell in range(1, L + 1):
        for w in words(alpha, ell):
            yield from rec([w], ell)


def omega_value(w, alpha):
    """r(w) = value of 0.www... in base k+1 with digits 1..k, as an exact fraction."""
    from fractions import Fraction
    B = len(alpha) + 1
    v = 0
    for ch in w:
        v = v * B + alpha.index(ch) + 1
    return Fraction(v, B ** len(w) - 1)


def sec_extended():
    for alpha, L in (("ab", 18), ("abc", 12)):
        tot = mism = divs = invdivs = omega_mism = 0
        for c in n_sequences_upto(alpha, 4, L):
            assert is_n_sequence(c) and len("".join(c)) <= L
            tot += 1
            for inv in (False, True):
                b, a = is_division_brute(c, inv), adjacent_criterion(c, inv)
                mism += b != a
                if b:
                    divs += not inv
                    invdivs += inv
        print(f"== H4 extension n-seq n=4, alphabet {alpha}, product length <= {L}: sequences {tot}, "
              f"divisions {divs}, inverse divisions {invdivs}, mismatches {mism}")
    # general tuples: division <=> strictly decreasing omega values; and xy<yx <=> r(x)<r(y)
    for alpha, L in (("ab", 9), ("abc", 6)):
        pairs = bad_pairs = 0
        allw = [w for ell in range(1, L + 1) for w in words(alpha, ell)]
        rv = {w: omega_value(w, alpha) for w in allw}
        for x in allw:
            for y in allw:
                pairs += 1
                if ((x + y < y + x) != (rv[x] < rv[y])) or ((x + y == y + x) != (rv[x] == rv[y])):
                    bad_pairs += 1
        print(f"== omega lemma alphabet {alpha}, all pairs of words of length <= {L}: {pairs}, mismatches {bad_pairs}")
    for alpha, L, n in (("ab", 11, 3), ("ab", 11, 4), ("abc", 7, 4)):
        tot = mism = divs = 0
        for ell in range(n, L + 1):
            for f in words(alpha, ell):
                for c in compositions(f, n):
                    tot += 1
                    rs = [omega_value(w, alpha) for w in c]
                    dec = all(rs[i] > rs[i + 1] for i in range(n - 1))
                    b = is_division_brute(c)
                    divs += b
                    mism += dec != b
        print(f"== general tuples n={n}, alphabet {alpha}, product length <= {L}: {tot}, divisions {divs}, "
              f"mismatches (division vs strictly decreasing omega value) {mism}")


if __name__ == "__main__" and "extended" in sys.argv[1:]:
    sec_extended()
