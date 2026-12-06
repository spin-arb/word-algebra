"""Exploratory (not frozen): how often the forced core of R1 is itself a basis,
i.e. how often a normalised word has a unique inclusion-minimal observation basis."""
from independent_check import normalised, history, periods, flip

for n in range(2, 13):
    W = normalised(n)
    H = {w: history(w) for w in W}
    L = range(2, n + 1)
    unique = 0
    sizes = {}
    for w in W:
        core = [k for k in L if all(H[w][i] == periods(flip(w, k), i) for i in L if i != k)]
        sizes[len(core)] = sizes.get(len(core), 0) + 1
        if [v for v in W if all(H[v][i] == H[w][i] for i in core)] == [w]:
            unique += 1
    print(f"n={n}: words={len(W)} unique-minimal-basis={unique} core-size-distribution={dict(sorted(sizes.items()))}")
