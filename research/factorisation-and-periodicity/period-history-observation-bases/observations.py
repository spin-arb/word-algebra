"""Binary prefix-period erasure decoding and minimal observation certificates.

Positive periods include the prefix length. Words use 0 and 1; nonempty
outputs start with 0, choosing one representative up to alphabet exchange.
"""


def history(word):
    if any(c not in "01" for c in word):
        raise ValueError("word must be binary")
    result = {}
    old = frozenset()
    for i, letter in enumerate(word, 1):
        old = frozenset({i} | {p for p in old if word[i - p - 1] == letter})
        result[i] = old
    return result


def _validate(length, observations):
    if type(length) is not int or length < 0:
        raise ValueError("length must be a nonnegative integer")
    result = {}
    for i, periods in observations.items():
        if type(i) is not int or not 1 <= i <= length:
            raise ValueError("observation lengths must be in 1..length")
        values = frozenset(periods)
        if any(type(p) is not int or not 1 <= p <= i for p in values):
            raise ValueError("positive periods must be in 1..prefix length")
        result[i] = values
    return result


def completions(length, observations):
    """Yield every normalized completion; branch only at unobserved positions."""
    observations = _validate(length, observations)
    if any(i not in values for i, values in observations.items()):
        return

    def visit(word, old):
        i = len(word) + 1
        if i > length:
            yield word
            return
        wanted = observations.get(i)
        choices = "0" if i == 1 else (
            ("0" if i - 1 in wanted else "1") if wanted is not None else "01"
        )
        for letter in choices:
            new = frozenset({i} | {p for p in old if word[i - p - 1] == letter})
            if wanted is None or wanted == new:
                yield from visit(word + letter, new)

    yield from visit("", frozenset())


def ambiguity_witness(word, observed):
    """Return another normalized completion, or None when the word is unique."""
    if word and word[0] != "0":
        raise ValueError("word must be normalized to start with 0")
    all_sets = history(word)
    for candidate in completions(len(word), {i: all_sets[i] for i in observed}):
        if candidate != word:
            return candidate
    return None


def minimal_basis(word, order=None):
    """Greedy inclusion-minimal prefix observations, with deletion rivals.

    The order may be any permutation of 2..n. It controls which minimal basis
    is found, not its correctness. This does not promise minimum cardinality.
    """
    all_sets = history(word)
    if word and word[0] != "0":
        raise ValueError("word must be normalized to start with 0")
    required = set(range(2, len(word) + 1))
    order = list(sorted(required) if order is None else order)
    if len(order) != len(required) or set(order) != required:
        raise ValueError("deletion order must be a permutation of 2..n")
    rivals = {}
    for i in order:
        witness = ambiguity_witness(word, required - {i})
        if witness is None:
            required.remove(i)
        else:
            rivals[i] = witness
    return {i: all_sets[i] for i in sorted(required)}, rivals


def flip_separators(word, position):
    """Pairs (prefix length, period) whose truth changes after one bit flip.

    Uses the incident-edge criterion, not the period sets of the flipped word.
    Position is zero-based. This applies even to a flip of the first position.
    """
    history(word)  # Validate alphabet.
    if type(position) is not int or not 0 <= position < len(word):
        raise ValueError("position must index the word")
    for i in range(position + 1, len(word) + 1):
        for p in range(1, i):
            neighbors = [j for j in (position - p, position + p) if 0 <= j < i]
            if not neighbors or len({word[j] for j in neighbors}) != 1:
                continue
            if all(word[j] == word[j + p] for j in range(i - p)
                   if position not in (j, j + p)):
                yield i, p


def two_run_search(length, query):
    """Recover r in 0^r 1^(n-r), 1<=r<=n, from exact prefix-period queries."""
    if type(length) is not int or length < 1:
        raise ValueError("length must be positive")
    lo, hi = 1, length
    while lo < hi:
        i = (lo + hi + 1) // 2
        periods = frozenset(query(i))
        if periods == frozenset(range(1, i + 1)):
            lo = i
        elif periods == frozenset({i}):
            hi = i - 1
        else:
            raise ValueError("response violates the two-run promise")
    return lo
