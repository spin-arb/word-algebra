"""R2/R3: exact avoidance thresholds by exhaustive DFS.

usage: thresholds.py MODE k n [p] [node_budget]
 MODE = star | plus   : factor of degree >= n (gaps A* / A+)          (R2)
 MODE = dv | shirshov : p-power, or condition (ii) of Thm 4.4.5 / an
                        n-divided factor                                (R3)
Prints: max avoiding length L (threshold = L+1), one witness, node count,
and whether the search completed.  Words are in first-occurrence normal
form over letters 'a' < 'b' < ... (renaming does NOT preserve the order
needed in dv/shirshov, so those modes enumerate all words).
"""
import sys
sys.setrecursionlimit(100000)
from sesq import degree, has_power, is_lyndon, is_ndivision, compositions

mode, k, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
p = int(sys.argv[4]) if mode in ("dv", "shirshov") else None
budget = int(sys.argv[5] if mode in ("dv", "shirshov") and len(sys.argv) > 5
             else sys.argv[4] if mode in ("star", "plus") and len(sys.argv) > 4
             else 10**9)
A = "abcdefghij"[:k]


def dv_suffix(w, n):
    """Is some suffix s of w = w_1..w_n, an n-sequence of Lyndon words,
    strictly decreasing?  Returns the factorisation or None."""
    L = len(w)
    # build from the right: w_n is a Lyndon suffix; then w_{i} ends where
    # w_{i+1} starts, begins with w_{i+1}...w_n, is Lyndon and > w_{i+1}.
    def ext(start, blocks):
        if len(blocks) == n:
            return tuple(blocks)
        tail = w[start:start + sum(map(len, blocks))]  # w_{i+1}..w_n
        nxt = blocks[0]
        for s in range(start - len(tail), -1, -1):
            b = w[s:start]
            if b.startswith(tail) and b > nxt and is_lyndon(b):
                r = ext(s, [b] + blocks)
                if r:
                    return r
        return None
    for s in range(L - 1, -1, -1):
        b = w[s:]
        if is_lyndon(b):
            r = ext(s, [b])
            if r:
                return r
    return None


def ndiv_suffix(w, n):
    L = len(w)
    for s in range(L - n, -1, -1):
        for c in compositions(w[s:], n):
            if is_ndivision(c):
                return c
    return None


def bad_after(w):
    """Does w (whose proper prefix avoids) have a bad suffix?"""
    if mode in ("star", "plus"):
        strict = mode == "plus"
        return any(degree(w[i:], strict) >= n for i in range(len(w)))
    if has_power(w, p):
        return True
    if mode == "dv":
        r = dv_suffix(w, n)
        if r:
            assert is_ndivision(r), r  # R3 re-check
            return True
        return False
    return ndiv_suffix(w, n) is not None


best, wit, nodes, complete = 0, "", 0, True
import signal
def _cut(*_):
    print(f"mode={mode} k={k} n={n} p={p} max_avoiding_length={best} "
          f"threshold=>={best + 1} nodes={nodes} complete=False (SIGTERM)")
    print("witness", wit)
    sys.exit(0)
signal.signal(signal.SIGTERM, _cut)
stack = [""]
while stack:
    w = stack.pop()
    nodes += 1
    if nodes > budget:
        complete = False
        break
    if len(w) > best:
        best, wit = len(w), w
    if mode in ("star", "plus"):
        used = len(set(w))
        letters = A[:min(k, used + 1)]
    else:
        letters = A
    for c in letters:
        v = w + c
        if not bad_after(v):
            stack.append(v)

print(f"mode={mode} k={k} n={n} p={p} max_avoiding_length={best} "
      f"threshold={best + 1 if complete else '>=' + str(best + 1)} "
      f"nodes={nodes} complete={complete}")
print("witness", wit)
