"""Cycle lemma (appcw ch. 9, Lemma 9.1.10, Corollaries 9.1.11, 9.1.12) and its k-fold form.

Lukasiewicz property for a weight delta on letters: every strict prefix v of w has
delta(v) > delta(w).

Checked here, exhaustively over all words up to the stated lengths:
  (A) source Lemma 9.1.10: delta(w) = -1 => exactly one cut w = w1 w2 (w1 nonempty) with
      w2 w1 Lukasiewicz, for arbitrary integer weights (including weights < -1).
  (B) k-fold form (written here, see cycle-lemma record): if every letter has delta >= -1
      and delta(w) = -k < 0, exactly k of the |w| cut positions give a Lukasiewicz rotation.
  (C) the hypothesis delta >= -1 in (B) cannot be dropped: counterexamples are listed.
  (D) Cor 9.1.11 multinomial count.
  (E) the cut positions in (B) are the first passages of the prefix-sum walk at its k
      lowest levels -1+m, ..., m (m the minimum), i.e. first times the walk reaches m+k-1, ..., m.
Exit status 0 iff (A), (B), (D), (E) pass and (C) finds a counterexample.
"""
from itertools import product
from math import comb, factorial
import sys

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def luk(w, wt):
    s = 0
    tot = sum(wt[c] for c in w)
    for c in w[:-1]:
        s += wt[c]
        if s <= tot:
            return False
    # the empty prefix: 0 > tot is needed as well
    return 0 > tot


def good_cuts(w, wt):
    n = len(w)
    return [t for t in range(1, n + 1) if luk(w[t:] + w[:t], wt)]


def main():
    # (A) arbitrary weights, delta(w) = -1
    weightsets = [
        {"a": 1, "b": -1},
        {"a": 2, "b": -1},
        {"a": 1, "b": -2, "c": 0},
        {"a": 3, "b": -2},
        {"a": 2, "b": -3, "c": 1},
    ]
    ok = True
    cnt = 0
    for wt in weightsets:
        for L in range(1, 15 if len(wt) == 2 else 10):
            for w in product(sorted(wt), repeat=L):
                if sum(wt[c] for c in w) == -1:
                    cnt += 1
                    if len(good_cuts(w, wt)) != 1:
                        ok = False
    check("Lemma 9.1.10 (cycle lemma): delta(w) = -1 gives exactly one Lukasiewicz cut, arbitrary integer weights", ok, f"{cnt} words over 5 weightings")

    # (B) k-fold, weights >= -1
    ok = True
    cnt = 0
    for wt in ({"a": 1, "b": -1}, {"a": 2, "b": -1, "c": 0}, {"a": 3, "b": -1, "c": 1}):
        for L in range(1, 15 if len(wt) == 2 else 10):
            for w in product(sorted(wt), repeat=L):
                d = sum(wt[c] for c in w)
                if d < 0:
                    cnt += 1
                    if len(good_cuts(w, wt)) != -d:
                        ok = False
    check("k-fold cycle lemma: all weights >= -1 and delta(w) = -k < 0 give exactly k Lukasiewicz cut positions", ok, f"{cnt} words")

    # (C) counterexamples when some weight < -1
    found = []
    for wt in ({"a": 1, "b": -2}, {"a": 1, "b": -3}):
        for L in range(1, 7):
            for w in product(sorted(wt), repeat=L):
                d = sum(wt[c] for c in w)
                if d <= -2 and len(good_cuts(w, wt)) != -d:
                    found.append(("".join(w), wt, d, len(good_cuts(w, wt))))
    print(f"INFO k-fold form without the hypothesis: {len(found)} counterexamples; smallest: {found[:3]}")
    check("k-fold hypothesis delta >= -1 is needed (counterexample exists)", bool(found))

    # (D) Cor 9.1.11
    ok = True
    for wt in ({"a": 2, "b": -1, "c": 0}, {"a": 1, "b": -1, "c": 0}, {"a": 3, "b": -1}):
        letters = sorted(wt)
        for L in range(1, 9):
            byc = {}
            for w in product(letters, repeat=L):
                if sum(wt[c] for c in w) == -1:
                    key = tuple(w.count(c) for c in letters)
                    byc[key] = byc.get(key, 0) + (1 if luk(w, wt) else 0)
            for key, c in byc.items():
                multi = factorial(L)
                for x in key:
                    multi //= factorial(x)
                if c * L != multi:
                    ok = False
    check("Cor 9.1.11: Lukasiewicz words with letter counts (n_i), sum n_i delta(a_i) = -1, number (1/n) multinomial", ok, "length <= 8")

    # (E) the good cuts are the first passages at the k lowest levels
    ok = True
    for wt in ({"a": 1, "b": -1}, {"a": 2, "b": -1, "c": 0}):
        for L in range(1, 15 if len(wt) == 2 else 10):
            for w in product(sorted(wt), repeat=L):
                d = sum(wt[c] for c in w)
                if d >= 0:
                    continue
                h = [0]
                for c in w:
                    h.append(h[-1] + wt[c])
                m = min(h)
                firsts = sorted(h.index(lev) for lev in range(m, m - d))
                if firsts != good_cuts(w, wt):
                    ok = False
    check("k-fold cuts = first passages of the prefix walk at levels m, ..., m+k-1 (m the minimum)", ok)

    print("FAILURES:", FAIL if FAIL else "none")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
