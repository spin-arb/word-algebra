"""Satellite's train tests (appcw-ms pp. 245-247) against the (P1)-(P3) definitions.

A wagon of x in w is a factor w[i..j-1] (as a pair (i, j)) with edit distance <= d to x.
Train (prefix model): wagons u_1..u_p ordered by start, p >= q,
  (P2) left(u_{t+1}) - left(u_t) in [pmin, pmax].
Consensus model: additionally (P3) left(u_{t+1}) = right(u_t), right = end (exclusive),
  read as on p. 247 (gap edge j -> i iff i = j).
Checks:
 A. the wagon DAG test (p. 247): a wagon lies in a train iff it lies on a path with >= q
    wagons in the DAG u -> v when left(v) - left(u) in [pmin, pmax];
 B. the bipartite graph G_x test (p. 247): x is a consensus model iff some node lies on an
    alternating wagon/gap path; two readings of 'a path of length 2q' are tested:
    (V) at least 2q vertices (q wagons); (E) at least 2q edges;
    G_x as described does not test (P2); we compare with brute force with and without (P2).
Run: python3 -I satellite.py > satellite.out
"""
from itertools import product
from functools import lru_cache


def edit(u, v):
    m, n = len(u), len(v)
    D = list(range(n + 1))
    for i in range(1, m + 1):
        prev, D[0] = D[0], i
        for j in range(1, n + 1):
            cur = D[j]
            D[j] = min(D[j] + 1, D[j - 1] + 1, prev + (u[i - 1] != v[j - 1]))
            prev = cur
    return D[n]


def wagons(w, x, d):
    n = len(w)
    return [(i, j) for i in range(n) for j in range(i + 1, n + 1)
            if abs((j - i) - len(x)) <= d and edit(w[i:j], x) <= d]


def brute_trains(W, q, pmin, pmax, consensus, use_p2=True):
    """Set of wagons lying in some train (exhaustive DFS over chains)."""
    Ws = sorted(W)
    best_fwd = {}

    def ok(u, v):
        if v[0] <= u[0]:
            return False
        if use_p2 and not (pmin <= v[0] - u[0] <= pmax):
            return False
        if consensus and v[0] != u[1]:
            return False
        return True

    # longest chain ending at / starting from each wagon (DAG, by start position)
    @lru_cache(None)
    def fwd(u):
        return 1 + max([fwd(v) for v in Ws if ok(u, v)], default=0)

    @lru_cache(None)
    def bwd(v):
        return 1 + max([bwd(u) for u in Ws if ok(u, v)], default=0)

    return {u for u in Ws if fwd(u) + bwd(u) - 1 >= q}


def dag_test(W, q, pmin, pmax):
    """p. 247: DAG on wagons, edge u -> v iff left(v) - left(u) in [pmin, pmax]; path with >= q vertices."""
    Ws = sorted(W)
    succ = {u: [v for v in Ws if pmin <= v[0] - u[0] <= pmax] for u in Ws}
    pred = {v: [u for u in Ws if v in succ[u]] for v in Ws}
    f, b = {}, {}
    for u in sorted(Ws, reverse=True):
        f[u] = 1 + max([f[v] for v in succ[u]], default=0)
    for v in Ws:
        b[v] = 1 + max([b[u] for u in pred[v]], default=0)
    return {u for u in Ws if f[u] + b[u] - 1 >= q}


def gx_test(W, q, reading):
    """p. 247: bipartite G_x; L = left ends, R = right ends; wagon edges i -> j, gap edges j -> i iff i = j.
    Returns True iff some node lies on a path of the required length."""
    L = {i for i, _ in W}
    # nodes ('L', i) and ('R', j)
    succ = {}
    for i, j in W:
        succ.setdefault(("L", i), []).append(("R", j))
    for _, j in W:
        if j in L:
            succ.setdefault(("R", j), []).append(("L", j))
    nodes = set(succ) | {v for vs in succ.values() for v in vs}

    @lru_cache(None)
    def longest_from(v):  # vertices on the longest path starting at v (graph is acyclic: positions increase)
        return 1 + max([longest_from(u) for u in succ.get(v, [])], default=0)

    need_vertices = 2 * q if reading == "V" else 2 * q + 1
    return any(longest_from(v) >= need_vertices for v in nodes)


def main():
    cases = 0
    dag_bad = 0
    gx = {("V", True): 0, ("V", False): 0, ("E", True): 0, ("E", False): 0}
    first = {}
    for n in range(1, 10):
        for w in map("".join, product("ab", repeat=n)):
            for k in (1, 2, 3):
                for x in map("".join, product("ab", repeat=k)):
                    for d in (0, 1):
                        W = wagons(w, x, d)
                        for q in (2, 3):
                            for pmin, pmax in ((1, 2), (2, 3), (k, k), (1, 4)):
                                cases += 1
                                if dag_test(W, q, pmin, pmax) != brute_trains(W, q, pmin, pmax, consensus=False):
                                    dag_bad += 1
                                if not (pmin <= k <= pmax):
                                    continue  # source applies the consensus test only when |x| in [pmin, pmax]
                                truth_p2 = bool(brute_trains(W, q, pmin, pmax, consensus=True))
                                truth_nop2 = bool(brute_trains(W, q, pmin, pmax, consensus=True, use_p2=False))
                                for reading in ("V", "E"):
                                    got = gx_test(W, q, reading)
                                    for usep2, truth in ((True, truth_p2), (False, truth_nop2)):
                                        if got != truth:
                                            gx[(reading, usep2)] += 1
                                            key = (reading, usep2)
                                            if key not in first or len(w) < len(first[key][0]):
                                                first[key] = (w, x, d, q, (pmin, pmax), "G_x says", got, "definition says", truth)
    print("instances (w over {a,b}, |w| <= 9; |x| <= 3; d <= 1; q in {2,3}; 4 period windows):", cases)
    print("A. wagon-DAG test vs brute-force trains (P1, P2): disagreements", dag_bad)
    print("B. G_x consensus test vs brute force (only instances with |x| in [pmin, pmax]):")
    for (reading, usep2), c in gx.items():
        lab = "(P1)+(P2)+(P3)" if usep2 else "(P1)+(P3), (P2) dropped"
        rd = ">= 2q vertices (q wagons)" if reading == "V" else ">= 2q edges"
        print(f"  reading {rd}; definition {lab}: disagreements {c}; shortest {first.get((reading, usep2))}")


if __name__ == "__main__":
    main()
