"""Maximal, irredundant and tiling motifs (quorum 2, d = 0) from their definitions.

Definitions as in appcw-ms p. 244 (informal) and Pisanti-Crochemore-Grossi-Sagot,
MFCS 2003, HAL hal-00620116 (Definitions 2-5): a pattern is a word over A u {.}
starting and ending with a letter; L_x is its location list in s; '.' matches anything,
positions outside s match nothing. meet(S) keeps s[l+j] where all l in S agree (and are
in range) and '.' elsewhere, then trims; x is maximal iff x is the meet of L_x with
offset 0 (equivalence with Definition 2 is argued in LOG.md).
Run from anywhere: python3 -I tiling.py [maxbin] [maxtern] > tiling.out
"""
import itertools
import sys


def occ(s, x):
    n, m = len(s), len(x)
    return [p for p in range(n - m + 1) if all(c == '.' or c == s[p + j] for j, c in enumerate(x))]


def meet(s, S):
    """Trimmed meet of s aligned at the positions S, over every column (negative ones
    included) present in all aligned copies; returns (lead, pattern) or None, where lead is
    the column of the first letter relative to the positions in S (it may be negative)."""
    S = sorted(S)
    lo, hi = -S[0], len(s) - S[-1]   # columns j with 0 <= p + j < len(s) for all p in S
    cols = []
    for j in range(lo, hi):
        c = s[S[0] + j]
        cols.append(c if all(s[p + j] == c for p in S) else '.')
    raw = ''.join(cols)
    if not raw.strip('.'):
        return None
    lead = lo + len(raw) - len(raw.lstrip('.'))
    return lead, raw.strip('.')


def maximal_motifs(s):
    """All maximal motifs with quorum 2: DFS over position sets, pruning all-don't-care meets."""
    n = len(s)
    found = {}

    def dfs(S, start):
        if len(S) >= 2:
            r = meet(s, S)
            if r is None:
                return
            x = r[1]
            if x not in found:
                L = occ(s, x)
                r2 = meet(s, L)
                if r2 is not None and r2 == (0, x):
                    found[x] = L
        for p in range(start, n):
            dfs(S + [p], p + 1)

    for p in range(n):
        dfs([p], p + 1)
    return found


def merges(s):
    out = {}
    for k in range(1, len(s)):
        raw = ''.join(s[i] if s[i] == s[i + k] else '.' for i in range(len(s) - k))
        if raw.strip('.'):
            out[k] = raw.strip('.')
    return out


def covered(L, family):
    """Is L the union of the members of family (lists) that are subsets of L?"""
    Ls = set(L)
    got = set()
    for M in family:
        if set(M) <= Ls:
            got |= set(M)
    return got == Ls


def tiling_basis(s, mx):
    B = []
    for x, L in mx.items():
        fam = []
        for y, Ly in mx.items():
            if y == x:
                continue
            for d in range(-len(s), len(s)):
                fam.append([l + d for l in Ly])
        if not covered(L, fam):
            B.append(x)
    return sorted(B)


def irredundant_basis(s, mx):
    return sorted(x for x, L in mx.items() if not covered(L, [Ly for y, Ly in mx.items() if y != x]))


def smallest_period(s):
    return next(p for p in range(1, len(s) + 1) if all(s[i] == s[i + p] for i in range(len(s) - p)))


def offset_consequence(s, mx):
    """For maximal x, y and d with L_y + d subset of L_x: does x occur at d in y?"""
    bad = 0
    for x, L in mx.items():
        Ls = set(L)
        for y, Ly in mx.items():
            for d in range(-len(s), len(s)):
                if {l + d for l in Ly} <= Ls:
                    ok = d >= 0 and all(c == '.' or (0 <= d + j < len(y) and y[d + j] == c)
                                        for j, c in enumerate(x))
                    if not ok:
                        bad += 1
    return bad


def check(s):
    mx = maximal_motifs(s)
    B = tiling_basis(s, mx)
    I = irredundant_basis(s, mx)
    M = set(merges(s).values())
    n = len(s)
    res = {
        'merges_not_maximal': sorted(m for m in M if m not in mx),
        'basis_not_in_merges': sorted(b for b in B if b not in M),
        'size_ge_n': len(B) >= n,
        'occ_total_ge_2n': sum(len(mx[b]) for b in B) >= 2 * n,
        'basis_not_in_irredundant': sorted(set(B) - set(I)),
        'size_gt_period': len(B) > smallest_period(s),
    }
    return mx, B, I, res


