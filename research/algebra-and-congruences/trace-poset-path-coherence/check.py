"""Frozen exhaustive checks; run with python3 check.py (standard library only)."""
from collections import Counter, deque
from itertools import combinations, permutations, product
from trace_paths import (canonical_order, contract_loop, height, independence,
    neighbours, normal_word, peak_replacement, predecessors, sorting_path,
    spanning_paths, swap, verify_certificate)


def literal_class(word, relation):
    # Separate word-valued oracle, without occurrence posets.
    seen, queue = {word}, deque([word])
    while queue:
        w = queue.popleft()
        for i in range(len(w) - 1):
            if w[i] != w[i + 1] and frozenset(w[i:i + 2]) in relation:
                v = w[:i] + (w[i + 1], w[i]) + w[i + 2:]
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
    return seen


def check_class(word, relation, counts):
    target = canonical_order(word, relation)
    paths = spanning_paths(word, relation, target)
    for state, path in paths.items():
        reduced = sorting_path(state, target)
        assert len(reduced) - 1 == height(state, target)
        for a, b in zip(reduced, reduced[1:]):
            assert b in [v for _, v in neighbours(a, word, relation)]
        down = [(i, v) for i, v in neighbours(state, word, relation)
                if height(v, target) < height(state, target)]
        for (_, left), (_, right) in combinations(down, 2):
            kind, lower = peak_replacement(left, state, right)
            assert all(height(v, target) < height(state, target) for v in lower)
            for a, b in zip(lower, lower[1:]):
                assert b in [v for _, v in neighbours(a, word, relation)]
            counts['local_' + kind] += 1
        for _, other in neighbours(state, word, relation):
            if state >= other:  # One loop per undirected edge, including tree edges.
                continue
            loop = path + list(reversed(paths[other]))
            edits = contract_loop(loop, target)
            result = verify_certificate(word, relation, loop, target, edits)
            counts.update({'edit_' + k: v for k, v in result.items()})
            counts['loops'] += 1
    counts['classes'] += 1
    counts['vertices'] += len(paths)


def main():
    counts = Counter()
    pairs = list(combinations(range(3), 2))
    checked = set()
    projection_normals = {}
    for mask in range(8):
        relation = independence(pair for i, pair in enumerate(pairs) if mask >> i & 1)
        for n in range(6):
            for word in product(range(3), repeat=n):
                pred = predecessors(word, relation)
                extensions = {p for p in permutations(range(n))
                    if all(p.index(a) < p.index(b)
                           for b, lower in enumerate(pred) for a in lower)}
                literal = literal_class(word, relation)
                projected = {tuple(word[i] for i in p) for p in extensions}
                assert projected == literal and len(extensions) == len(literal)
                normal = normal_word(word, relation)
                assert normal == min(literal)
                signature = (tuple(word.count(a) for a in range(3)),
                    tuple(tuple(a for a in word if a in pair) for pair in pairs
                          if frozenset(pair) not in relation))
                projection_key = mask, signature
                assert projection_normals.setdefault(projection_key, normal) == normal
                counts['projection_signatures'] += 1
                assert all(normal_word(v, relation) == normal for v in literal)
                # Every split tests quotient multiplication, including empty pieces.
                for cut in range(n + 1):
                    assert normal_word(normal_word(word[:cut], relation)
                        + normal_word(word[cut:], relation), relation) == normal
                    counts['product_splits'] += 1
                key = mask, normal
                if key not in checked:
                    checked.add(key)
                    check_class(word, relation, counts)
                counts['words'] += 1
    check_class(tuple(range(4)), independence(combinations(range(4), 2)), counts)
    assert counts['local_square'] and counts['local_hexagon']
    assert counts['edit_square'] and counts['edit_hexagon']

    relation = independence(((0, 1), (1, 2)))
    source = (2, 1, 0)
    terminals = set()
    queue, seen = [source], {source}
    while queue:
        w = queue.pop()
        next_words = [v for i, v in neighbours(tuple(range(3)), w, relation)
                      if w[i] > w[i + 1]]
        successors = [tuple(w[i] for i in v) for v in next_words]
        if not successors:
            terminals.add(w)
        for v in successors:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    assert terminals == {(1, 2, 0), (2, 0, 1)}
    assert normal_word(source, relation) == (1, 2, 0)
    print('Alphabet-oriented nonconfluence: 210 -> 120 and 210 -> 201; both terminal')

    def total_swap(w, i, rel):
        return swap(w, i) if frozenset(w[i:i + 2]) in rel else w
    relation = independence(((0, 1),))
    w = (0, 1, 2)
    def run(indices):
        state = w
        for i in indices:
            state = total_swap(state, i, relation)
        return state
    assert run((0, 1, 0)) == (0, 1, 2)
    assert run((1, 0, 1)) == (1, 0, 2)
    print('Totalized partial swaps: 010 sends 012 to 012; 101 sends 012 to 102')

    # Necessary 2-cells: one unit translation on an oriented edge, zero elsewhere.
    for word, rel, cycle, expected in [
        ((0, 1, 2), independence(combinations(range(3), 2)),
         [0, 1, 0, 1, 0, 1], (6, 6)),
        ((0, 1, 2, 3), independence(((0, 1), (2, 3))),
         [0, 2, 0, 2], (4, 4))]:
        state, vertices = word, [word]
        for i in cycle:
            state = swap(state, i)
            assert state in [v for _, v in neighbours(vertices[-1], word, rel)]
            vertices.append(state)
        assert state == word
        graph = spanning_paths(word, rel, word)
        edges = sum(len(neighbours(v, word, rel)) for v in graph) // 2
        assert (len(graph), edges) == expected
        distinguished = (vertices[0], vertices[1])
        holonomy = sum(1 if (a, b) == distinguished else
                      -1 if (b, a) == distinguished else 0
                      for a, b in zip(vertices, vertices[1:]))
        assert holonomy == 1
        print(f'Necessary cell: {edges}-cycle, reversible edge transports, holonomy={holonomy}')

    # Corrupt a genuine certificate: independent verifier must reject it.
    word = (0, 1, 2)
    relation = independence(combinations(range(3), 2))
    path = [word]
    for i in (0, 1, 0, 1, 0, 1):
        path.append(swap(path[-1], i))
    cert = contract_loop(path, word)
    try:
        verify_certificate(word, relation, path, word, cert[:-1])
    except AssertionError:
        pass
    else:
        raise AssertionError('truncated certificate accepted')
    for key, value in sorted(counts.items()):
        print(f'{key}: {value}')
    print('PASS: occurrence models, canonical products, local cells and loop certificates')


if __name__ == '__main__':
    main()
