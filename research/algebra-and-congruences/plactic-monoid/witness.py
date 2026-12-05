#!/usr/bin/env python3
"""Exhaustive computational witnesses for the plactic-monoid investigation.

Conventions follow acow ch. 5 (manuscript p. 145): a tableau is stored as a
list of rows, bottom (longest) row first; each row is a nondecreasing tuple;
columns strictly increase upwards.  The tableau word reads rows top to bottom.
Letters are integers 1..n with the usual order.

Every check prints one line `PASS name: detail` or `FAIL name: detail`; the
process exits nonzero if any check fails.  Ranges are those frozen in log.md.
"""
from __future__ import annotations

import itertools
import sys
from collections import Counter, defaultdict
from math import factorial

FAILS: list[str] = []


def report(name: str, ok: bool, detail: str) -> None:
    print(("PASS " if ok else "FAIL ") + name + ": " + detail)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- insertion

def row_insert(row: tuple, x: int):
    """Insert x into a row; return (new_row, bumped letter or None)."""
    for i, y in enumerate(row):
        if y > x:
            return row[:i] + (x,) + row[i + 1:], y
    return row + (x,), None


def insert(T: list, x: int) -> list:
    T = list(T)
    r = 0
    while True:
        if r == len(T):
            T.append((x,))
            return T
        T[r], x = row_insert(T[r], x)
        if x is None:
            return T
        r += 1


def insert_with_cell(T: list, x: int):
    T = list(T)
    r = 0
    while True:
        if r == len(T):
            T.append((x,))
            return T, (r, 0)
        new, b = row_insert(T[r], x)
        T[r] = new
        if b is None:
            return T, (r, len(new) - 1)
        x, r = b, r + 1


def P(w) -> tuple:
    T: list = []
    for x in w:
        T = insert(T, x)
    return tuple(T)


def PQ(w):
    T: list = []
    Q: list = []
    for k, x in enumerate(w, 1):
        T, (r, c) = insert_with_cell(T, x)
        if r == len(Q):
            Q.append(())
        Q[r] = Q[r] + (k,)
    return tuple(T), tuple(Q)


def word_of(T) -> tuple:
    return tuple(x for row in reversed(T) for x in row)


def shape(T) -> tuple:
    return tuple(len(r) for r in T)


def rows_factor(w) -> list:
    """Factor a word into maximal nondecreasing rows (left to right)."""
    rows, cur = [], []
    for x in w:
        if cur and x < cur[-1]:
            rows.append(tuple(cur))
            cur = []
        cur.append(x)
    if cur:
        rows.append(tuple(cur))
    return rows


def is_tableau_word(w) -> bool:
    rows = rows_factor(w)  # top row first
    for u, v in zip(rows, rows[1:]):  # u above v: u dominates v
        if len(u) > len(v) or any(u[i] <= v[i] for i in range(len(u))):
            return False
    return True


def tableau_of_word(w):
    return tuple(reversed(rows_factor(w)))


def is_tableau(T) -> bool:
    if any(len(T[i]) < len(T[i + 1]) for i in range(len(T) - 1)):
        return False
    if any(r[i] > r[i + 1] for r in T for i in range(len(r) - 1)):
        return False
    return all(T[i][j] < T[i + 1][j] for i in range(len(T) - 1) for j in range(len(T[i + 1])))


# ------------------------------------------------------------------- inverse

def reverse_bump(T: list, r: int):
    """Remove the last box of row r and reverse-bump down to row 0."""
    T = [tuple(row) for row in T]
    y = T[r][-1]
    T[r] = T[r][:-1]
    for j in range(r - 1, -1, -1):
        row = T[j]
        i = max(i for i, a in enumerate(row) if a < y)  # rightmost strictly smaller
        row = list(row)
        row[i], y = y, row[i]
        T[j] = tuple(row)
    while T and not T[-1]:
        T.pop()
    return T, y


def RS_inverse(Pt, Qt) -> tuple:
    T = [tuple(r) for r in Pt]
    Q = [tuple(r) for r in Qt]
    out = []
    for k in range(sum(map(len, Q)), 0, -1):
        r = next(i for i, row in enumerate(Q) if row and row[-1] == k)
        Q[r] = Q[r][:-1]
        while Q and not Q[-1]:
            Q.pop()
        T, y = reverse_bump(T, r)
        out.append(y)
    return tuple(reversed(out))


# --------------------------------------------------------------- Knuth moves

