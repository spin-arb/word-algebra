"""Exact finite trace operations and checkable square/hexagon loop contractions.

Letters must be hashable and totally ordered. Independence is a set of
frozenset pairs of distinct letters. Occurrences are indexed in the input word.
"""
from collections import deque
from dataclasses import dataclass


def independence(pairs):
    result = frozenset(frozenset(pair) for pair in pairs)
    if any(len(pair) != 2 for pair in result):
        raise ValueError("independence pairs must contain two distinct letters")
    return result


def independent(a, b, relation):
    return a != b and frozenset((a, b)) in relation


def predecessors(word, relation):
    """Transitive predecessor sets of the dependence-occurrence poset."""
    pred = []
    for j, b in enumerate(word):
        lower = set()
        for i in range(j):
            if not independent(word[i], b, relation):
                lower.add(i)
                lower.update(pred[i])
        pred.append(frozenset(lower))
    return tuple(pred)


def canonical_order(word, relation):
    pred = predecessors(word, relation)
    remaining, done, result = set(range(len(word))), set(), []
    while remaining:
        i = min((i for i in remaining if pred[i] <= done),
                key=lambda i: (word[i], i))
        result.append(i)
        done.add(i)
        remaining.remove(i)
    return tuple(result)


def normal_word(word, relation):
    return tuple(word[i] for i in canonical_order(word, relation))


def swap(state, i):
    if not 0 <= i < len(state) - 1:
        raise ValueError("swap index out of range")
    return state[:i] + (state[i + 1], state[i]) + state[i + 2:]


def neighbours(state, word, relation):
    return [(i, swap(state, i)) for i in range(len(state) - 1)
            if independent(word[state[i]], word[state[i + 1]], relation)]


def swap_index(a, b):
    changed = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    if len(a) != len(b) or len(changed) != 2:
        raise ValueError("not an adjacent transposition")
    i, j = changed
    if j != i + 1 or swap(a, i) != b:
        raise ValueError("not an adjacent transposition")
    return i


def rank_map(target):
    return {x: i for i, x in enumerate(target)}


def height(state, target):
    rank = rank_map(target)
    values = [rank[x] for x in state]
    return sum(a > b for i, a in enumerate(values) for b in values[i + 1:])


def sorting_path(state, target):
    """Leftmost adjacent inversion sort, valid for two extensions of one poset."""
    rank = rank_map(target)
    path = [state]
    while state != target:
        i = next(i for i in range(len(state) - 1)
                 if rank[state[i]] > rank[state[i + 1]])
        state = swap(state, i)
        path.append(state)
    return path


def peak_replacement(left, top, right):
    """Lower boundary of cancellation, disjoint square, or overlap hexagon."""
    i, j = swap_index(top, left), swap_index(top, right)
    if i == j:
        return "cancel", [left]
    if abs(i - j) > 1:
        bottom = swap(left, j)
        assert bottom == swap(right, i)
        return "square", [left, bottom, right]
    lower_left, lower_right = swap(left, j), swap(right, i)
    bottom = swap(lower_left, i)
    assert bottom == swap(lower_right, j)
    return "hexagon", [left, lower_left, bottom, lower_right, right]


@dataclass(frozen=True)
class Edit:
    start: int
    kind: str
    replacement: tuple


def contract_loop(path, target):
    """Return elementary edits reducing a loop based at target to its vertex.

    Preconditions: every vertex is a linear extension of one occurrence poset;
    each edge is one legal independent swap; path[0] == path[-1] == target.
    verify_certificate independently checks these preconditions and every edit.
    """
    path = list(path)
    if not path or path[0] != target or path[-1] != target:
        raise ValueError("loop must be based at target")
    edits = []
    while len(path) > 1:
        k = max(range(1, len(path) - 1), key=lambda k: height(path[k], target))
        kind, replacement = peak_replacement(*path[k - 1:k + 2])
        edits.append(Edit(k - 1, kind, tuple(replacement)))
        path[k - 1:k + 2] = replacement
    return edits


def verify_certificate(word, relation, initial, target, edits):
    """Replay untrusted edits, checking domains, boundaries, and strict measure."""
    pred = predecessors(word, relation)

    def valid_vertex(v):
        assert sorted(v) == list(range(len(word)))
        positions = rank_map(v)
        assert all(positions[a] < positions[b]
                   for b, lower in enumerate(pred) for a in lower)

    def valid_path(p):
        for v in p:
            valid_vertex(v)
        for a, b in zip(p, p[1:]):
            i = swap_index(a, b)
            assert independent(word[a[i]], word[a[i + 1]], relation)

    path = list(initial)
    assert path and path[0] == path[-1] == target
    valid_path(path)
    counts = {"cancel": 0, "square": 0, "hexagon": 0}
    for edit in edits:
        k = edit.start
        assert 0 <= k <= len(path) - 3
        old = path[k:k + 3]
        left, top, right = old
        i, j = swap_index(top, left), swap_index(top, right)
        replacement = list(edit.replacement)
        assert replacement[0] == left and replacement[-1] == right
        valid_path(replacement)
        if edit.kind == "cancel":
            assert i == j and replacement == [left]
        elif edit.kind == "square":
            assert abs(i - j) > 1 and len(replacement) == 3
            assert swap_index(left, replacement[1]) == j
            assert swap_index(replacement[1], right) == i
        elif edit.kind == "hexagon":
            assert abs(i - j) == 1 and len(replacement) == 5
            assert [swap_index(a, b) for a, b in
                    zip(replacement, replacement[1:])] == [j, i, j, i]
        else:
            raise AssertionError("unknown cell")
        top_height = height(top, target)
        assert height(left, target) == height(right, target) == top_height - 1
        assert all(height(v, target) < top_height for v in replacement)
        # Replacement removes one maximal height and adds only lower heights.
        path[k:k + 3] = replacement
        counts[edit.kind] += 1
    assert path == [target]
    return counts


def spanning_paths(word, relation, target):
    """BFS paths from target to every representative (occurrences retained)."""
    paths = {target: [target]}
    queue = deque([target])
    while queue:
        state = queue.popleft()
        for _, other in neighbours(state, word, relation):
            if other not in paths:
                paths[other] = paths[state] + [other]
                queue.append(other)
    return paths