def report_example():
    w = 'ATATACTATCAT'
    mx, B, I, res = check(w)
    print('p. 245 example, w =', w)
    print('  maximal motifs:', len(mx))
    print('  tiling basis:', [(b, mx[b]) for b in B])
    print('  irredundant basis:', I)
    for name, x in (('x1', 'ATA...TAT'), ('x2', 'ATAT..T'), ('x3', 'TATA..AT'), ('ATA...T', 'ATA...T')):
        print(f'  {name} = {x}: occurrences {occ(w, x)}; maximal {x in mx}')
    print('  printed generation: meet of x1 and x2 aligned at 0 =',
          ''.join(a if a == b else '.' for a, b in zip('ATA...TAT', 'ATAT..T' + '..')).strip('.'))
    print('  checks:', res)
    # search nearby words for one whose basis is exactly the printed one
    target = sorted(['ATA...TAT', 'ATAT..T', 'TATA..AT'])
    alpha = 'ACGT'
    cands = set()
    for i in range(len(w)):
        for a in alpha:
            cands.add(w[:i] + a + w[i + 1:])          # substitution
            cands.add(w[:i] + a + w[i:])              # insertion
        cands.add(w[:i] + w[i + 1:])                  # deletion
    for i in range(len(w) + 1):
        for a in alpha:
            cands.add(w[:i] + a + w[i:])
    hits = []
    for v in sorted(cands):
        if all(len(occ(v, x)) >= 2 for x in target):
            mxv = maximal_motifs(v)
            if tiling_basis(v, mxv) == target:
                hits.append(v)
    print('  one-edit neighbours (alphabet ACGT) in which all three printed motifs repeat and form the basis:', hits)
    near = [v for v in sorted(cands) if all(len(occ(v, x)) >= 2 for x in target)]
    print('  one-edit neighbours in which all three printed motifs repeat:', near)


def sweep(alpha, N):
    tot = {'words': 0}
    first = {}
    for n in range(1, N + 1):
        for t in itertools.product(alpha, repeat=n):
            s = ''.join(t)
            mx, B, I, res = check(s)
            tot['words'] += 1
            for k, v in res.items():
                if v:
                    tot[k] = tot.get(k, 0) + 1
                    first.setdefault(k, (s, v))
            # reversal symmetry
            Br = tiling_basis(s[::-1], maximal_motifs(s[::-1]))
            if sorted(b[::-1] for b in B) != Br:
                tot['reversal_asymmetric'] = tot.get('reversal_asymmetric', 0) + 1
                first.setdefault('reversal_asymmetric', (s, B, Br))
            if n == N:
                tot['max_size_at_N'] = max(tot.get('max_size_at_N', 0), len(B))
                tot['max_occ_at_N'] = max(tot.get('max_occ_at_N', 0), sum(len(mx[b]) for b in B))
                tot['max_maximal_at_N'] = max(tot.get('max_maximal_at_N', 0), len(mx))
    print(f'alphabet {alpha}, all lengths 1..{N}:', tot)
    for k, v in first.items():
        print('  first', k, v)


def self_test():
    """The worked examples of the cited paper (hal-00620116 pp. 3-6), as a check of this code."""
    s = 'FABCXFADCYZEADCEADC'
    mx = maximal_motifs(s)
    print('self-test FABCXFADCYZEADCEADC: basis', tiling_basis(s, mx), '(paper: ADC, EADC, FA.C);',
          'L(A.C) =', mx.get('A.C'), '(paper {1,6,12,16}); A.C irredundant:', 'A.C' in irredundant_basis(s, mx),
          '(paper: yes); merges 4,5,6,10,11,15 =', [merges(s).get(k) for k in (4, 5, 6, 10, 11, 15)])
    s = 'ATATATATA'
    mx = maximal_motifs(s)
    print('self-test ATATATATA: basis', tiling_basis(s, mx), '(paper: ATATATA); irredundant',
          irredundant_basis(s, mx), '(paper: A, ATA, ATATA, ATATATA)')
    s = 'COMMITTEE'
    mx = maximal_motifs(s)
    print('self-test COMMITTEE: M..T.E maximal', 'M..T.E' in mx, '(paper: yes); M....E maximal', 'M....E' in mx,
          '; T.E maximal', 'T.E' in mx, '(paper: neither); L(T.E) =', occ(s, 'T.E'), '(paper {5,6})')


def printed_basis_search(alpha, n):
    """All words of length n over alpha whose tiling basis is exactly the printed x1, x2, x3."""
    target = sorted(['ATA...TAT', 'ATAT..T', 'TATA..AT'])
    hits = []
    for t in itertools.product(alpha, repeat=n):
        v = ''.join(t)
        if all(len(occ(v, x)) >= 2 for x in target):
            if tiling_basis(v, maximal_motifs(v)) == target:
                hits.append(v)
    print(f'words over {alpha} of length {n} with basis exactly x1, x2, x3:', len(hits), hits[:10])


if __name__ == '__main__':
    nb = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    nt = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    self_test()
    report_example()
    for n in (12, 13):
        printed_basis_search('ACT', n)
    # offset consequence of Definition 4 (x occurs at d in y), small exhaustive range
    bad = sum(offset_consequence(''.join(t), maximal_motifs(''.join(t)))
              for n in range(1, 10) for t in itertools.product('ab', repeat=n))
    print('offset consequence violations, {a,b} lengths 1..9:', bad)
    sweep('ab', nb)
    sweep('abc', nt)
