"""Reference search with no supplied period, cut, or earlier occurrence."""
from itertools import product


def period(word, p):
    return all(word[k] == word[k - p] for k in range(p, len(word)))


def square_break(text, r, p):
    if not 2 * p <= r < len(text):
        return False
    square = text[r - 2 * p:r]
    return (period(square, p)
            and all(not period(square, d) for d in range(1, p))
            and text[r] != text[r - p])


def query(text, j, length):
    assert 0 <= j < len(text) and 1 <= length <= len(text) - j
    word = text[j:j + length]
    # Prefer a large witness; this is deterministic, not an optimality claim.
    witness = next(((p, delta)
                    for p in range((length - 1) // 2, 0, -1)
                    for delta in range(2 * p, length)
                    if square_break(word, delta, p)), None)
    if witness is None:
        return None, [], []
    p, delta = witness
    anchors = [r for r in range(2 * p, j + delta)
               if square_break(text, r, p)]
    starts = [r - delta for r in anchors
              if r >= delta and text[r - delta:r - delta + length] == word]
    return witness, anchors, starts


def literal(text, j, length):
    return [i for i in range(j)
            if text[i:i + length] == text[j:j + length]]


def run_boundary_oracle(text, r, p):
    # Independent interval definition, deliberately slow.
    for left in range(r - 2 * p + 1):
        word = text[left:r]
        if (period(word, p) and all(not period(word, d) for d in range(1, p))
                and (left == 0 or text[left - 1] != text[left - 1 + p])
                and r < len(text) and text[r] != text[r - p]):
            return True
    return False


def main():
    certified = uncertified = queries = predicates = 0
    for size in range(1, 10):
        for letters in product('ab', repeat=size):
            text = ''.join(letters)
            for r in range(size):
                for p in range(1, r // 2 + 1):
                    assert square_break(text, r, p) == run_boundary_oracle(text, r, p)
                    predicates += 1
            for j in range(size):
                for length in range(1, size - j + 1):
                    witness, _, starts = query(text, j, length)
                    queries += 1
                    if witness is None:
                        uncertified += 1
                    else:
                        certified += 1
                        assert starts == literal(text, j, length), (text, j, length)
    print(f'binary N<=9: predicates={predicates}, queries={queries}, '
          f'certified={certified}, uncertified={uncertified}, failures=0')
    a, b = 'a', 'ab'
    while len(b) < 53:
        a, b = b, b + a
    text = b[:53] + 'bba' + b[2:53]
    witness, anchors, starts = query(text, 56, 51)
    assert starts == [2]
    print(f'Fibonacci: N={len(text)}, query=(56,51), witness={witness}, '
          f'earlier anchors={anchors}, starts={starts}')
    for text, j, length in [('aaaaaa', 3, 3), ('abcabc', 3, 3),
                            ('aabaaba', 3, 3), ('aababa', 3, 3),
                            ('aabaabaab', 3, 6)]:
        result = query(text, j, length)
        print(f'boundary: T={text}, query={(j,length)}, witness={result[0]}, '
              f'output={result[2]}, actual={literal(text,j,length)}')
    # A certified query whose earlier copy overlaps it.
    assert query('aabaabaab', 3, 6)[2] == [0]


if __name__ == '__main__':
    main()
