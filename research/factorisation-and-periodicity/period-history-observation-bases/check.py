"""Independent exhaustive checks; run with python3 -I check.py."""

from itertools import product
from math import ceil, log2
from pathlib import Path
import importlib.util

spec = importlib.util.spec_from_file_location("observations", Path(__file__).with_name("observations.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def periods(word):
    return frozenset(p for p in range(1, len(word) + 1)
                     if word[:-p] == word[p:])


def direct_history(word):
    return {i: periods(word[:i]) for i in range(1, len(word) + 1)}


def words(n):
    return [""] if not n else ["0" + "".join(bits) for bits in product("01", repeat=n - 1)]


fibres = bases = flips = searches = 0
for n in range(9):
    candidates = words(n)
    histories = {w: direct_history(w) for w in candidates}
    for w in candidates:
        assert m.history(w) == histories[w]
        assert direct_history(w.translate(str.maketrans("01", "10"))) == histories[w]
    # One expected bucket per distinct observed history; inspect all masks.
    for bits in product((False, True), repeat=max(0, n - 1)):
        selected = [i for i, bit in enumerate(bits, 2) if bit]
        expected = {}
        for w, h in histories.items():
            signature = tuple(h[i] for i in selected)
            expected.setdefault(signature, []).append(w)
        for signature, bucket in expected.items():
            observations = dict(zip(selected, signature))
            actual = list(m.completions(n, observations))
            assert actual == bucket, (n, observations, actual, bucket)
            assert len(actual) <= 2 ** (max(0, n - 1) - len(selected))
            fibres += 1
    for w, h in histories.items():
        for order in (list(range(2, n + 1)), list(range(n, 1, -1))):
            basis, rivals = m.minimal_basis(w, order)
            assert [v for v in candidates if all(histories[v][i] == p for i, p in basis.items())] == [w]
            assert set(rivals) == set(basis)
            for i, rival in rivals.items():
                assert rival != w
                assert all(histories[rival][j] == p for j, p in basis.items() if j != i)
                assert histories[rival][i] != h[i]
            bases += 1
for n in range(1, 11):
    for w in words(n):
        h = direct_history(w)
        for k in range(n):
            v = w[:k] + str(1 - int(w[k])) + w[k + 1:]
            vh = direct_history(v)
            expected = {(i, p) for i in range(1, n + 1) for p in h[i] ^ vh[i]}
            assert set(m.flip_separators(w, k)) == expected, (w, k)
            flips += 1
for n in range(2, 129):
    for k in range(2, n + 1):
        u = "0" * (k - 1) + "1" * (n - k + 1)
        v = "0" * k + "1" * (n - k)
        hu, hv = direct_history(u), direct_history(v)
        assert {i for i in range(1, n + 1) if hu[i] != hv[i]} == {k}
    worst = 0
    for r in range(1, n + 1):
        calls = []
        def query(i):
            calls.append(i)
            # Direct period scan of the promised word.
            return periods(("0" * r + "1" * (n - r))[:i])
        assert m.two_run_search(n, query) == r
        worst = max(worst, len(calls))
        searches += 1
    assert worst == ceil(log2(n))
assert set(m.minimal_basis("010011")[0]) == {5, 6}
assert set(m.minimal_basis("010011", range(6, 1, -1))[0]) == {2, 4, 6}
assert m.two_run_search(1, lambda _: None) == 1
assert list(m.completions(0, {})) == [""]
assert list(m.completions(1, {1: {1}})) == ["0"]
assert list(m.completions(1, {1: set()})) == []
assert list(m.completions(3, {2: {1, 2}, 3: {2, 3}})) == []
for n, observations in [(-1, {}), (2, {0: set()}), (2, {3: {3}}), (2, {2: {0, 2}})]:
    try:
        list(m.completions(n, observations))
    except ValueError:
        pass
    else:
        raise AssertionError((n, observations))
print(f"PASS: {fibres} exact fibres through n=8; {bases} minimal-basis certificates;")
print(f"{flips} flip criteria through n=10; {searches} adaptive two-run searches through n=128.")
