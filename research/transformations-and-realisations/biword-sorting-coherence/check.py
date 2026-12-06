"""Exact biword sorting operations and finite certificates; Python standard library."""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import importlib.util
import json

SPEC = importlib.util.spec_from_file_location(
    "prior_biword", Path(__file__).resolve().parents[1] /
    "biword-commutation-algorithm" / "biword.py")
prior = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(prior)


def step(state, i, q):
    """Zero-based adjacent operation, agreeing with prior.com's one-based API."""
    h, b = map(list, state)
    keep = q(h[i], h[i + 1], b[i], b[i + 1])
    h[i], h[i + 1] = h[i + 1], h[i]
    if not keep:
        b[i], b[i + 1] = b[i + 1], b[i]
    return tuple(h), tuple(b)


def evaluate(state, path, q):
    for i in path:
        state = step(state, i, q)
    return state


def top_step(h, i):
    assert h[i] > h[i + 1], (h, i)
    return h[:i] + (h[i + 1], h[i]) + h[i + 2:]


def top_evaluate(h, path):
    for i in path:
        h = top_step(h, i)
    return h


def canonical_path(h):
    path = []
    while any(x > y for x, y in zip(h, h[1:])):
        i = next(i for i in range(len(h) - 1) if h[i] > h[i + 1])
        path.append(i)
        h = top_step(h, i)
    return tuple(path)


@lru_cache(None)
def sorting_paths(h):
    moves = [i for i in range(len(h) - 1) if h[i] > h[i + 1]]
    if not moves:
        return ((),)
    return tuple((i,) + tail for i in moves for tail in sorting_paths(top_step(h, i)))


def homotopy(h, p, q):
    """Construct a chain of legal sorting paths using only squares and hexagons.

    Each adjacent pair replaces ij by ji (|i-j|>1), or i(i+1)i by
    (i+1)i(i+1), inside a common prefix and suffix. No rule Q is assumed.
    """
    assert top_evaluate(h, p) == top_evaluate(h, q) == tuple(sorted(h))
    if p == q:
        return [p]
    i, j = p[0], q[0]
    if i == j:
        return [(i,) + r for r in homotopy(top_step(h, i), p[1:], q[1:])]
    a, b = ((i, j), (j, i)) if abs(i - j) > 1 else ((i, j, i), (j, i, j))
    common = top_evaluate(h, a)
    assert common == top_evaluate(h, b)
    tail = canonical_path(common)
    left = homotopy(h, p, a + tail)
    right = homotopy(h, b + tail, q)
    return left + right


def is_cell(p, q):
    for k in range(len(p)):
        if p[:k] != q[:k]:
            break
        for size in (2, 3):
            a, b = p[k:k + size], q[k:k + size]
            if len(a) != size or p[k + size:] != q[k + size:]:
                continue
            if size == 2 and abs(a[0] - a[1]) > 1 and b == a[::-1]:
                return True
            if size == 3 and a[0] == a[2] and abs(a[0] - a[1]) == 1 and b == (a[1], a[0], a[1]):
                return True
    return False


def braid_witness(q, alphabet, descending_only=False):
    tops = (tuple(reversed(t)) for t in combinations(alphabet, 3)) if descending_only else product(alphabet, repeat=3)
    witness = None
    for h in tops:
        for b in product(alphabet, repeat=3):
            state = h, b
            left = evaluate(state, (0, 1, 0), q)
            right = evaluate(state, (1, 0, 1), q)
            if left != right and witness is None:
                witness = {"input": state, "010": left, "101": right}
    return witness


def bit_rule(mask, pairs, equal_top_identity=True):
    keys = [(a, b) for a in pairs for b in pairs]
    positions = {key: i for i, key in enumerate(keys)}

    def q(x, y, z, t):
        if z == t:
            return True  # irrelevant
        if x == y:
            return equal_top_identity
        k = tuple(sorted((x, y))), tuple(sorted((z, t)))
        return bool(mask & (1 << positions[k]))
    return q


