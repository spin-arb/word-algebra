"""Exhaustively check exact-query ambiguity, using literal substring equality."""
from itertools import product


def history(word):
    return tuple(
        tuple(p for p in range(1, size + 1) if word[:size - p] == word[p:size])
        for size in range(1, len(word) + 1)
    )


def normalized_words(n):
    if n == 0:
        yield ""
    else:
        for suffix in product("01", repeat=n - 1):
            yield "0" + "".join(suffix)


def full_core_by_erasure(words, histories, n):
    # Group all words by their full transcript with a single answer erased.
    candidates = set(words)
    for omitted in range(1, n):
        fibres = {}
        for word, answers in histories.items():
            key = answers[:omitted] + answers[omitted + 1:]
            fibres.setdefault(key, []).append(word)
        candidates.intersection_update(
            word for fibre in fibres.values() if len(fibre) > 1 for word in fibre
        )
    return candidates


def main():
    small = {0: {""}, 1: {"0"}, 2: {"00", "01"}, 3: {"001", "011"},
             4: {"0011", "0110"}}
    for n in range(13):
        words = list(normalized_words(n))
        histories = {word: history(word) for word in words}
        hard = full_core_by_erasure(words, histories, n)
        expected = small[n] if n in small else {"00" + "1" * (n - 2)}
        assert hard == expected, (n, hard, expected)
        for word in hard:
            for k in range(1, n):
                other = word[:k] + ("1" if word[k] == "0" else "0") + word[k + 1:]
                different = [i for i, pair in enumerate(zip(histories[word], histories[other]))
                             if pair[0] != pair[1]]
                assert different == [k], (word, other, different)
        print(f"n={n:2} normalized={len(words):4} full-core={sorted(hard)!r}")


if __name__ == "__main__":
    main()
