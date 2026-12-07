"""Theorem 2.8.1 (appcw-ms p. 148): LengthsOfFactors over A(x) computes
l_i = max{|u| : u in Fact(x) and u a suffix of y[0..i]}.  Checked against brute
force; moves counted under the reading in LOG.md (edge moves at lines 4 and 8
plus suffix-link moves at lines 5-6)."""
from itertools import product
from idx import sa_online, factors

def lengths(x, y):
    A = sa_online(x); nxt, link, L = A["nxt"], A["link"], A["len"]
    l, p, out, moves = 0, 0, [], 0
    for c in y:
        if c in nxt[p]:
            l, p = l + 1, nxt[p][c]; moves += 1
        else:
            p = link[p]; moves += 1
            while p != -1 and c not in nxt[p]:
                p = link[p]; moves += 1
            if p != -1:
                l, p = L[p] + 1, nxt[p][c]; moves += 1
            else:
                l, p = 0, 0
        out.append(l)
    return out, moves

def brute(x, y):
    F = factors(x)
    return [max(j for j in range(i + 2) if y[i + 1 - j:i + 1] in F) for i in range(len(y))]

fig_y = "aaabbbabbaabbabbb"
got, mv = lengths("aabbabb", fig_y)
want = [1,2,2,3,4,2,3,4,5,4,2,3,4,5,6,7,2]
print("Fig 2.23 l_i reproduced:", got == want, "moves", mv, "< 2|y| =", 2 * len(fig_y), mv < 2 * len(fig_y))
bad = maxratio = 0; cases = 0
for m in range(0, 7):
    for x in product("ab", repeat=m):
        x = "".join(x)
        for n in range(1, 11):
            for y in product("ab", repeat=n):
                y = "".join(y); cases += 1
                o, mv = lengths(x, y)
                if o != brute(x, y): bad += 1
                if mv >= 2 * n: bad += 1; print("moves", x, y, mv)
                maxratio = max(maxratio, mv / n)
print(f"binary |x|<=6, |y|<=10: cases={cases} failures={bad} max moves/|y|={maxratio:.3f}")
