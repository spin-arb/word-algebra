"""Executable witnesses for appcw ch. 5 (inference of network expressions).

Standard library only. Every check compares an algorithm from the chapter
with a brute-force enumeration taken directly from the definitions.
Run: python3 -I netexpr.py > netexpr.out
"""
from itertools import product, combinations


def ham(u, v):
    assert len(u) == len(v)
    return sum(a != b for a, b in zip(u, v))


# ---------------------------------------------------------------- star model
def brute_star(w, k, d):
    """For every x in A^k: the set of positions p with dist_H(w[p:p+k], x) <= d."""
    A = sorted(set(w))
    out = {}
    for t in product(A, repeat=k):
        x = "".join(t)
        out[x] = frozenset(p for p in range(len(w) - k + 1) if ham(w[p:p + k], x) <= d)
    return out


def speller(w, k, d, q, literal=False, count_from_one=False):
    """Speller's occurrence-extension recursion on positions (Mitra-count reading).

    occ[i] = set of start positions p with dist_H(w[p:p+|x|], x) = i.
    literal=True follows the printed line 8: occ(x,i-1) minus occ(x,i-1)_a, which
    keeps positions whose occurrence of x ends at the end of w.
    The repaired rule keeps only positions followed by some letter b != a.
    count_from_one=True uses the printed definition occ_x = union_{i=1..d}.
    Returns {x: positions} for every x of length k that passes the quorum.
    """
    n = len(w)
    A = sorted(set(w))
    out = {}

    def quorum(occ):
        lo = 1 if count_from_one else 0
        return sum(len(occ[i]) for i in range(lo, d + 1))

    def rec(x, occ):
        if quorum(occ) < q:
            return
        if len(x) == k:
            out[x] = frozenset().union(*occ)
            return
        m = len(x)
        for a in A:
            new = [None] * (d + 1)
            for i in range(d, -1, -1):
                follow_a = {p for p in occ[i] if p + m < n and w[p + m] == a}
                new[i] = set(follow_a)
                if i >= 1:
                    prev = occ[i - 1]
                    prev_a = {p for p in prev if p + m < n and w[p + m] == a}
                    if literal:
                        mism = prev - prev_a
                    else:
                        mism = {p for p in prev if p + m < n and w[p + m] != a}
                    new[i] |= mism
            rec(x + a, new)

    rec("", [set(range(n))] + [set() for _ in range(d)])
    return out


def brute_star_set(ws, k, d):
    """Common-to-a-set variant: for every x, the set of word indices with a d-occurrence."""
    A = sorted(set("".join(ws)))
    out = {}
    for t in product(A, repeat=k):
        x = "".join(t)
        out[x] = frozenset(j for j, w in enumerate(ws)
                           if any(ham(w[p:p + k], x) <= d for p in range(len(w) - k + 1)))
    return out


def speller_set(ws, k, d, q):
    """Speller on a set of words: occurrences are (word, position) pairs; quorum counts words (l')."""
    A = sorted(set("".join(ws)))
    out = {}

    def rec(x, occ):
        words = {j for i in range(d + 1) for (j, p) in occ[i]}
        if len(words) < q:
            return
        if len(x) == k:
            out[x] = frozenset(words)
            return
        m = len(x)
        for a in A:
            new = [None] * (d + 1)
            for i in range(d, -1, -1):
                new[i] = {(j, p) for (j, p) in occ[i] if p + m < len(ws[j]) and ws[j][p + m] == a}
                if i >= 1:
                    new[i] |= {(j, p) for (j, p) in occ[i - 1]
                               if p + m < len(ws[j]) and ws[j][p + m] != a}
            rec(x + a, new)

    rec("", [{(j, p) for j, w in enumerate(ws) for p in range(len(w))}] + [set() for _ in range(d)])
    return out


def all_words(alpha, maxlen, minlen=1):
    for L in range(minlen, maxlen + 1):
        for t in product(alpha, repeat=L):
            yield "".join(t)


