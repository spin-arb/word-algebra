"""Exhaustive finite cross-check for the two dictionary orders (Python 3)."""
from collections import Counter, defaultdict
from itertools import groupby, product


def rotations(word):
    return [word[i:] + word[:i] for i in range(len(word))]


def bwt(word):
    return tuple(row[-1] for row in sorted(rotations(word)))


def dictionary_column(context, multiplicities, source_blocks):
    forward = sorted(multiplicities, key=lambda r: r + context)
    label = {r: i for i, r in enumerate(forward)}
    rank = {a: i for i, a in enumerate(source_blocks)}
    backward = sorted(forward, key=lambda r: tuple(rank[a] for a in reversed(r)))
    return tuple(label[r] for r in backward for _ in range(multiplicities[r]))


def check_factors(text, blocks):
    n = len(text)
    repeated = text * 3
    counts = Counter()
    for length in range(n + 2):
        starts = defaultdict(list)
        for i in range(n):
            starts[repeated[i:i + length]].append(i)
        for w, positions in starts.items():
            ends = positions[1:] + [n + positions[0]]
            gaps = [repeated[i:j] for i, j in zip(positions, ends)]
            predicted = dictionary_column(w, Counter(gaps), blocks)
            # Rank the next gap by the first *ambient rotation* that starts it.
            # This reference labelling never compares reversed or padded gap keys.
            labels = {}
            for _, gap in sorted(zip((repeated[i:i + n] for i in positions), gaps)):
                if gap not in labels:
                    labels[gap] = len(labels)
            actual = bwt(tuple(labels[r] for r in gaps))
            assert predicted == actual, (text, w, blocks, predicted, actual)
            counts['factors'] += 1
            if blocks == tuple(sorted(blocks, reverse=True)):
                counts['perfect source'] += 1
                if predicted != tuple(sorted(predicted, reverse=True)):
                    counts['losses'] += 1
    return counts


def main():
    for size, bound in ((2, 10), (3, 10), (4, 8)):
        counts = Counter()
        for n in range(size, bound + 1):
            for text in product(range(size), repeat=n):
                if len(set(text)) != size:
                    continue
                rows = rotations(text)
                if text != min(rows) or len(set(rows)) != n:
                    continue
                counts['primitive necklaces'] += 1
                blocks = tuple(a for a, _ in groupby(bwt(text)))
                if len(blocks) != size:
                    continue
                counts['clustering'] += 1
                counts.update(check_factors(text, blocks))
        print(f'alphabet {size}, n <= {bound}: {dict(counts)}')
    assert check_factors((0,), (0,))['factors'] == 3
    print('Unary boundary passed.')


if __name__ == '__main__':
    main()
