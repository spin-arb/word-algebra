"""The derivation tower in the proof of Theorem 4.4.4 (acow-ms pp. 128-130),
run on a finite prefix.  Letters at every level are represented by their
full decoded word over A; by Lemma 4.4.2 (iterated) the level order equals
the lexicographic order of these decodings, so min() on strings is b_i.

Level i -> i+1: b = min letter; parse x_i from its first b into blocks
b^+ (letters != b)^+, dropping the unfinished last block; each block is a
letter of level i+1 (its decoding is the concatenation).  Then
w_{n-i+1} = decoding of b_i, for i = 1..n.
"""
from sesq import is_lyndon, is_nseq, is_ndivision


def tower(x, n):
    level = list(x)
    bs, sizes = [], []
    for i in range(1, n + 1):
        b = min(level)
        bs.append(b)
        sizes.append((len(level), len(set(level))))
        if i == n:
            break
        start = level.index(b)
        blocks, j, L = [], start, len(level)
        while j < L:
            k = j
            while k < L and level[k] == b:
                k += 1
            m = k
            while m < L and level[m] != b:
                m += 1
            if m == L or k == j or m == k:   # unfinished block at the end
                break
            blocks.append("".join(level[j:m]))
            j = m
        if len(set(blocks)) < 2 and i < n - 1:
            return None, bs, sizes  # collapsed: prefix too short or periodic
        level = blocks
        if not level:
            return None, bs, sizes
    ws = tuple(reversed(bs))       # w_1 = b_n, ..., w_n = b_1
    return ws, bs, sizes


def check(ws, x):
    n = len(ws)
    s = "".join(ws)
    return {
        "n_sequence": is_nseq(ws),
        "lyndon": all(map(is_lyndon, ws)),
        "decreasing": all(ws[i] > ws[i + 1] for i in range(n - 1)),
        "n_division": is_ndivision(ws) if n <= 7 else "skipped(n>7)",
        "factor_of_prefix": s in x,
        "len_s": len(s),
        "first_pos": x.find(s),
    }


def morphic(rules, seed, L):
    w = seed
    while len(w) < L:
        w = "".join(rules[c] for c in w)
    return w[:L]


if __name__ == "__main__":
    L = 400000
    fib = morphic({"a": "ab", "b": "a"}, "a", L)
    tm = morphic({"a": "ab", "b": "ba"}, "a", L)
    trib = morphic({"a": "ab", "b": "ac", "c": "a"}, "a", L)
    vtm = morphic({"a": "abc", "b": "ac", "c": "b"}, "a", L)  # square-free
    swap = str.maketrans("ab", "ba")
    words = {"fibonacci(a<b)": fib, "fibonacci(b<a)": fib.translate(swap),
             "thue-morse(a<b)": tm, "tribonacci(a<b<c)": trib,
             "vtm-squarefree(a<b<c)": vtm,
             "vtm-squarefree(c<b<a)": vtm.translate(str.maketrans("abc", "cba"))}
    for name, x in words.items():
        for n in range(2, 9):
            ws, bs, sizes = tower(x, n)
            if ws is None:
                print(f"{name} n={n}: tower collapsed (sizes {sizes})")
                break
            c = check(ws, x)
            short = ws if c["len_s"] <= 60 else f"lens={[len(w) for w in ws]}"
            print(f"{name} n={n}: {short} {c} alphabet_sizes={[s[1] for s in sizes]}")
    # a periodic word: the tower must collapse
    ws, bs, sizes = tower("aab" * 1000, 3)
    print("periodic (aab)^1000 n=3:", "collapsed" if ws is None else ws, sizes)