def knuth_neighbours(w):
    w = tuple(w)
    for i in range(len(w) - 2):
        a, b, c = w[i:i + 3]
        # (5.2.3)  x z y == z x y   (x <= y < z): swap the first two letters
        if (a <= c < b) or (b <= c < a):
            yield w[:i] + (b, a, c) + w[i + 3:]
        # (5.2.4)  y x z == y z x   (x < y <= z): swap the last two letters
        if (b < a <= c) or (c < a <= b):
            yield w[:i] + (a, c, b) + w[i + 3:]


def knuth_classes(n: int, m: int):
    words = list(itertools.product(range(1, n + 1), repeat=m))
    seen: dict = {}
    classes = []
    for w in words:
        if w in seen:
            continue
        cid = len(classes)
        stack, cls = [w], [w]
        seen[w] = cid
        while stack:
            u = stack.pop()
            for v in knuth_neighbours(u):
                if v not in seen:
                    seen[v] = cid
                    cls.append(v)
                    stack.append(v)
        classes.append(cls)
    return classes, seen


# -------------------------------------------------------------- misc helpers

def std(w) -> tuple:
    order = sorted(range(len(w)), key=lambda i: (w[i], i))
    out = [0] * len(w)
    for lab, i in enumerate(order, 1):
        out[i] = lab
    return tuple(out)


def std_tableau(T):
    w = word_of(T)
    s = std(w)
    # rebuild with same shape, rows top to bottom in the word
    rows, k = [], 0
    for row in reversed(T):
        rows.append(tuple(s[k:k + len(row)]))
        k += len(row)
    return tuple(reversed(rows))


def inverse_perm(s) -> tuple:
    inv = [0] * len(s)
    for i, a in enumerate(s, 1):
        inv[a - 1] = i
    return tuple(inv)


def greene(w, k: int, strict_decreasing: bool = False) -> int:
    """Max total length of k disjoint nondecreasing (or strictly decreasing) subwords."""
    best = 0
    m = len(w)

    def ok(last, x):
        if last is None:
            return True
        return x < last if strict_decreasing else x >= last

    def rec(i, lasts, total):
        nonlocal best
        if total + (m - i) <= best:
            return
        if i == m:
            best = max(best, total)
            return
        x = w[i]
        tried = set()
        for j in range(k):
            if lasts[j] in tried:
                continue
            tried.add(lasts[j])
            if ok(lasts[j], x):
                nl = list(lasts)
                nl[j] = x
                rec(i + 1, tuple(nl), total + 1)
        rec(i + 1, lasts, total)

    rec(0, (None,) * k, 0)
    return best


def partitions(m: int, maxpart=None):
    if maxpart is None:
        maxpart = m
    if m == 0:
        yield ()
        return
    for p in range(min(m, maxpart), 0, -1):
        for rest in partitions(m - p, p):
            yield (p,) + rest


def conjugate(lam) -> tuple:
    return tuple(sum(1 for p in lam if p > j) for j in range(lam[0])) if lam else ()


def all_tableaux(n: int, m: int):
    """All tableaux with entries in 1..n and m boxes (via P of nondecreasing-free search)."""
    found = set()
    for w in itertools.product(range(1, n + 1), repeat=m):
        if is_tableau_word(w):
            found.add(tableau_of_word(w))
    return found


def standard_tableaux(lam):
    """All standard tableaux of shape lam (French convention, rows bottom first)."""
    m = sum(lam)
    res = []

    def rec(T, k):
        if k > m:
            res.append(tuple(tuple(r) for r in T))
            return
        for r in range(len(lam)):
            c = len(T[r])
            if c < lam[r] and (r == 0 or len(T[r - 1]) > c):
                T[r].append(k)
                rec(T, k + 1)
                T[r].pop()

    rec([[] for _ in lam], 1)
    return res


def column_reading(T) -> tuple:
    """Columns left to right, each read top to bottom (acow Problem 5.2.4)."""
    out = []
    for j in range(len(T[0]) if T else 0):
        col = [T[i][j] for i in range(len(T)) if len(T[i]) > j]
        out.extend(reversed(col))
    return tuple(out)


def transpose(T):
    if not T:
        return ()
    return tuple(tuple(T[i][j] for i in range(len(T)) if len(T[i]) > j) for j in range(len(T[0])))


# ===================================================================== checks