def main():
    alphabet = (1, 2, 3)
    pairs = list(combinations(alphabet, 2))
    accepted = []
    for mask in range(512):
        q = bit_rule(mask, pairs)
        descent_ok = braid_witness(q, alphabet, True) is None
        full_ok = braid_witness(q, alphabet) is None
        assert descent_ok == full_ok  # equal-top identity extension
        if descent_ok:
            accepted.append(mask)
    print("bit order (least significant first):", [(a, b) for a in pairs for b in pairs])
    print("ternary rules: 512; descending triple tests/rule: 27; full triple tests/rule: 729")
    print("descent-braid rules, with identity at equal tops:", len(accepted))
    print("accepted masks:", accepted)

    # Complete direct all-schedule oracle for each accepted rule at n<=4.
    cases = 0
    for n in range(5):
        for h in product(alphabet, repeat=n):
            paths = sorting_paths(h)
            for b in product(alphabet, repeat=n):
                for mask in accepted:
                    q = bit_rule(mask, pairs)
                    assert len({evaluate((h, b), p, q) for p in paths}) == 1
                    cases += 1
    print("accepted-rule all-schedule state checks, lengths 0..4:", cases)

    cells = paths_checked = 0
    for n in range(5):
        for h in product(alphabet, repeat=n):
            target = canonical_path(h)
            for p in sorting_paths(h):
                chain = homotopy(h, p, target)
                assert chain[0] == p and chain[-1] == target
                for a, b in zip(chain, chain[1:]):
                    assert is_cell(a, b)
                    assert top_evaluate(h, a) == top_evaluate(h, b) == tuple(sorted(h))
                    cells += 1
                paths_checked += 1
    print("constructive homotopy paths/cells checked:", paths_checked, cells)

    for name, q in (("CF", prior.Q_CF), ("H", prior.Q_H)):
        witness = braid_witness(q, alphabet, True)
        print(name, "descent-braid witness:", json.dumps(witness))
        for h in product(alphabet, repeat=3):
            for b in product(alphabet, repeat=3):
                for i in (0, 1):
                    assert step((h, b), i, q) == prior.com(h, b, i + 1, q)
                    assert step(step((h, b), i, q), i, q) == (h, b)

    # Binary strict sorting is vacuously confluent; equal tops can still spoil braid.
    for bits in range(8):
        def q(x, y, z, t, bits=bits):
            return z == t or bool(bits & (1 << {(1, 1): 0, (1, 2): 1, (2, 2): 2}[tuple(sorted((x, y)))]))
        witness = braid_witness(q, (1, 2))
        if witness:
            print("binary sorting-confluent but non-braid rule bits:", bits)
            print("binary full-braid witness:", json.dumps(witness))
            break
    else:
        raise AssertionError("expected a separating rule")

    # Directed sorting confluence needs no involutivity: this binary rule is
    # confluent by the criterion but applying C_0 twice changes the bottom.
    def asymmetric(x, y, z, t):
        return (x, y, z, t) != (1, 2, 1, 2)
    state = ((2, 1), (1, 2))
    twice = evaluate(state, (0, 0), asymmetric)
    assert twice == ((2, 1), (2, 1)) != state
    print("sorting-confluent non-involution:", json.dumps({"input": state, "00": twice}))

    # Involutivity does not make overlapping generators commute, even for
    # the simplest whole-column rule, although its braid law holds.
    state = ((3, 2, 1), (1, 2, 3))
    a = evaluate(state, (0, 1), prior.Q_false)
    b = evaluate(state, (1, 0), prior.Q_false)
    assert a != b
    print("whole-column noncommutation:", json.dumps({"input": state, "01": a, "10": b}))

    # The circuit counterexample above is not a Delta-image counterexample.
    # This bounded observation is deliberately separate from all-biword DB.
    delta_cases = 0
    for n in range(5):
        for b in product(alphabet, repeat=n):
            state = prior.well_factorised_circuit(b)
            outputs = {evaluate(state, p, prior.Q_H) for p in sorting_paths(state[0])}
            assert len(outputs) == 1
            delta_cases += 1
    print("Q_H Delta-image states with no schedule failure, ternary lengths 0..4:", delta_cases)


if __name__ == "__main__":
    main()