def check_speller():
    print("== Speller recursion vs brute force (single word, positions)")
    stats = {"cases": 0, "repaired_disagree": 0, "literal_disagree": 0, "from_one_disagree": 0}
    first_literal = first_from_one = None
    for alpha, maxlen in (("ab", 10), ("abc", 7)):
        for w in all_words(alpha, maxlen):
            for k in range(1, min(4, len(w)) + 1):
                for d in range(0, 3):
                    if d > k:
                        continue
                    B = brute_star(w, k, d)
                    for q in range(1, 5):
                        truth = {x: P for x, P in B.items() if len(P) >= q}
                        stats["cases"] += 1
                        if speller(w, k, d, q) != truth:
                            stats["repaired_disagree"] += 1
                        lit = speller(w, k, d, q, literal=True)
                        if set(lit) != set(truth):
                            stats["literal_disagree"] += 1
                            if first_literal is None or len(w) < len(first_literal[0]):
                                first_literal = (w, k, d, q, sorted(set(lit) - set(truth)), sorted(set(truth) - set(lit)))
                        f1 = speller(w, k, d, q, count_from_one=True)
                        if set(f1) != set(truth):
                            stats["from_one_disagree"] += 1
                            if first_from_one is None or len(w) < len(first_from_one[0]):
                                first_from_one = (w, k, d, q, sorted(set(f1) - set(truth)), sorted(set(truth) - set(f1)))
    print("instances (w,k,d,q):", stats["cases"])
    print("repaired recursion disagreements:", stats["repaired_disagree"])
    print("printed line 8 (literal) output-set disagreements:", stats["literal_disagree"])
    print("  shortest witness (w,k,d,q, false outputs, missed outputs):", first_literal)
    print("printed occ_x = union_{i=1..d} disagreements:", stats["from_one_disagree"])
    print("  shortest witness (w,k,d,q, false outputs, missed outputs):", first_from_one)


def check_speller_set():
    print("== Speller on a set of words (quorum counts words) vs brute force")
    cases = bad = 0
    pool = list(all_words("ab", 5, 2)) + list(all_words("abc", 3, 2))
    for N in (2, 3):
        for ws in combinations(pool, N):
            for k in (1, 2, 3):
                if k > min(map(len, ws)):
                    continue
                for d in (0, 1, 2):
                    B = brute_star_set(list(ws), k, d)
                    for q in range(1, N + 1):
                        cases += 1
                        truth = {x: J for x, J in B.items() if len(J) >= q}
                        if speller_set(list(ws), k, d, q) != truth:
                            bad += 1
    print("instances:", cases, "disagreements:", bad)


def check_monotone():
    print("== Quorum pruning is sound: count(xa) <= count(x) for positional counting")
    bad = 0
    tot = 0
    for w in all_words("abc", 7):
        for d in (0, 1, 2):
            for k in range(1, min(3, len(w) - 1) + 1):
                B = brute_star(w, k, d)
                B1 = brute_star(w, k + 1, d)
                for xa, P in B1.items():
                    tot += 1
                    if not P <= B[xa[:-1]]:
                        bad += 1
    print("pairs checked:", tot, "violations of occ(xa) subset occ(x):", bad)


def vh_check():
    print("== V_H(d,k) bound: words at Hamming distance <= d from a fixed word, vs k^d |A|^d")
    for s in (2, 3, 4):
        for k in range(1, 7):
            for d in range(0, min(k, 3) + 1):
                from math import comb
                exact = sum(comb(k, i) * (s - 1) ** i for i in range(d + 1))
                bound = k ** d * s ** d
                if exact > bound:
                    print("  bound fails", s, k, d, exact, bound)
    print("  exact ball size sum_{i<=d} C(k,i)(|A|-1)^i never exceeds k^d |A|^d for |A|<=4, k<=6, d<=3 (no failures printed above)")


