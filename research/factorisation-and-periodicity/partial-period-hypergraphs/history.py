"""Exact selected-prefix period fibres; standard-library reference construction.

Periods are positive and include the prefix length; the empty prefix has no
positive periods. Colours are integers in range(q). No word enumeration is used
in compilation, counting, construction, ranking, or obstruction extraction.
"""
from collections import defaultdict
from dataclasses import dataclass
import argparse
import json


def canonical(labels):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in labels)


def merge(partition, pairs):
    """Join equality pairs, returning a canonical position partition."""
    parent = list(range(len(partition)))
    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def join(a, b):
        a, b = root(a), root(b)
        parent[b] = a
    representatives = {}
    for i, label in enumerate(partition):
        if label in representatives:
            join(i, representatives[label])
        else:
            representatives[label] = i
    for a, b in pairs:
        join(a, b)
    return canonical(root(i) for i in range(len(partition)))


def shift_pairs(n, p):
    return tuple((i, i + p) for i in range(n - p))


@dataclass(frozen=True)
class Forbidden:
    length: int
    period: int
    pairs: tuple


class History:
    def __init__(self, length, observations):
        if not isinstance(length, int) or isinstance(length, bool) or length < 0:
            raise ValueError('length must be a nonnegative integer')
        self.length = length
        self.observations = {}
        for n, periods in sorted(observations.items()):
            if not isinstance(n, int) or isinstance(n, bool) or not 0 <= n <= length:
                raise ValueError('observed prefix length outside the word')
            periods = frozenset(periods)
            if any(not isinstance(p, int) or isinstance(p, bool) or not 1 <= p <= n for p in periods):
                raise ValueError('period outside 1..prefix length')
            if n and n not in periods:
                raise ValueError('each nonempty prefix has its length as a period')
            self.observations[n] = periods
        self.base = merge(tuple(range(length)), (
            pair for n, periods in self.observations.items()
            for p in periods for pair in shift_pairs(n, p)))
        self.forbidden = tuple(
            Forbidden(n, p, shift_pairs(n, p))
            for n, periods in self.observations.items()
            for p in range(1, n) if p not in periods)
        self._terms = None

    def quotient_bundles(self):
        """Distinct-class comparisons; each bundle must contain a colour mismatch."""
        return tuple((f.length, f.period, tuple(sorted({
            tuple(sorted((self.base[a], self.base[b]))) for a, b in f.pairs
            if self.base[a] != self.base[b]}))) for f in self.forbidden)

    def unrestricted_obstruction(self):
        """A forbidden (prefix length, shift) forced by all positive observations."""
        for n, p, pairs in self.quotient_bundles():
            if not pairs:
                return n, p
        return None

    def distinct_class_word(self):
        """Canonical witness over an unrestricted alphabet, or None."""
        return self.base if self.unrestricted_obstruction() is None else None

    def terms(self):
        """Compile inclusion-exclusion by merging identical equality partitions."""
        if self._terms is None:
            terms = {self.base: 1}
            # Repeated events have the same idempotent exclusion effect.
            events = dict.fromkeys(merge(self.base, f.pairs) for f in self.forbidden)
            for event in events:
                nxt = defaultdict(int, terms)
                pairs = [(i, j) for j, block in enumerate(event)
                         for i in range(j) if event[i] == block]
                for partition, coefficient in terms.items():
                    nxt[merge(partition, pairs)] -= coefficient
                terms = {p: c for p, c in nxt.items() if c}
            self._terms = terms
        return dict(self._terms)

    def polynomial(self):
        """Return exponent -> coefficient of the alphabet-size polynomial."""
        result = defaultdict(int)
        for partition, coefficient in self.terms().items():
            result[len(set(partition))] += coefficient
        return {degree: coefficient for degree, coefficient in sorted(result.items())
                if coefficient}

    def _pins(self, q, pins):
        if not isinstance(q, int) or isinstance(q, bool) or q < 0:
            raise ValueError('alphabet size must be a nonnegative integer')
        pins = dict(pins or {})
        if any(not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < self.length
               or not isinstance(c, int) or isinstance(c, bool) or not 0 <= c < q
               for i, c in pins.items()):
            raise ValueError('pin position or colour outside its range')
        return pins

    def count(self, q=2, pins=None):
        pins = self._pins(q, pins)
        result = 0
        for partition, coefficient in self.terms().items():
            fixed = {}
            for i, colour in pins.items():
                block = partition[i]
                if block in fixed and fixed[block] != colour:
                    break
                fixed[block] = colour
            else:
                result += coefficient * q ** (len(set(partition)) - len(fixed))
        return result

    def unrank(self, rank, q=2, pins=None):
        pins = self._pins(q, pins)
        if not isinstance(rank, int) or isinstance(rank, bool) or not 0 <= rank < self.count(q, pins):
            raise ValueError('rank outside the fibre')
        for i in range(self.length):
            if i in pins:
                continue
            for colour in range(q):
                pins[i] = colour
                block = self.count(q, pins)
                if rank < block:
                    break
                rank -= block
            else:
                raise AssertionError('count and reconstruction disagree')
        return tuple(pins[i] for i in range(self.length))

    def rank(self, word, q=2, pins=None):
        pins = self._pins(q, pins)
        word = tuple(word)
        if len(word) != self.length or any(not isinstance(c, int) or isinstance(c, bool)
                                          or not 0 <= c < q for c in word):
            raise ValueError('word outside length/alphabet domain')
        if any(word[i] != c for i, c in pins.items()):
            raise ValueError('word violates a pin')
        if self.count(q, dict(enumerate(word))) != 1:
            raise ValueError('word does not realise the observations')
        result = 0
        for i, actual in enumerate(word):
            if i in pins:
                continue
            for colour in range(actual):
                pins[i] = colour
                result += self.count(q, pins)
            pins[i] = actual
        return result

    def forgettable(self, lengths, q=2):
        """Does deleting these complete observations preserve this q-ary fibre?"""
        lengths = frozenset(lengths)
        if not lengths <= self.observations.keys():
            raise ValueError('cannot forget an unobserved prefix')
        reduced = History(self.length, {n: p for n, p in self.observations.items()
                                        if n not in lengths})
        return reduced.count(q) == self.count(q)

    def minimal_observations(self, q=2):
        """An inclusion-minimal subhistory defining the same q-ary fibre."""
        target = self.count(q)
        remaining = dict(self.observations)
        for n in self.observations:
            trial = {m: p for m, p in remaining.items() if m != n}
            if History(self.length, trial).count(q) == target:
                remaining = trial
        return remaining

    def minimal_obstruction(self, q=2):
        """Deletion-minimal incompatible observation subfamily, or None."""
        return self.minimal_observations(q) if self.count(q) == 0 else None


def ruler_history(k):
    """k observations with exactly (q)_k words of length 2**k-1."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError('k must be a positive integer')
    n = 2 ** k - 1
    observations = {2 ** j: {2 ** j} for j in range(1, k)}
    observations[n] = {2 ** k - 2 ** j for j in range(k)}
    return History(n, observations)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('length', type=int)
    parser.add_argument('observations', help='JSON object: prefix length -> positive periods')
    parser.add_argument('--alphabet', type=int, default=2)
    parser.add_argument('--unrank', type=int)
    args = parser.parse_args()
    data = json.loads(args.observations)
    h = History(args.length, {int(n): p for n, p in data.items()})
    result = {'count': h.count(args.alphabet), 'polynomial': h.polynomial(),
              'unrestricted_obstruction': h.unrestricted_obstruction()}
    if args.unrank is not None:
        result['word'] = h.unrank(args.unrank, args.alphabet)
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
