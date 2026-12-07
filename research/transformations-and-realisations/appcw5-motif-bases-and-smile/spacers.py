"""Network expressions with constrained spacers (appcw-ms p. 241) and Smile's pruning (pp. 242-243).

X = X1 [min1,max1] X2 ... with each Xi a word of length k (star-model candidates over A),
Hamming distance <= d for each part. An occurrence is a tuple of starts (i1, ..., ip) with
i_{t+1} - (i_t + k) in [min_t, max_t] and every part within distance d.

Brute force enumerates every candidate tuple (X1, ..., Xp) and every occurrence tuple.
Smile (first version, p. 242) is implemented on positions: keep X1 meeting the quorum, restrict
the search for X2 to starts min..max after the end of an occurrence of X1, keep X2 meeting the
quorum there, and so on, carrying only chains (an X3 start must follow an X2 start that itself
followed an X1 occurrence).

Quorum readings (the source fixes none for a single word):
  Q-start  distinct first positions i1 of whole occurrences
  Q-tuple  distinct occurrence tuples
  Q-last   distinct starts of the last part (what a Speller call on the restricted space counts)
  Q-prefix for every t, the prefix X1..Xt has >= q distinct starts of its last part
  Q-word   number of input words containing an occurrence (the multi-word problem, p. 230)
Run: python3 -I spacers.py > spacers.out
"""
import itertools
import sys


def ham_le(w, i, x, d):
    if i < 0 or i + len(x) > len(w):
        return False
    return sum(a != b for a, b in zip(w[i:i + len(x)], x)) <= d


def occs(w, X, gaps, d):
    """All occurrence tuples of X = X1 gaps[0] X2 ... in w."""
    k = len(X[0])
    out = []

    def go(t, prefix):
        if t == len(X):
            out.append(tuple(prefix))
            return
        if t == 0:
            starts = range(len(w) - k + 1)
        else:
            e = prefix[-1] + k
            starts = range(e + gaps[t - 1][0], e + gaps[t - 1][1] + 1)
        for i in starts:
            if ham_le(w, i, X[t], d):
                go(t + 1, prefix + [i])
    go(0, [])
    return out


def count(occl, reading):
    if reading == 'Q-start':
        return len({o[0] for o in occl})
    if reading == 'Q-tuple':
        return len(set(occl))
    if reading == 'Q-last':
        return len({o[-1] for o in occl})
    raise ValueError(reading)


def prefix_ok(w, X, gaps, d, q):
    """Q-prefix: for every t, the prefix X1..Xt has occurrences ending at >= q distinct starts."""
    return all(count(occs(w, X[:t], gaps[:t - 1], d), 'Q-last') >= q for t in range(1, len(X) + 1))


def brute(w, k, d, gaps, q, reading, alpha):
    cands = [''.join(t) for t in itertools.product(alpha, repeat=k)]
    sol = set()
    for X in itertools.product(cands, repeat=len(gaps) + 1):
        if reading == 'Q-prefix':
            if prefix_ok(w, X, gaps, d, q):
                sol.add(X)
        elif count(occs(w, X, gaps, d), reading) >= q:
            sol.add(X)
    return sol


def smile(w, k, d, gaps, q, alpha):
    """Smile on positions, counting at each stage the distinct starts of the newest part."""
    cands = [''.join(t) for t in itertools.product(alpha, repeat=k)]
    sol = set()

    def extend(prefix, chains):
        # chains: set of tuples of starts realised so far
        t = len(prefix)
        if t == len(gaps) + 1:
            sol.add(tuple(prefix))
            return
        for x in cands:
            new = set()
            for c in chains:
                if t == 0:
                    rng = range(len(w) - k + 1)
                else:
                    e = c[-1] + k
                    rng = range(e + gaps[t - 1][0], e + gaps[t - 1][1] + 1)
                for i in rng:
                    if ham_le(w, i, x, d):
                        new.add(c + (i,))
            if len({c[-1] for c in new}) >= q:
                extend(prefix + [x], new)
    extend([], {()})
    return sol


def multi_brute(ws, k, d, gaps, q, alpha):
    cands = [''.join(t) for t in itertools.product(alpha, repeat=k)]
    return {X for X in itertools.product(cands, repeat=len(gaps) + 1)
            if sum(1 for w in ws if occs(w, X, gaps, d)) >= q}