def main() -> int:
    RANGES = [(n, m) for n in (1, 2, 3) for m in range(0, 9)] + [(4, m) for m in range(0, 7)]

    # boundary: empty word
    report("empty-word", P(()) == () and PQ(()) == ((), ()) and RS_inverse((), ()) == (),
           "P(empty) is the empty tableau and RS inverts it")

    # Example on manuscript p. 146: insertion of 3 into t = 68 4556 223357 1112444
    t = tableau_of_word((6, 8, 4, 5, 5, 6, 2, 2, 3, 3, 5, 7, 1, 1, 1, 2, 4, 4, 4))
    got = word_of(insert(list(t), 3))
    report("example-p146-insert", got == (8, 6, 6, 4, 5, 5, 5, 2, 2, 3, 3, 4, 7, 1, 1, 1, 2, 3, 4, 4),
           "P(t.3) = 8 66 4555 223347 1112344")
    report("example-p146-P", word_of(P((1, 3, 2, 5, 4, 1))) == (3, 2, 5, 1, 1, 4)
           and PQ((1, 3, 2, 5, 4, 1))[1] == ((1, 2, 4), (3, 5), (6,)),
           "P(132541) = 3 25 114 and Q(132541) = 6 35 124 (p. 150)")
    report("example-p152-std", std((3, 1, 1, 5, 6, 4, 4, 2)) == (4, 1, 2, 7, 8, 5, 6, 3),
           "std(31156442) = 41278563")

    total_words = 0
    ok_cross = ok_one_tab = ok_tabword = ok_fsize = ok_rs = ok_rc = ok_interval = True
    ok_colread = ok_std_class = ok_erase = ok_std_comm = ok_Qstd = True
    interval_tableau_fail = None
    for n, m in RANGES:
        classes, cid = knuth_classes(n, m)
        total_words += n ** m
        by_P = defaultdict(set)
        pq_seen = {}
        for w in itertools.product(range(1, n + 1), repeat=m):
            Pt, Qt = PQ(w)
            assert is_tableau(Pt)
            by_P[Pt].add(w)
            if (Pt, Qt) in pq_seen:
                ok_rs = False
            pq_seen[(Pt, Qt)] = w
            if RS_inverse(Pt, Qt) != w:
                ok_rs = False
            if not is_tableau_word(word_of(Pt)) or tableau_of_word(word_of(Pt)) != Pt:
                ok_tabword = False
            # Lemma 5.3.5 / 5.3.6
            if P(std(w)) != std_tableau(Pt):
                ok_std_comm = False
            if PQ(std(w))[1] != Qt:
                ok_Qstd = False
            # erasure of the last occurrence of the greatest letter (H1)
            if m:
                z = max(w)
                k = max(i for i, a in enumerate(w) if a == z)
                uv = w[:k] + w[k + 1:]
                rows = [list(r) for r in Pt]
                low = min(i for i, r in enumerate(rows) if r and r[-1] == z)
                rows[low].pop()
                erased = tuple(tuple(r) for r in rows if r)
                if erased != P(uv):
                    ok_erase = False
        # Theorem 5.2.5: Knuth classes == P-fibres
        classes_set = {frozenset(c) for c in classes}
        fibres_set = {frozenset(s) for s in by_P.values()}
        if classes_set != fibres_set:
            ok_cross = False
        for c in classes:
            if sum(1 for w in c if is_tableau_word(w)) != 1:
                ok_one_tab = False
        # Corollary 5.3.2: class size = f^lambda
        for Pt, s in by_P.items():
            if len(s) != len(standard_tableaux(shape(Pt))):
                ok_fsize = False
        # RS surjectivity: every (tableau over [n], standard tableau) of same shape is hit
        tabs = {Pt for Pt in by_P}
        expected = sum(len(standard_tableaux(shape(T))) for T in all_tableaux(n, m)) if m <= 8 else None
        if len(tabs) != len(all_tableaux(n, m)) or len(pq_seen) != expected:
            ok_rs = False
        # transport: reverse-complement anti-automorphism
        def rc(w):
            return tuple(n + 1 - a for a in reversed(w))
        for c in classes:
            ids = {cid[rc(w)] for w in c}
            if len(ids) != 1:
                ok_rc = False
        # transport: restriction to intervals descends to Pl
        for lo in range(1, n + 1):
            for hi in range(lo, n + 1):
                for c in classes:
                    imgs = {P(tuple(a for a in w if lo <= a <= hi)) for w in c}
                    if len(imgs) != 1:
                        ok_interval = False
                    rep = word_of(P(c[0]))
                    restricted = tuple(a for a in rep if lo <= a <= hi)
                    if not is_tableau_word(restricted) and interval_tableau_fail is None:
                        interval_tableau_fail = (n, lo, hi, rep, restricted)
        # Problem 5.2.4: column reading of each tableau is congruent to it
        for T in tabs:
            if cid[column_reading(T)] != cid[word_of(T)]:
                ok_colread = False
        # standard class closure: Knuth class of std(w) consists of standardisations
        # of words with evaluation ev(w)
        if m <= 7:
            perm_classes, perm_cid = knuth_classes(m, m) if m <= 6 else (None, None)
            if perm_classes is not None:
                members = defaultdict(list)
                for s, i in perm_cid.items():
                    if len(set(s)) == m:
                        members[i].append(s)
                for w in itertools.product(range(1, n + 1), repeat=m):
                    ev = Counter(w)
                    # labels of letter a form the block [start_a, start_a+ev[a])
                    blocks, start = {}, 1
                    for a in sorted(ev):
                        blocks[a] = range(start, start + ev[a])
                        start += ev[a]
                    for s in members[perm_cid[std(w)]]:
                        for a, blk in blocks.items():
                            pos = [s.index(lbl) for lbl in blk]
                            if pos != sorted(pos):
                                ok_std_class = False

    rng = "n<=3 len<=8 and n=4 len<=6 (%d words)" % total_words
    report("thm-5.2.5-cross-section", ok_cross, "Knuth classes equal P-fibres, " + rng)
    report("thm-5.2.5-one-tableau", ok_one_tab, "each Knuth class contains exactly one tableau word, " + rng)
    report("prop-5.2.3-P-is-tableau-word", ok_tabword, "P(w) read as a word is a tableau word that factors back to P(w), " + rng)
    report("cor-5.3.2-class-size", ok_fsize, "|class of t| = f^shape(t), " + rng)
    report("thm-5.3.1-RS-bijection", ok_rs, "w -> (P,Q) injective, inverse by reverse bumping round-trips, image = all same-shape pairs, " + rng)
    report("lemma-5.3.5-std-commutes", ok_std_comm, "P(std w) = std P(w), " + rng)
    report("lemma-5.3.6-Q-std", ok_Qstd, "Q(w) = Q(std w), " + rng)
    report("H1-erase-last-greatest", ok_erase,
           "erasing the z at the end of the lowest row of P(w) ending in z (z = max letter, last occurrence removed) gives P(uv), " + rng)
    report("H1-standard-class-closure", ok_std_class,
           "Knuth class of std(w) consists of permutations whose block labels occur left to right, n<=4 len<=6")
    report("H3-reverse-complement", ok_rc, "w == w' implies rc(w) == rc(w'), " + rng)
    report("H2-interval-restriction", ok_interval, "w == w' implies w|I == w'|I for every interval I, " + rng)
    report("obs-interval-restriction-of-tableau-word",
           True, "restriction of a tableau word to an interval need not be a tableau word: "
           + ("witness n=%d I=[%d,%d] %s -> %s" % interval_tableau_fail if interval_tableau_fail else "no witness in range"))
    report("prob-5.2.4-column-reading", ok_colread, "C(t) == t for every tableau t in " + rng)

    # H2 negative: a merging order-preserving map does not descend
    phi = {1: 1, 2: 2, 3: 2}
    a, b = (1, 3, 2), (3, 1, 2)
    report("H2-merging-map-counterexample",
           P(a) == P(b) and P(tuple(phi[x] for x in a)) != P(tuple(phi[x] for x in b)),
           "132 == 312 but their images 122, 212 under 1->1,2->2,3->2 are not congruent")

    # H3 negative: mirror image alone does not descend once letters repeat
    report("H3-mirror-fails-with-repeats",
           P((1, 2, 1)) == P((2, 1, 1)) and P((1, 2, 1)) != P((1, 1, 2)),
           "121 == 211 but their mirrors 121 and 112 are not congruent")

    # the non-strict cases of the Knuth relations are needed
    def strict_only(w):
        w = tuple(w)
        for i in range(len(w) - 2):
            a, b, c = w[i:i + 3]
            if (a < c < b) or (b < c < a):
                yield w[:i] + (b, a, c) + w[i + 3:]
            if (b < a < c) or (c < a < b):
                yield w[:i] + (a, c, b) + w[i + 3:]
    comp = {}
    for w in itertools.product((1, 2), repeat=3):
        if w not in comp:
            stack, comp[w] = [w], w
            while stack:
                u = stack.pop()
                for v in strict_only(u):
                    if v not in comp:
                        comp[v] = w
                        stack.append(v)
    report("nonstrict-relations-needed",
           comp[(1, 2, 1)] != comp[(2, 1, 1)] and P((1, 2, 1)) == P((2, 1, 1)),
           "strict-only relations leave 121 and 211 unrelated although P agrees")

    # two-letter construction: Pl({1<2}) embeds in bicyclic x N
    def bicyclic(w):
        s = []
        for a in w:
            if s and s[-1] == 2 and a == 1:
                s.pop()
            else:
                s.append(a)
        return tuple(s)
    ok_bic = True
    image = set()
    for m in range(0, 13):
        seen_b = {}
        for w in itertools.product((1, 2), repeat=m):
            b = bicyclic(w)
            if seen_b.setdefault(b, P(w)) != P(w):
                ok_bic = False
            i, j = b.count(1), b.count(2)
            if b != (1,) * i + (2,) * j or m < i + j or (m - i - j) % 2:
                ok_bic = False
            image.add((i, j, m))
    expected_image = {(i, j, m) for m in range(13) for i in range(m + 1) for j in range(m + 1 - i) if (m - i - j) % 2 == 0}
    report("two-letter-bicyclic-embedding", ok_bic and image == expected_image,
           "w -> (bicyclic normal form, length) is injective on Pl({1<2}) with image {m >= i+j, m = i+j mod 2}, length <= 12")

    # Theorem 5.1.1 and Greene's Theorem 5.2.1
    ok_g = True
    cnt = 0
    for n in (1, 2, 3):
        for m in range(0, 8):
            for w in itertools.product(range(1, n + 1), repeat=m):
                cnt += 1
                lam = shape(P(w))
                lamc = conjugate(lam)
                for k in range(1, len(lam) + 1):
                    if greene(w, k) != sum(lam[:k]):
                        ok_g = False
                for k in range(1, len(lamc) + 1):
                    if greene(w, k, strict_decreasing=True) != sum(lamc[:k]):
                        ok_g = False
    report("thm-5.2.1-greene", ok_g, "l_k(w) and l'_k(w) are partial sums of shape and conjugate shape, n<=3 len<=7 (%d words)" % cnt)

    # Theorem 5.3.3 and Problem 5.2.1 on permutations
    ok_inv = ok_mirror = True
    for m in range(0, 9):
        for s in itertools.permutations(range(1, m + 1)):
            Pt, Qt = PQ(s)
            if Qt != P(inverse_perm(s)):
                ok_inv = False
            if m <= 7 and P(tuple(reversed(s))) != transpose(Pt):
                ok_mirror = False
    report("thm-5.3.3-Q-is-P-of-inverse", ok_inv, "Q(s) = P(s^-1) for all permutations of length <= 8")
    report("prob-5.2.1-mirror-transposes", ok_mirror, "P(reverse s) = transpose P(s) for permutations of length <= 7")
    report("prob-5.2.1-needs-standard", P((1, 1)) != transpose(P((1, 1))),
           "for the nonstandard word 11 the transpose of P is not a tableau, so standardness is needed")

    # Corollary 5.3.7
    ok57 = True
    for n in (2, 3):
        for m in range(0, 7):
            for w in itertools.product(range(1, n + 1), repeat=m):
                if PQ(w)[1] != P(inverse_perm(std(w))):
                    ok57 = False
    report("cor-5.3.7", ok57, "Q(w) = P(std(w)^-1), n<=3 len<=6")

    # Definition 5.3.8 / Proposition 5.3.9: Knuth correspondence on biletter monomials
    ok_k = ok_sym = ok_539 = True
    for n in (1, 2, 3):
        for m in range(0, 6):
            biletters = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1)]
            images = {}
            for mono in itertools.combinations_with_replacement(biletters, m):
                top = sorted(mono)                                   # priority on top row
                bot = sorted(mono, key=lambda p: (p[1], p[0]))       # priority on bottom row
                vprime = tuple(p[1] for p in top)
                udprime = tuple(p[0] for p in bot)
                pair = (P(vprime), P(udprime))
                if shape(pair[0]) != shape(pair[1]) or pair in images:
                    ok_k = False
                images[pair] = mono
                if std_tableau(pair[1]) != PQ(vprime)[1]:
                    ok_539 = False
            tabs = all_tableaux(n, m)
            same_shape_pairs = sum(1 for a in tabs for b in tabs if shape(a) == shape(b))
            if len(images) != same_shape_pairs:
                ok_k = False
            for pair, mono in images.items():
                swapped = tuple(sorted((v, u) for u, v in mono))
                if images.get((pair[1], pair[0])) != swapped:
                    ok_sym = False
    report("def-5.3.8-knuth-correspondence-bijective", ok_k,
           "biletter monomials of degree m <-> pairs of same-shape tableaux over [n], n<=3 m<=5")
    report("def-5.3.8-symmetry", ok_sym, "swapping the two rows of the monomial swaps the pair, n<=3 m<=5")
    report("prop-5.3.9", ok_539, "std(P(u'')) = Q(v'), n<=3 m<=5")

    # Theorem 5.3.10 / Corollary 5.3.11
    def series_coeffs(n, deg):
        # coefficients of prod_i 1/(1-x_i) prod_{i<j} 1/(1-x_i x_j) up to total degree deg
        coeffs = Counter({(0,) * n: 1})
        gens = [tuple(1 if k == i else 0 for k in range(n)) for i in range(n)]
        gens += [tuple(1 if k in (i, j) else 0 for k in range(n)) for i in range(n) for j in range(i + 1, n)]
        for g in gens:
            new = Counter()
            gdeg = sum(g)
            for e, c in coeffs.items():
                d = sum(e)
                t = 0
                while d + t * gdeg <= deg:
                    new[tuple(e[k] + t * g[k] for k in range(n))] += c
                    t += 1
            coeffs = new
        return coeffs

    ok510 = ok511 = True
    for n, deg in [(1, 8), (2, 8), (3, 8), (4, 6)]:
        sc = series_coeffs(n, deg)
        for m in range(0, deg + 1):
            tabs = all_tableaux(n, m)
            evs = Counter(tuple(Counter(word_of(T))[a] for a in range(1, n + 1)) for T in tabs)
            for e, c in sc.items():
                if sum(e) == m and evs.get(e, 0) != c:
                    ok510 = False
            if sum(evs.values()) != sum(c for e, c in sc.items() if sum(e) == m):
                ok511 = False
    report("thm-5.3.10-generating-function", ok510, "d_alpha equals the coefficient of x^alpha, n<=3 deg<=8, n=4 deg<=6")
    report("cor-5.3.11-graded-cardinality", ok511, "|Pl(A)_k| equals [z^k] (1-z)^-n (1-z^2)^-(n choose 2), same range")

    # Problem 5.3.1: involutions vs standard tableaux, and EGF
    ok531 = True
    for m in range(0, 10):
        invs = sum(1 for s in itertools.permutations(range(1, m + 1)) if inverse_perm(s) == s) if m <= 8 else None
        syt = sum(len(standard_tableaux(l)) for l in partitions(m))
        # EGF exp(z + z^2/2): a_m = a_{m-1} + (m-1) a_{m-2}
        a = [1, 1]
        for k in range(2, m + 1):
            a.append(a[-1] + (k - 1) * a[-2])
        if syt != a[m] or (invs is not None and invs != syt):
            ok531 = False
    report("prob-5.3.1-involutions", ok531, "#involutions = #standard tableaux of size m = [z^m/m!] exp(z+z^2/2), m<=9 (enumerated involutions m<=8)")

    # Frobenius n! = sum f_lambda^2
    report("frobenius-identity", all(factorial(m) == sum(len(standard_tableaux(l)) ** 2 for l in partitions(m)) for m in range(0, 10)),
           "m! = sum over partitions of f_lambda^2, m<=9")

    # Problem 5.1.1: Erdos-Szekeres
    def longest(s, dec=False):
        return greene(s, 1, strict_decreasing=dec)
    ok_es = all(max(longest(s), longest(s, True)) >= 3 for s in itertools.permutations(range(1, 6)))
    ok_ext = True
    for k in range(1, 5):
        # blocks of decreasing runs, increasing between blocks: no monotone subsequence longer than k
        s = tuple(b * k + (k - i) for b in range(k) for i in range(k))
        if max(longest(s), longest(s, True)) != k:
            ok_ext = False
    report("prob-5.1.1-erdos-szekeres", ok_es and ok_ext,
           "every permutation of 5 has a monotone subsequence of length 3; extremal permutations of k^2 for k<=4 have none longer than k")

    print("\n%d checks failed" % len(FAILS) if FAILS else "\nall checks passed")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
