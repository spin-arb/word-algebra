"""H7: the position-tree remark of p. 107 on a^k b^k a^k b^k, under the
reading of the drawn-on record (eps plus every factor whose longest proper
prefix occurs at least twice)."""
from collections import Counter


def position_tree_nodes(y):
    n = len(y)
    occ = Counter(y[i:j] for i in range(n) for j in range(i + 1, n + 1))
    return 1 + sum(1 for u in occ if occ[u[:-1]] >= 2 or len(u) == 1)


for k in range(1, 13):
    y = 'a' * k + 'b' * k + 'a' * k + 'b' * k
    m = position_tree_nodes(y)
    print('k=%d n=%d nodes=%d k^2=%d more_than_k2=%s' % (k, len(y), m, k * k, m > k * k))
