"""Independent direct-word checks of the partial-history construction."""
from collections import defaultdict
from itertools import product
from math import prod
import random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from history import History, ruler_history


def periods(word):
    n = len(word)
    return frozenset(p for p in range(1, n + 1)
                     if word[:n-p] == word[p:])


def observed_fibres(n, q):
    fibres = defaultdict(list)
    for word in product(range(q), repeat=n):
        full = tuple((m, tuple(sorted(periods(word[:m])))) for m in range(1, n + 1))
        for mask in range(1 << n):
            key = tuple(full[j] for j in range(n) if mask >> j & 1)
            fibres[key].append(word)
    return fibres


def check_realised(q, bound):
    histories = 0
    for n in range(bound + 1):
        for key, expected in observed_fibres(n, q).items():
            h = History(n, dict(key))
            assert h.count(q) == len(expected), (n, q, key)
            assert h.distinct_class_word() is not None
            assert all(periods(h.base[:m]) == frozenset(p) for m, p in key)
            ranks = range(len(expected)) if n <= 4 else sorted({0, len(expected)-1})
            for rank in ranks:
                word = h.unrank(rank, q)
                assert word == expected[rank]
                assert h.rank(word, q) == rank
            if n:
                pins = {0: expected[0][0], n-1: expected[0][-1]}
                pinned = [w for w in expected if all(w[i] == c for i, c in pins.items())]
                assert h.count(q, pins) == len(pinned)
                assert h.unrank(0, q, pins) == pinned[0]
                assert h.rank(pinned[-1], q, pins) == len(pinned)-1
            assert h.count(0) == (n == 0)
            histories += 1
    return histories


def check_arbitrary(bound=5):
    total = 0
    for n in range(bound + 1):
        choices = []
        for m in range(1, n + 1):
            choices.append([None] + [frozenset({m} | {p for p in range(1, m)
                                                     if mask >> (p-1) & 1})
                                     for mask in range(1 << (m-1))])
        oracles = {q: observed_fibres(n, q) for q in (1, 2, 3)}
        for values in product(*choices):
            observations = {m: value for m, value in enumerate(values, 1) if value is not None}
            key = tuple((m, tuple(sorted(p))) for m, p in observations.items())
            h = History(n, observations)
            for q, oracle in oracles.items():
                assert h.count(q) == len(oracle.get(key, ())), (n, q, key)
            witness = h.distinct_class_word()
            assert (witness is None) == (h.count(n) == 0 and n != 0)
            if witness is not None:
                assert all(periods(witness[:m]) == p for m, p in observations.items())
            total += 1
    return total


def check_random(total=2000):
    rng = random.Random(20261206)
    cache = {n: observed_fibres(n, 2) for n in (6, 7)}
    for _ in range(total):
        n = rng.choice((6, 7))
        observations = {m: {m} | {p for p in range(1, m) if rng.randrange(2)}
                        for m in range(1, n+1) if rng.randrange(2)}
        key = tuple((m, tuple(sorted(p))) for m, p in observations.items())
        h = History(n, observations)
        expected = cache[n].get(key, ())
        assert h.count() == len(expected)
        removed = {m for m in observations if rng.randrange(2)}
        reduced_key = tuple(pair for pair in key if pair[0] not in removed)
        assert h.forgettable(removed) == (len(expected) == len(cache[n][reduced_key]))
    return total


def check_structural():
    h = History(5, {2: {1, 2}, 4: {3, 4}, 5: {4, 5}})
    assert h.unrestricted_obstruction() == (5, 3)
    assert h.polynomial() == {}
    assert h.minimal_obstruction() == h.observations
    for missing in h.observations:
        pair = History(5, {n: p for n, p in h.observations.items() if n != missing})
        assert pair.count() > 0
    assert History(4, {3: {2, 3}, 4: {4}}).count(2) == 0
    assert History(4, {3: {2, 3}, 4: {4}}).count(3) == 6
    redundant = History(4, {2: {2}, 3: {3}, 4: {4}})
    assert redundant.forgettable({3}, 2) and not redundant.forgettable({3}, 3)
    assert redundant.minimal_observations(2) == {2: frozenset({2}), 4: frozenset({4})}
    assert redundant.unrank(0) == (0, 1, 1, 1)
    assert redundant.count(3) == 24
    assert History(4, {2: {2}, 4: {4}}).count(3) == 30
    # Ruler-family formula; class words supply an independent period scan.
    for k in range(1, 6):
        h = ruler_history(k)
        ruler = tuple((i & -i).bit_length()-1 for i in range(1, 2**k))
        assert h.base == ruler
        assert all(periods(ruler[:m]) == p for m, p in h.observations.items())
        for q in range(7):
            assert h.count(q) == (prod(range(q-k+1, q+1)) if q >= k else 0)
        assert h.unrank(0, k) == ruler
    # Full binary history, and the absence of observations.
    for n in range(1, 8):
        for tail in product(range(2), repeat=n-1):
            word = (0,) + tail
            h = History(n, {m: periods(word[:m]) for m in range(1, n+1)})
            assert h.count() == 2 and h.unrank(0) == word
        assert History(n, {}).count(3) == 3 ** n
    assert History(0, {0: set()}).count(0) == 1
    assert History(4, {2: {1, 2}}).count(2) == 8
    assert History(4, {2: {1, 2}}).count(2, {0: 0, 1: 1}) == 0
    for n, observations in [(-1, {}), (2, {3: {3}}), (2, {2: {1}}),
                            (2, {2: {0, 2}}), (0, {0: {1}})]:
        try:
            History(n, observations)
        except ValueError:
            pass
        else:
            raise AssertionError('malformed history accepted')


if __name__ == '__main__':
    print('realised binary histories through length 7:', check_realised(2, 7), flush=True)
    print('realised ternary histories through length 5:', check_realised(3, 5), flush=True)
    print('all syntactically valid histories through length 5:', check_arbitrary(), flush=True)
    print('seeded arbitrary binary histories at lengths 6 and 7:', check_random(), flush=True)
    check_structural()
    print('structural families, pins, ranking, boundaries and malformed inputs: PASS')