# ------------------------------------------------------------ worked examples
def example_steiner():
    print("== p. 231: Steiner example, w = AAAAAACAC, k = 4, d = 1, q = 4")
    w = "AAAAAACAC"
    B = brute_star(w, 4, 1)
    for x in ("ACAA", "AAAC", "AAAA"):
        print(f"  {x}: positions {sorted(B[x])} ({len(B[x])} occurrences); solution at q=4: {len(B[x]) >= 4}")
    sols = sorted(x for x, P in B.items() if len(P) >= 4)
    print("  all solutions at q=4:", sols)
    for x in ("ACAA", "AAAC"):
        occs = [w[p:p + 4] for p in sorted(B[x])]
        best = min(sum(ham(y, o) for o in occs) for y in ("".join(t) for t in product("AC", repeat=4)))
        steiner = sorted("".join(t) for t in product("AC", repeat=4) if sum(ham("".join(t), o) for o in occs) == best)
        print(f"  occurrences of {x}: {occs}; Steiner strings (over A,C): {steiner} with total {best}; {x} total {sum(ham(x, o) for o in occs)}")


def example_clique():
    print("== p. 233: clique versus star")
    ws = ["ACAC", "AGAG", "ATAT"]
    A = "ACGT"
    print("  pairwise distances:", {(a, b): ham(a, b) for a, b in combinations(ws, 2)})
    for t in (1, 2):
        print(f"  clique at edge threshold {t} (Winnower d = {t/2}): all three pairwise <= {t}:",
              all(ham(a, b) <= t for a, b in combinations(ws, 2)))
    for s in (0, 1, 2):
        Y = ["".join(y) for y in product(A, repeat=4) if all(ham("".join(y), u) <= s for u in ws)]
        print(f"  star centres Y in A^4 within distance {s} of all three: {len(Y)}", Y[:6])
    ws4 = ws + ["TCTG"]
    for s in (1, 2):
        sols = {}
        for y in product(A, repeat=4):
            y = "".join(y)
            c = sum(ham(y, u) <= s for u in ws4)
            if c >= 3:
                sols[y] = c
        abac = {y: c for y, c in sols.items() if y[0] == "A" and y[2] == "A" and y[1] != y[3]}
        print(f"  four words, star distance {s}, q = 3: {len(sols)} solutions; max occurrences {max(sols.values()) if sols else None};"
              f" ACAG -> {sols.get('ACAG')}; AbAc (b != c) solutions {len(abac)} of 12, counts {sorted(set(abac.values()))}")


def star_implies_clique():
    print("== Law: a star solution's occurrences are pairwise within 2d (clique at Winnower parameter d); converse fails")
    bad = 0
    tot = 0
    for w in all_words("ab", 8, 4):
        for d in (0, 1, 2):
            k = 3
            B = brute_star(w, k, d)
            for x, P in B.items():
                occs = [w[p:p + k] for p in P]
                tot += 1
                if any(ham(u, v) > 2 * d for u, v in combinations(occs, 2)):
                    bad += 1
    print("  star expressions checked:", tot, "with an occurrence pair beyond 2d:", bad)


# ---------------------------------------------------------------- Footprinter
def footprinter(tree, leaves, k, A):
    """tree: dict node -> list of children; leaves: node -> word. Returns tab at root."""
    INF = float("inf")
    words = ["".join(t) for t in product(A, repeat=k)]
    tab = {}

    def go(v):
        if v in leaves:
            w = leaves[v]
            fac = {w[p:p + k] for p in range(len(w) - k + 1)}
            tab[v] = {x: (0 if x in fac else INF) for x in words}
            return
        for c in tree[v]:
            go(c)
        tab[v] = {x: sum(min(tab[c][y] + ham(x, y) for y in words) for c in tree[v]) for x in words}

    go("r")
    return tab["r"]


