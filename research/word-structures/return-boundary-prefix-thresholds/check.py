"""Compare border first-passage times with finite and cyclic occurrence oracles."""

from itertools import combinations, product


def threshold_profile(word):
    """Return running heights, first positive starts and positive occurrence counts."""
    border = [0] * (len(word) + 1)
    heights = [0]
    starts = []
    for end in range(1, len(word) + 1):
        length = border[end - 1]
        if end > 1:
            while length and word[length] != word[end - 1]:
                length = border[length]
            if word[length] == word[end - 1]:
                length += 1
        border[end] = length
        if length > len(starts):
            assert length == len(starts) + 1
            starts.append(end - length)
        heights.append(len(starts))
    occurrences = [1] * (len(word) + 1)
    for end in range(len(word), 0, -1):
        occurrences[border[end]] += occurrences[end]
    return heights, starts, [value - 1 for value in occurrences[1:]]


def words(alphabet, maximum):
    for size in range(maximum + 1):
        for letters in product(alphabet, repeat=size):
            yield "".join(letters)


def check_finite(word):
    heights, starts, counts = threshold_profile(word)
    for length, count in enumerate(counts, 1):
        actual = sum(word.startswith(word[:length], j) for j in range(1, len(word)))
        assert actual == count
    for end, height in enumerate(heights):
        fragment = word[:end]
        observed = []
        for length in range(1, end + 1):
            for start in range(1, end - length + 1):
                if fragment[start:start + length] == fragment[:length]:
                    observed.append(start)
                    break
        assert len(observed) == height and observed == starts[:height]
        if end:
            assert height < end
            assert fragment.find(fragment[:height + 1], 1) == -1


def cyclic_returns(row, length):
    doubled = row * 3
    marker = row[:length]
    ends = [j for j in range(len(row) + 1) if doubled[j:j + length] == marker]
    return [(doubled[a:b], doubled[a + length:b + length]) for a, b in zip(ends, ends[1:])]


def check_rotations(word):
    rotations = {word[i:] + word[:i] for i in range(len(word))}
    if not word or len(rotations) < len(word):
        return 0
    cases = 0
    for first, second in combinations(sorted(rotations), 2):
        common = next(i for i in range(len(word)) if first[i] != second[i])
        _, starts, counts = threshold_profile(first[:common])
        for length in range(1, common + 1):
            labels = cyclic_returns(first, length)
            other = cyclic_returns(second, length)
            left, right = labels[0]
            other_left, other_right = other[0]
            assert len(labels) == len(other)
            mismatch = next((i for i, pair in enumerate(zip(labels, other)) if pair[0] != pair[1]), None)
            assert mismatch is not None and mismatch == counts[length - 1]
            assert (left == other_left) == (right == other_right) == (length <= len(starts))
            if length <= len(starts):
                assert first[:starts[length - 1]] == left
            cases += 1
    return cases


if __name__ == "__main__":
    total = 0
    for alphabet, bound in [("01", 10), ("012", 7)]:
        for word in words(alphabet, bound):
            check_finite(word)
            total += 1
    contexts = sum(check_rotations(word) for word in words("01", 8))
    print(f"{total} finite input words; {contexts} rotation-pair/context tests")