def multi_smile(ws, k, d, gaps, q, alpha):
    cands = [''.join(t) for t in itertools.product(alpha, repeat=k)]
    sol = set()

    def extend(prefix, chains):  # chains: per word, set of start tuples
        t = len(prefix)
        if t == len(gaps) + 1:
            sol.add(tuple(prefix))
            return
        for x in cands:
            new = []
            for w, cs in zip(ws, chains):
                nw = set()
                for c in cs:
                    rng = range(len(w) - k + 1) if t == 0 else range(
                        c[-1] + k + gaps[t - 1][0], c[-1] + k + gaps[t - 1][1] + 1)
                    for i in rng:
                        if ham_le(w, i, x, d):
                            nw.add(c + (i,))
                new.append(nw)
            if sum(1 for nw in new if nw) >= q:
                extend(prefix + [x], new)
    extend([], [{()} for _ in ws])
    return sol


def main(N1, Nm):
    alpha = 'ab'
    gapsets = [((a, b),) for a in range(4) for b in range(a, 4)]
    stats = {}
    first = {}
    inst = 0
    for n in range(1, N1 + 1):
        for t in itertools.product(alpha, repeat=n):
            w = ''.join(t)
            for k in (1, 2):
                for d in (0, 1):
                    if d >= k:
                        continue
                    for gaps in gapsets:
                        if 2 * k + gaps[0][0] > n:
                            continue
                        for q in (1, 2, 3):
                            inst += 1
                            S = smile(w, k, d, gaps, q, alpha)
                            for r in ('Q-start', 'Q-tuple', 'Q-last', 'Q-prefix'):
                                B = brute(w, k, d, gaps, q, r, alpha)
                                miss, extra = B - S, S - B
                                if miss:
                                    stats[(r, 'Smile misses')] = stats.get((r, 'Smile misses'), 0) + 1
                                    first.setdefault((r, 'Smile misses'), (w, k, d, gaps, q, sorted(miss)[:2]))
                                if extra:
                                    stats[(r, 'Smile extra')] = stats.get((r, 'Smile extra'), 0) + 1
                                    first.setdefault((r, 'Smile extra'), (w, k, d, gaps, q, sorted(extra)[:2]))
    print(f'single word, p = 2: all words over {{a,b}} of length <= {N1}, k in 1,2, d < k, gaps within [0,3], q in 1..3: {inst} instances')
    for r in ('Q-start', 'Q-tuple', 'Q-last', 'Q-prefix'):
        print(f'  {r}: Smile misses a brute-force solution on {stats.get((r, "Smile misses"), 0)} instances; '
              f'reports a non-solution on {stats.get((r, "Smile extra"), 0)}')
    for key in sorted(first, key=lambda z: (len(first[z][0]), first[z][0], str(z))):
        pass
    for key, v in sorted(first.items()):
        print('  first', key, v)

    # multi-word: Q-word reading, p = 2 and p = 3
    inst = bad = 0
    firstbad = None
    words = [''.join(t) for n in range(1, Nm + 1) for t in itertools.product(alpha, repeat=n)]
    for ws in itertools.combinations(words, 2):
        for k, d in ((1, 0), (2, 0), (2, 1)):
            for gaps in [((0, 1),), ((1, 2),), ((0, 1), (0, 1)), ((1, 1), (0, 2))]:
                for q in (1, 2):
                    inst += 1
                    if multi_brute(ws, k, d, gaps, q, alpha) != multi_smile(ws, k, d, gaps, q, alpha):
                        bad += 1
                        firstbad = firstbad or (ws, k, d, gaps, q)
    print(f'multi-word, Q-word reading, p = 2 and 3: all pairs of distinct words over {{a,b}} of length <= {Nm}: '
          f'{inst} instances, {bad} disagreements; first {firstbad}')

    # p = 3 single word under Q-last and Q-start
    inst = 0
    dis = {}
    for n in range(1, 9):
        for t in itertools.product(alpha, repeat=n):
            w = ''.join(t)
            for gaps in [((0, 1), (0, 1)), ((0, 2), (1, 1))]:
                for q in (1, 2):
                    inst += 1
                    S = smile(w, 1, 0, gaps, q, alpha)
                    for r in ('Q-start', 'Q-last', 'Q-prefix'):
                        if brute(w, 1, 0, gaps, q, r, alpha) != S:
                            dis[r] = dis.get(r, 0) + 1
    print(f'single word, p = 3, k = 1, d = 0, all words over {{a,b}} of length <= 8: {inst} instances; disagreements {dis}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10, int(sys.argv[2]) if len(sys.argv) > 2 else 5)