def brute_parsimony(tree, leaves, k, A):
    words = ["".join(t) for t in product(A, repeat=k)]
    internal = [v for v in tree if v not in leaves]
    leaf_ids = sorted(leaves)
    facs = [sorted({leaves[v][p:p + k] for p in range(len(leaves[v]) - k + 1)}) for v in leaf_ids]
    best = {x: float("inf") for x in words}
    for lab_int in product(words, repeat=len(internal)):
        lab = dict(zip(internal, lab_int))
        for lab_leaf in product(*facs):
            lab.update(zip(leaf_ids, lab_leaf))
            s = sum(ham(lab[v], lab[c]) for v in tree for c in tree.get(v, []))
            if s < best[lab["r"]]:
                best[lab["r"]] = s
    return best


def check_footprinter():
    print("== Footprinter table recursion (p. 238) vs brute-force minimum over all labellings")
    import random
    rng = random.Random(20261207)
    trees = [
        {"r": ["L1", "L2"]},
        {"r": ["u", "L3"], "u": ["L1", "L2"]},
        {"r": ["u", "v"], "u": ["L1", "L2"], "v": ["L3", "L4"]},
    ]
    cases = bad = 0
    for tree in trees:
        leaf_names = sorted({c for cs in tree.values() for c in cs if c not in tree})
        for k in (1, 2):
            for _ in range(40):
                leaves = {v: "".join(rng.choice("ab") for _ in range(rng.randint(k, 5))) for v in leaf_names}
                cases += 1
                if footprinter(tree, leaves, k, "ab") != brute_parsimony(tree, leaves, k, "ab"):
                    bad += 1
    print("  instances:", cases, "disagreements:", bad)


# ------------------------------------------------------------- tiling motifs
def motif_occ(w, m):
    return [p for p in range(len(w) - len(m) + 1)
            if all(c == "." or c == w[p + i] for i, c in enumerate(m))]


def example_tiling():
    print("== p. 245: tiling-motif example w = ATATACTATCAT ('.' is the don't care)")
    w = "ATATACTATCAT"
    xs = {"x1": "ATA...TAT", "x2": "ATAT..T", "x3": "TATA..AT"}
    for n, m in xs.items():
        print(f"  {n} = {m}: occurrence positions {motif_occ(w, m)}")
    for m in ("TAT", "TA", "AT", "ATA...T"):
        print(f"  {m}: occurrence positions {motif_occ(w, m)}")
    # overlap of x1 and x2 at position 0: keep the solid letters common to both, aligned at 0
    a, b = xs["x1"], xs["x2"]
    L = min(len(a), len(b))
    meet = "".join(a[i] if a[i] == b[i] and a[i] != "." else "." for i in range(L)).rstrip(".")
    print("  letterwise meet of x1 and x2 aligned at 0 (trailing don't cares stripped):", meet)
    # maximality (d = 0, quorum 2): no don't care can be fixed and no extension keeps the occurrence list
    def maximal(m):
        P = motif_occ(w, m)
        if len(P) < 2:
            return False
        for i, c in enumerate(m):
            if c == ".":
                for a_ in "ACGT":
                    if motif_occ(w, m[:i] + a_ + m[i + 1:]) == P:
                        return False
        for a_ in "ACGT":
            if [p - 0 for p in motif_occ(w, m + a_)] == P:
                return False
            if [p + 1 for p in motif_occ(w, a_ + m)] == P:
                return False
            if [p + 2 for p in motif_occ(w, a_ + "." + m)] == P or [p for p in motif_occ(w, m + "." + a_)] == P:
                return False
        return True
    for n, m in xs.items():
        print(f"  {n} maximal (no specialisation or one-symbol/gapped extension keeps its occurrence list): {maximal(m)}")


if __name__ == "__main__":
    example_steiner()
    example_clique()
    star_implies_clique()
    check_monotone()
    vh_check()
    check_speller()
    check_speller_set()
    check_footprinter()
    example_tiling()
