"""K7: X-interpretations and X-degree (Lothaire I, 1983 printing, sec. 8.3, printed pp. 159-161).

Literal reading (LOG.md K7): an X-interpretation of w is w = x0 x1 ... xr x_{r+1}, r >= 0,
x1..xr in X, x0 a proper suffix and x_{r+1} a proper prefix of a word of X, neither in X
(the empty word allowed). It is identified with its cut set {|x0 ... xi| : 0 <= i <= r}.
Two are disjoint iff their cut sets are disjoint; the X-degree is the maximum number of
pairwise disjoint interpretations (exact maximum set packing).

Usage: python3 interpretations.py examples | reading-b | search CARD MAXLEN NMAX
"""
import itertools
import sys
from functools import lru_cache


def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[i] == w[i + p] for i in range(n - p)):
            return p
    return n


def interpretations(w, X):
    X = set(X)
    pref = {x[:k] for x in X for k in range(len(x))} - X
    suf = {x[k:] for x in X for k in range(1, len(x) + 1)} - X
    n = len(w)
    out = set()
    for c0 in range(0, n + 1):
        if w[:c0] not in suf:
            continue
        stack = [(c0, (c0,))]
        while stack:
            pos, cuts = stack.pop()
            if w[pos:] in pref:
                out.add(cuts)
            for x in X:
                if w.startswith(x, pos):
                    stack.append((pos + len(x), cuts + (pos + len(x),)))
    return sorted(out)


def interpretations_reading_b(w, X):
    """Reading B (LOG.md run note 3): x0 may be any suffix of a word of X, whole words included."""
    X = set(X)
    pref = {x[:k] for x in X for k in range(len(x))} - X
    suf = {x[k:] for x in X for k in range(len(x) + 1)}
    out = set()
    for c0 in range(len(w) + 1):
        if w[:c0] not in suf:
            continue
        stack = [(c0, (c0,))]
        while stack:
            pos, cuts = stack.pop()
            if w[pos:] in pref:
                out.add(cuts)
            for x in X:
                if w.startswith(x, pos):
                    stack.append((pos + len(x), cuts + (pos + len(x),)))
    return sorted(out)


def degree(w, X, want=None):
    """Maximum number of pairwise disjoint interpretations, with one optimal system."""
    I = interpretations(w, X)
    masks = []
    for cuts in I:
        m = 0
        for c in cuts:
            m |= 1 << c
        masks.append(m)
    n = len(masks)

    @lru_cache(maxsize=None)
    def best(k, used):
        if k == n:
            return 0
        a = best(k + 1, used)
        if not masks[k] & used:
            a = max(a, 1 + best(k + 1, used | masks[k]))
        return a

    d = best(0, 0)
    # recover a system
    system, used = [], 0
    for k in range(n):
        if not masks[k] & used and 1 + best(k + 1, used | masks[k]) == best(k, used):
            system.append(I[k])
            used |= masks[k]
    best.cache_clear()
    return d, system, I


def examples():
    w, X = "bababbaba", ["a", "bb", "bab"]
    d, system, I = degree(w, X)
    print(f"bababbaba, X={X}: {len(I)} interpretations, X-degree {d}, system {system}")
    for cuts in [(0, 3, 4, 6, 7), (1, 2, 5, 8, 9)]:
        print(f"  printed interpretation with cuts {cuts}: {'present' if cuts in I else 'ABSENT'}")
    print(f"  hypothesis pi(w)={period(w)} > max pi(x)={max(period(x) for x in X)}: {period(w) > max(period(x) for x in X)}")
    for p in range(1, 5):
        for nn in range(p, 3 * p + 3):
            w = "a" * nn
            d, system, I = degree(w, ["a" * p])
            print(f"a^{nn}, X={{a^{p}}}: {len(I)} interpretations, X-degree {d}")
    for p in (2, 3):
        for perm in itertools.permutations(range(p)):
            X = ["a" * p] + ["a" * i + "b" + "a" * perm[i] for i in range(p)]
            res = {}
            for nn in range(0, 17):
                for t in itertools.product("ab", repeat=nn):
                    w = "".join(t)
                    # w in (a* a^{2p-2} b)* a*: every b preceded by >= 2p-2 a's since the previous b or start
                    blocks = w.split("b")[:-1]
                    if not all(len(bl) >= 2 * p - 2 for bl in blocks):
                        continue
                    if max(len(x) for x in X) > nn:
                        continue
                    d, _, _ = degree(w, X)
                    res.setdefault(d, 0)
                    res[d] += 1
            print(f"biprefix family p={p}, perm={perm}, X={X}: X-degree histogram over admissible w, |w|<=16: {dict(sorted(res.items()))}")


def search(card, maxlen, nmax):
    pool = ["".join(t) for L in range(1, maxlen + 1) for t in itertools.product("ab", repeat=L)]
    worst = {}
    eq_card = []
    count = 0
    for X in itertools.combinations(pool, card):
        if X[0][0] != "a" and all(x[0] != "a" for x in X):
            pass
        # letter-swap symmetry: keep the lexicographically least of X and its swap
        sw = tuple(sorted(x.translate(str.maketrans("ab", "ba")) for x in X))
        if sw < tuple(sorted(X)):
            continue
        px = max(period(x) for x in X)
        lx = max(len(x) for x in X)
        for nn in range(lx, nmax + 1):
            for t in itertools.product("ab", repeat=nn):
                w = "".join(t)
                if period(w) <= px:
                    continue
                d, system, _ = degree(w, X)
                count += 1
                if d > card:
                    print(f"COUNTEREXAMPLE Thm 8.3.1: w={w}, X={X}, degree {d}, system {system}", flush=True)
                if d == card:
                    eq_card.append((w, X, system))
                worst[d] = worst.get(d, 0) + 1
    print(f"card={card} maxlen={maxlen} nmax={nmax}: {count} (w, X) pairs under the hypothesis; degree histogram {dict(sorted(worst.items()))}")
    print(f"  pairs with X-degree = Card X (against the Card X - 1 conjecture): {len(eq_card)}")
    eq_card.sort(key=lambda t: (len(t[0]), t[0], t[1]))
    for w, X, system in eq_card[:10] + eq_card[-5:]:
        print(f"  witness: w={w}, X={list(X)}, disjoint system (cut sets) {system}")


if __name__ == "__main__":
    if sys.argv[1] == "reading-b":
        for p in range(1, 5):
            print(f"reading B, X={{a^{p}}}: interpretation counts of a^n for n = {p}..{3 * p + 2}:",
                  [len(interpretations_reading_b("a" * nn, ["a" * p])) for nn in range(p, 3 * p + 3)])
    elif sys.argv[1] == "examples":
        examples()
    else:
        search(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
