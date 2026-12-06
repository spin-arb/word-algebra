"""Exact binary one-letter period transitions via the period-tail construction."""

from argparse import ArgumentParser
from dataclasses import dataclass
from typing import NamedTuple


class Transition(NamedTuple):
    prefix: str
    appended: str


@dataclass(frozen=True)
class Obstruction:
    """A rejected transition or branch.

    Pins are (old position, bit) pairs. Positions start at zero. A zero bit
    means the appended letter, and a one bit means the other binary letter.
    """

    reason: str
    periods: tuple[int, ...]
    pins: tuple[tuple[int, int], ...] = ()


def _period_classes(periods):
    """Build position labels by replacing letters in the tail construction."""
    classes = ()
    parent = []

    def root(label):
        while label != parent[label]:
            parent[label] = parent[parent[label]]
            label = parent[label]
        return label

    for left, right in reversed(list(zip(periods, periods[1:]))):
        gap = right - left
        if gap <= len(classes):
            for first, second in zip(classes, classes[gap:]):
                parent[root(first)] = root(second)
            classes = classes[:gap] + classes
        else:
            free = gap - len(classes)
            filler = tuple(range(len(parent), len(parent) + free))
            classes = classes + filler + classes
            parent.extend(filler)

    labels = {}
    classes = tuple(labels.setdefault(root(label), len(labels)) for label in classes)
    return classes, len(labels)


def _endpoint(periods):
    periods = tuple(periods)
    if 0 not in periods or any(type(p) is not int or p < 0 for p in periods):
        raise ValueError("period sets must contain 0 and only nonnegative integers")
    return frozenset(periods)


def _can_mismatch(inequalities, values):
    """Return true when some pair can differ in a completion of values."""
    return any(
        values[left] is None or values[right] is None or values[left] != values[right]
        for left, right in inequalities
    )


def transition_events(before, after, *, alphabet=("a", "b"), appended=None):
    """Yield witnesses and rejected branches for the given exact period sets.

    The input uses the repository's convention, including 0 and the length.
    The maximum of each set is its length. Append either letter by default.
    Obstructions cover the rejected search space in one orientation with the
    appended letter as bit zero, so they apply to either actual append letter.
    """
    before = _endpoint(before)
    after = _endpoint(after)
    n = max(before)
    if max(after) != n + 1:
        raise ValueError("the maximum of the second set must exceed the first by one")
    a, b = alphabet
    if any(not isinstance(c, str) or len(c) != 1 for c in (a, b)) or a == b:
        raise ValueError("the binary alphabet must have two distinct characters")
    if appended is not None and appended not in (a, b):
        raise ValueError("the appended letter must belong to the alphabet")
    letters = (a, b) if appended is None else (appended,)

    promoted = sorted(after - before - {n + 1})
    if promoted:
        yield Obstruction("new-old-period", (promoted[0],))
        return

    classes, count = _period_classes(sorted(before))
    representatives = {}
    for position, label in enumerate(classes):
        representatives.setdefault(label, position)

    fixed = [None] * count
    anchors = {}
    for p in sorted(before - {0}):
        label = classes[n - p]
        bit = int(p not in after)
        if fixed[label] is not None and fixed[label] != bit:
            yield Obstruction("opposite-anchors", (anchors[label], p))
            return
        fixed[label] = bit
        anchors[label] = p

    clauses = []
    for p in sorted(set(range(1, n)) - before):
        inequalities = {
            tuple(sorted((left, right)))
            for left, right in zip(classes, classes[p:])
            if left != right
        }
        clauses.append((p, tuple(sorted(inequalities))))

    stack = [tuple(fixed)]
    while stack:
        values = stack.pop()
        extra_period = next(
            (p for p, pairs in clauses if not _can_mismatch(pairs, values)), None
        )
        if extra_period is not None:
            pins = tuple(sorted(
                (representatives[label], bit)
                for label, bit in enumerate(values)
                if bit is not None
            ))
            yield Obstruction("forced-extra-period", (extra_period,), pins)
            continue

        if None in values:
            label = values.index(None)
            for bit in (1, 0):
                stack.append(values[:label] + (bit,) + values[label + 1:])
            continue

        for letter in letters:
            symbols = (letter, b if letter == a else a)
            yield Transition("".join(symbols[values[label]] for label in classes), letter)


def generate_transitions(before, after, *, alphabet=("a", "b"), appended=None):
    """Yield every pair (prefix, appended letter) satisfying both endpoints."""
    for event in transition_events(before, after, alphabet=alphabet, appended=appended):
        if isinstance(event, Transition):
            yield event


def _period_argument(text):
    return {int(field) for field in text.split(",")}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("before", type=_period_argument, help="comma-separated old periods")
    parser.add_argument("after", type=_period_argument, help="comma-separated new periods")
    parser.add_argument("--append", choices=("a", "b"), help="fix the appended letter")
    parser.add_argument("--all", action="store_true", help="print every witness")
    parser.add_argument("--explain", action="store_true", help="print rejected branches")
    args = parser.parse_args()

    found = False
    try:
        for event in transition_events(args.before, args.after, appended=args.append):
            if isinstance(event, Transition):
                if args.all or not found:
                    extended = event.prefix + event.appended
                    print(f"{event.prefix!r} + {event.appended!r} = {extended!r}")
                found = True
                if not args.all and not args.explain:
                    break
            elif args.explain:
                print(event)
    except ValueError as error:
        parser.error(str(error))
    if not found:
        print("No binary witness.")
    return 0 if found else 1


if __name__ == "__main__":
    raise SystemExit(main())
