"""Compare the full-core classification with exact one-erasure fibres."""
from collections import Counter
from functools import cache
from itertools import product

from three_runs import reconstruct


@cache
def periods(prefix):
    return tuple(shift for shift in range(1, len(prefix) + 1)
                 if prefix[shift:] == prefix[:-shift])


def history(word):
    return tuple(periods(word[:i]) for i in range(2, len(word) + 1))


def normalized(n):
    if n == 0:
        return [""]
    return ["0" + "".join(tail) for tail in product("01", repeat=n - 1)]


def all_coordinates_forced(n):
    words = normalized(n)
    histories = {word: history(word) for word in words}
    surviving = set(words)
    for k in range(n - 1):
        erased = {word: h[:k] + h[k + 1:] for word, h in histories.items()}
        sizes = Counter(erased.values())
        surviving.intersection_update(word for word, key in erased.items()
                                      if sizes[key] > 1)
    return sorted(surviving)


def verify():
    small = [[""], ["0"], ["00", "01"], ["001", "011"], ["0011", "0110"]]
    words_checked = 0
    for n in range(13):
        expected = small[n] if n < len(small) else ["00" + "1" * (n - 2)]
        assert all_coordinates_forced(n) == expected, n
        words_checked += len(normalized(n))

    rivals_checked = 0
    for n in range(2, 33):
        centre = "00" + "1" * (n - 2)
        centre_history = history(centre)
        for k in range(2, n + 1):
            bit = "1" if centre[k - 1] == "0" else "0"
            rival = centre[:k - 1] + bit + centre[k:]
            changes = [i for i, pair in enumerate(zip(centre_history, history(rival)), 2)
                       if pair[0] != pair[1]]
            assert changes == [k], (n, k, changes)
            runs = 1 + sum(x != y for x, y in zip(rival, rival[1:]))
            assert runs <= 4
            rivals_checked += 1
    print(f"Full-core classification: {words_checked} normalized words, n = 0..12.")
    print(f"Single-coordinate differences and four-run bound: {rivals_checked} rivals, n = 2..32.")


def check_decoder():
    total = 0
    largest_overhead = 0
    for n in range(49):
        words = ["0" * n]
        for a in range(1, n):
            for c in range(n - a):
                words.append("0" * a + "1" * (n - a - c) + "0" * c)
        for word in words:
            asked = []

            def query(i):
                assert 1 <= i <= n
                asked.append(i)
                return periods(word[:i])

            assert reconstruct(n, query) == word, (n, word, asked)
            lower = (n - 1).bit_length() if n else 0
            assert len(asked) <= lower + 2, (n, word, asked)
            largest_overhead = max(largest_overhead, len(asked) - lower)
            total += 1
    print(f"Three-run decoder: {total} words, n = 0..48; "
          f"largest cost minus ceil(log2 n) for n >= 1: {largest_overhead}.")


if __name__ == "__main__":
    verify()
    check_decoder()
