"""Count, generate and index binary one-letter extensions by exact period sets.

Period sets contain positive periods only. Letters are a and b, in that
order, and fixed positions in the extended word are zero-based.
"""

import argparse


LETTERS = "ab"


def _periods(values, length):
    periods = frozenset(values)
    if any(type(period) is not int or not 1 <= period <= length for period in periods):
        raise ValueError(f"periods must be integers in 1..{length}")
    return periods


def _add_period(partition, period):
    """Join an equivalence partition with all old equalities for period."""
    parent = list(partition)

    def root(index):
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    for left in range(len(parent) - period):
        first = root(left)
        second = root(left + period)
        parent[max(first, second)] = min(first, second)
    return tuple(root(index) for index in range(len(parent)))


def _signed_partitions(base, missing):
    """Expand exclusion of each missing period, collecting identical terms."""
    coefficients = {base: 1}
    for period in missing:
        updated = coefficients.copy()
        for partition, coefficient in coefficients.items():
            joined = _add_period(partition, period)
            updated[joined] = updated.get(joined, 0) - coefficient
        coefficients = {
            partition: coefficient
            for partition, coefficient in updated.items()
            if coefficient
        }
    return [
        (partition, len(set(partition)), coefficient)
        for partition, coefficient in coefficients.items()
    ]


def _colourings(partition, components, pins):
    fixed_components = {}
    for position, letter in pins.items():
        if fixed_components.setdefault(partition[position], letter) != letter:
            return 0
    return 1 << (components - len(fixed_components))


class TransitionFibre:
    """Extended words having exact periods before and after their last letter."""

    def __init__(self, length, before, after):
        if type(length) is not int or length < 0:
            raise ValueError("prefix length must be a nonnegative integer")
        before = _periods(before, length)
        after = _periods(after, length + 1)
        self.length = length
        self._terms = []
        self._anchors = {}

        if (length and length not in before) or length + 1 not in after:
            return
        retained = after - {length + 1}
        if not retained <= before:
            return

        self._anchors = {
            appended: {
                length - period: appended if period in retained else opposite
                for period in before
            }
            for appended, opposite in ("ab", "ba")
        }
        base = tuple(range(length))
        for period in sorted(before):
            base = _add_period(base, period)
        if _colourings(base, len(set(base)), self._anchors["a"]):
            missing = sorted(set(range(1, length + 1)) - before)
            self._terms = _signed_partitions(base, missing)

    def _fixed(self, fixed):
        pins = {} if fixed is None else dict(fixed)
        if any(
            type(position) is not int or not 0 <= position <= self.length
            for position in pins
        ):
            raise ValueError(f"fixed positions must be integers in 0..{self.length}")
        if any(letter not in ("a", "b") for letter in pins.values()):
            raise ValueError("fixed letters must be a or b")
        return pins

    def _count(self, fixed):
        total = 0
        for appended, anchors in self._anchors.items():
            if fixed.get(self.length, appended) != appended:
                continue
            if any(fixed.get(position, letter) != letter for position, letter in anchors.items()):
                continue
            pins = {position: letter for position, letter in fixed.items() if position < self.length}
            pins.update(anchors)
            total += sum(
                coefficient * _colourings(partition, components, pins)
                for partition, components, coefficient in self._terms
            )
        return total

    def count(self, fixed=None):
        """Return the number of extended words agreeing with optional pins."""
        return self._count(self._fixed(fixed))

    def _unrank(self, index, fixed):
        pins = fixed.copy()
        for position in range(self.length + 1):
            if position in pins:
                continue
            pins[position] = "a"
            first_count = self._count(pins)
            if index >= first_count:
                pins[position] = "b"
                index -= first_count
        return "".join(pins[position] for position in range(self.length + 1))

    def unrank(self, index, fixed=None):
        """Reconstruct a word from its zero-based rank with optional pins."""
        pins = self._fixed(fixed)
        if type(index) is not int or not 0 <= index < self._count(pins):
            raise IndexError("rank out of range")
        return self._unrank(index, pins)

    def rank(self, word, fixed=None):
        """Return the zero-based rank of a word with optional pins."""
        pins = self._fixed(fixed)
        if len(word) != self.length + 1 or any(letter not in LETTERS for letter in word):
            raise ValueError("word must be binary with the prescribed extended length")
        if any(word[position] != letter for position, letter in pins.items()):
            raise ValueError("word conflicts with a fixed letter")
        index = 0
        for position, letter in enumerate(word):
            if position in pins:
                continue
            if letter == "b":
                pins[position] = "a"
                index += self._count(pins)
            pins[position] = letter
        if not self._count(pins):
            raise ValueError("word is outside the transition fibre")
        return index

    def words(self, fixed=None):
        """Yield the fibre in lexicographic order with optional pins."""
        pins = self._fixed(fixed)
        for index in range(self._count(pins)):
            yield self._unrank(index, pins)


def _parse_periods(text):
    return map(int, text.split(",")) if text else ()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int, help="length before appending")
    parser.add_argument("before", type=_parse_periods, help="comma-separated positive periods")
    parser.add_argument("after", type=_parse_periods, help="comma-separated positive periods")
    parser.add_argument("--append", choices=LETTERS, help="fix the appended letter")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--words", action="store_true", help="list all matching words")
    output.add_argument("--rank", help="find the zero-based rank of a matching word")
    output.add_argument("--unrank", type=int, help="reconstruct the word with the specified rank")
    args = parser.parse_args()
    try:
        fibre = TransitionFibre(args.length, args.before, args.after)
        fixed = {args.length: args.append} if args.append else None
        if args.words:
            for word in fibre.words(fixed):
                print(word)
        elif args.rank is not None:
            print(fibre.rank(args.rank, fixed))
        elif args.unrank is not None:
            print(fibre.unrank(args.unrank, fixed))
        else:
            print(fibre.count(fixed))
    except (ValueError, IndexError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
