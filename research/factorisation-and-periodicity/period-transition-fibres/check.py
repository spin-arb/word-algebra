"""Independent exhaustive checker for the frozen bounds in log.md."""

from collections import defaultdict
from itertools import combinations, product

from transition import TransitionFibre


def periods(word):
    return frozenset(
        shift for shift in range(1, len(word) + 1)
        if word[:-shift] == word[shift:]
    )


def candidates(length):
    if length == 0:
        return {frozenset()}
    return {
        frozenset((length, *interior))
        for size in range(length)
        for interior in combinations(range(1, length), size)
    }


def check_invalid_inputs():
    empty = TransitionFibre(0, (), (1,))
    assert list(empty.words()) == ["a", "b"]
    assert TransitionFibre(0, (), ()).count() == 0
    assert TransitionFibre(1, (), (1, 2)).count() == 0
    assert TransitionFibre(1, (1,), (1,)).count() == 0
    invalid = (
        (ValueError, lambda: TransitionFibre(-1, (), (1,))),
        (ValueError, lambda: TransitionFibre(1, (0, 1), (2,))),
        (ValueError, lambda: TransitionFibre(1, (1,), (3,))),
        (ValueError, lambda: empty.count({-1: "a"})),
        (ValueError, lambda: empty.count({0: "c"})),
        (ValueError, lambda: empty.rank("aa")),
        (ValueError, lambda: empty.rank("a", {0: "b"})),
        (ValueError, lambda: TransitionFibre(2, (2,), (2, 3)).rank("aaa")),
        (IndexError, lambda: empty.unrank(-1)),
        (IndexError, lambda: empty.unrank(2)),
    )
    for expected_error, operation in invalid:
        try:
            operation()
        except expected_error:
            continue
        raise AssertionError(f"expected {expected_error.__name__}")


def check_pins(fibre, expected):
    query_count = 0
    for size in (1, 2):
        for positions in combinations(range(fibre.length + 1), size):
            for letters in product("ab", repeat=size):
                fixed = dict(zip(positions, letters))
                words = [
                    word for word in expected
                    if all(word[position] == letter for position, letter in fixed.items())
                ]
                assert fibre.count(fixed) == len(words), (expected, fixed)
                assert list(fibre.words(fixed)) == words, (expected, fixed)
                for index, word in enumerate(words):
                    assert fibre.rank(word, fixed) == index, (word, fixed)
                    assert fibre.unrank(index, fixed) == word, (word, fixed)
                query_count += 1
    return query_count


def set_order(values):
    return tuple(sorted(values))


def collective_diagnostic():
    for length in range(7, 15):
        direct = []
        for letters in product("ab", repeat=length):
            word = "".join(letters)
            direct.append((periods(word), periods(word + "a")))
        exact = set(direct)
        old_sets = {old for old, _ in exact}
        new_sets = {new for _, new in exact}
        terminal = {length + 1}
        for before in sorted(old_sets, key=set_order):
            forced_extras = {}
            for old, new in exact:
                if before <= old:
                    retained = (new & before) | terminal
                    extra = old - before
                    forced_extras[retained] = forced_extras.get(retained, extra) & extra
            for after in sorted(forced_extras, key=set_order):
                if not forced_extras[after] and after in new_sets and (before, after) not in exact:
                    return length, set_order(before), set_order(after)
    return None


def main():
    check_invalid_inputs()
    first_relaxed = None
    first_collective = None
    for length in range(11):
        direct = []
        fibres = defaultdict(list)
        for letters in product("ab", repeat=length + 1):
            word = "".join(letters)
            before, after = periods(word[:-1]), periods(word)
            fibres[before, after].append(word)
            direct.append((word, before, after))
        realised_before = {before for before, _ in fibres}
        realised_after = {after for _, after in fibres}
        if length <= 6:
            before_sets, after_sets = candidates(length), candidates(length + 1)
        else:
            before_sets, after_sets = realised_before, realised_after

        pin_queries = 0
        before_order = sorted(before_sets, key=set_order)
        after_order = sorted(after_sets, key=set_order)
        for before, after in product(before_order, after_order):
            fibre = TransitionFibre(length, before, after)
            expected = fibres.get((before, after), [])
            assert fibre.count() == len(expected), (before, after)
            for appended in "ab":
                expected_count = sum(word[-1] == appended for word in expected)
                assert fibre.count({length: appended}) == expected_count, (before, after, appended)
            if expected:
                assert list(fibre.words()) == expected, (before, after)
                for index, word in enumerate(expected):
                    assert fibre.rank(word) == index, word
                    assert fibre.unrank(index) == word, (before, after, index)
                if length <= 6:
                    pin_queries += check_pins(fibre, expected)

            if (
                expected or length > 6 or before not in realised_before or after not in realised_after
                or not after - {length + 1} <= before
            ):
                continue
            relaxed = [
                (word, old - before) for word, old, new in direct
                if before <= old and new & before == after - {length + 1}
            ]
            if not relaxed:
                continue
            if first_relaxed is None:
                first_relaxed = length, sorted(before), sorted(after), relaxed
            forced = frozenset.intersection(*(extra for _, extra in relaxed))
            if first_collective is None and not forced:
                first_collective = length, sorted(before), sorted(after), relaxed
        print(
            f"n={length:2d} pairs={len(before_sets) * len(after_sets):4d} "
            f"fibres={len(fibres):3d} words={len(direct):4d} pin_queries={pin_queries:4d} PASS"
        )

    assert list(TransitionFibre(2, (2,), (2, 3)).words({2: "a"})) == ["aba"]
    assert list(TransitionFibre(2, (2,), (3,)).words({2: "a"})) == ["baa"]
    print("first relaxed obstruction:", first_relaxed)
    print("first collective obstruction, n=0..6:", first_collective)
    print("first collective obstruction, n=7..14:", collective_diagnostic())


if __name__ == "__main__":
    main()
