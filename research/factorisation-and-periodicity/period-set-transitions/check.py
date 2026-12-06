"""Finite checks T1–T4 from log.md, using direct substring comparisons."""

from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from transitions import Obstruction, Transition, generate_transitions, transition_events


def direct_periods(word):
    """Scan the definition without the tail recursion or its constraints."""
    return frozenset(p for p in range(len(word) + 1) if word[:-p or None] == word[p:])


def candidate_sets(n):
    for size in range(n or 1):
        for inner in combinations(range(1, n), size):
            yield frozenset((0, n, *inner))


def ordered(sets):
    return sorted(sets, key=lambda periods: sorted(periods))


def matches_pins(word, pins):
    return all(word[position] == "ab"[bit] for position, bit in pins)


def check_obstructions(before, after, mandatory, obstructions):
    n = max(before)
    if len(obstructions) == 1 and obstructions[0].reason == "new-old-period":
        (period,) = obstructions[0].periods
        assert 0 < period <= n and period in after - before
        return

    eligible = {
        word for word, _ in mandatory
        if all(
            (word[n - period] == "a") == (period in after)
            for period in before - {0}
        )
    }
    if len(obstructions) == 1 and obstructions[0].reason == "opposite-anchors":
        first, second = obstructions[0].periods
        assert first in before - {0} and second in before - {0}
        assert (first in after) != (second in after)
        assert all(word[n - first] == word[n - second] for word, _ in mandatory)
        assert not eligible
        return

    for obstruction in obstructions:
        assert obstruction.reason == "forced-extra-period"
        (period,) = obstruction.periods
        assert 0 < period < n and period not in before
        for word, periods in mandatory:
            if matches_pins(word, obstruction.pins):
                assert period in periods
                eligible.discard(word)
    assert not eligible


def check_arguments():
    assert set(generate_transitions({0}, {0, 1})) == {("", "a"), ("", "b")}
    assert list(generate_transitions({0}, {0, 1}, alphabet=("α", "β"), appended="β")) == [
        ("", "β")
    ]
    invalid = (
        ((), {0, 1}, {}),
        ({1}, {0, 1, 2}, {}),
        ((0, 1, True), {0, 1, 2}, {}),
        ({0, 1.0}, {0, 1, 2}, {}),
        ({-1, 0}, {0, 1}, {}),
        ({0}, {1}, {}),
        ({0}, {0, 2}, {}),
        ({0}, {0, 1}, {"alphabet": ("a", "a")}),
        ({0}, {0, 1}, {"alphabet": ("a", "b", "c")}),
        ({0}, {0, 1}, {"alphabet": ("aa", "b")}),
        ({0}, {0, 1}, {"appended": "c"}),
    )
    for before, after, kwargs in invalid:
        try:
            next(generate_transitions(before, after, **kwargs))
        except ValueError:
            continue
        raise AssertionError((before, after, kwargs))


def main():
    counts = Counter()
    counterexamples = {}
    for n in range(12):
        direct = defaultdict(set)
        old_words = []
        for letters in product("ab", repeat=n):
            word = "".join(letters)
            before = direct_periods(word)
            old_words.append((word, before))
            for appended in "ab":
                direct[before, direct_periods(word + appended)].add((word, appended))
        old_sets = {before for before, _ in direct}
        new_sets = {after for _, after in direct}
        if n <= 6:
            test_before = ordered(candidate_sets(n))
            test_after = ordered(candidate_sets(n + 1))
        else:
            test_before = ordered(old_sets)
            test_after = ordered(new_sets)
        n_pairs = 0
        for before in test_before:
            mandatory = [(word, periods) for word, periods in old_words if before <= periods]
            for after in test_after:
                n_pairs += 1
                events = list(transition_events(before, after))
                witnesses = [event for event in events if isinstance(event, Transition)]
                expected = direct.get((before, after), set())
                assert len(witnesses) == len(set(witnesses)) and set(witnesses) == expected, (
                    n, before, after, witnesses, expected
                )
                if not witnesses:
                    obstructions = [event for event in events if isinstance(event, Obstruction)]
                    assert obstructions
                    check_obstructions(before, after, mandatory, obstructions)
                    counts["T3"] += 1
                    if before in old_sets and after in new_sets and after - {n + 1} <= before:
                        reason = obstructions[0].reason if len(obstructions) == 1 else "branches"
                        counterexamples.setdefault(reason, (before, after, obstructions))
                else:
                    for letter in "ab":
                        fixed = list(generate_transitions(before, after, appended=letter))
                        assert len(fixed) == len(set(fixed))
                        assert set(fixed) == {pair for pair in expected if pair[1] == letter}
                        counts["T4"] += 1
        counts["T1" if n <= 6 else "T2"] += n_pairs
        print(f"n={n:2d} pairs={n_pairs:4d} nonempty={len(direct):3d} pass")
    for reason, (before, after, obstructions) in sorted(counterexamples.items()):
        print(f"{reason}: {sorted(before)} -> {sorted(after)} {obstructions}")
    assert {"opposite-anchors", "forced-extra-period"} <= counterexamples.keys()
    assert direct_periods("ab") == direct_periods("ba") == {0, 2}
    assert direct_periods("aba") == {0, 2, 3} and direct_periods("baa") == {0, 3}
    check_arguments()
    for rule in ("T1", "T2", "T3", "T4"):
        print(f"{rule}: pass ({counts[rule]} queries)")


if __name__ == "__main__":
    main()
