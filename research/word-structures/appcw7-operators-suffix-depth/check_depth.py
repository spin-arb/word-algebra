"""H9: the constant term of (7.6.3), the variance (7.6.4) and the unbiased variance (Theorem 7.6.2, p. 385).

(a) E and Var of the trie depth D^T_n from the exact law of Lemma 7.6.3 (double precision, log1p).
(b) Monte Carlo of the typical suffix-trie depth D_n: D_n(i) = max lcp of suffix i with its
    suffix-array neighbours (largest k with X_i..X_{i+k-1} occurring at least twice).
"""
import math
import numpy as np

GAMMA = 0.5772156649015329


def trie_depth_moments(p, n, kmax=600):
    q = 1 - p
    m1 = m2 = 0.0
    for k in range(1, kmax + 1):
        j = np.arange(k + 1)
        logc = np.array([math.lgamma(k + 1) - math.lgamma(x + 1) - math.lgamma(k - x + 1) for x in j])
        logP = j * math.log(p) + (k - j) * math.log(q)
        a = np.exp(logc + logP + (n - 1) * np.log1p(-np.exp(logP))).sum()  # P(D < k)
        tail = 1.0 - a  # P(D >= k)
        m1 += tail
        m2 += (2 * k - 1) * tail
        if tail < 1e-18 and k > 10:
            break
    return m1, m2 - m1 * m1


def consts(p):
    q = 1 - p
    h = -(p * math.log(p) + q * math.log(q))
    h2 = p * math.log(p) ** 2 + q * math.log(q) ** 2
    return h, h2


def suffix_depths(x):
    """Typical-depth sample: for each i, max lcp with SA neighbours.  Prefix doubling + Kasai."""
    n = len(x)
    rank = x.astype(np.int64)
    k = 1
    sa = None
    while True:
        r2 = np.full(n, -1, dtype=np.int64)
        r2[: n - k] = rank[k:]
        sa = np.lexsort((r2, rank))
        key = rank[sa] * (n + 2) + (r2[sa] + 1)
        newr = np.empty(n, dtype=np.int64)
        newr[sa] = np.concatenate(([0], np.cumsum(key[1:] != key[:-1])))
        rank = newr
        if rank.max() == n - 1:
            break
        k *= 2
    # Kasai
    inv = np.empty(n, dtype=np.int64)
    inv[sa] = np.arange(n)
    xs = x.tolist()
    sal = sa.tolist()
    invl = inv.tolist()
    lcp = [0] * n  # lcp[r] = lcp(sa[r-1], sa[r])
    h = 0
    for i in range(n):
        r = invl[i]
        if r > 0:
            j = sal[r - 1]
            while i + h < n and j + h < n and xs[i + h] == xs[j + h]:
                h += 1
            lcp[r] = h
            if h > 0:
                h -= 1
        else:
            h = 0
    lcp = np.array(lcp + [0])
    depth_by_rank = np.maximum(lcp[:n], lcp[1:n + 1])
    return depth_by_rank


if __name__ == "__main__":
    for p in (1 / 3, 1 / 2):
        h, h2 = consts(p)
        print(f"# p_a = {p:.6f}: h = {h:.10f}, h2 = {h2:.10f}")
        printed_c = GAMMA / h + h2 / h ** 2
        alt_c = GAMMA / h + h2 / (2 * h * h)
        print(f"printed constant gamma/h + h2/h^2 = {printed_c:.6f}; alternative gamma/h + h2/(2h^2) = {alt_c:.6f}")
        prev = None
        for e in range(3, 8):
            n = 10 ** e
            m, v = trie_depth_moments(p, n)
            c = m - math.log(n) / h
            line = f"  n=1e{e}: E(D^T) = {m:.8f}; E - ln(n)/h = {c:.8f}; Var = {v:.8f}"
            if p != 0.5:
                if prev is not None:
                    line += f"; Var slope per ln n = {(v - prev) / math.log(10):.6f} (printed (h2-h^2)/h^3 = {(h2 - h * h) / h ** 3:.6f})"
            else:
                line += f" (printed unbiased limit pi^2/(6 ln^2 2) + 1/12 = {math.pi ** 2 / (6 * math.log(2) ** 2) + 1 / 12:.6f}, plus oscillation)"
            prev = v
            print(line)
    print()
    print("# (b) Monte Carlo suffix-trie typical depth, p_a = 1/3, n = 100000, 20 texts (seed 20261208)")
    rng = np.random.default_rng(20261208)
    p = 1 / 3
    h, h2 = consts(p)
    n = 100000
    vals = []
    for t in range(20):
        x = (rng.random(n) < p).astype(np.int64)
        d = suffix_depths(x)
        vals.append(d.mean())
    vals = np.array(vals)
    est = vals.mean() - math.log(n) / h
    se = vals.std(ddof=1) / math.sqrt(len(vals))
    print(f"mean E(D_n) - ln(n)/h = {est:.4f} +- {se:.4f} (s.e.); printed {GAMMA / h + h2 / h ** 2:.4f}, alternative {GAMMA / h + h2 / (2 * h * h):.4f}")
    print(f"distance in s.e.: printed {abs(est - (GAMMA / h + h2 / h ** 2)) / se:.1f}, alternative {abs(est - (GAMMA / h + h2 / (2 * h * h))) / se:.1f}")
    m, v = trie_depth_moments(p, n)
    print(f"trie (D^T) at the same n: E - ln(n)/h = {m - math.log(n) / h:.4f}")
