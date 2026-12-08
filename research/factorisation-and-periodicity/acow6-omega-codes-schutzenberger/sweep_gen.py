"""Shared enumerator: every CARD-set of distinct nonempty words over A with total length <= MAXT."""
from codes import all_words

def gen_sets(A, CARD, MAXT):
    W = sorted(all_words(A, MAXT - (CARD - 1)), key=len)
    def rec(start, chosen, lg):
        if len(chosen) == CARD:
            yield list(chosen)
            return
        for i in range(start, len(W)):
            w = W[i]
            if lg + len(w) * (CARD - len(chosen)) > MAXT:
                break
            yield from rec(i + 1, chosen + [w], lg + len(w))
    yield from rec(0, [], 0)
