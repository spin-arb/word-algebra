"""Q13 follow-up (not a changed rule): the Fibonacci recurrence function against the closed form
R(n) = n + G_{i+2} - 1 for G_i <= n < G_{i+1} (G = 1, 2, 3, 5, 8, ...), read off the data of infinite.out;
all n <= 300 and every n in {G_i - 1, G_i, G_i + 1} up to 987, on a prefix of length 300000;
then the exact test R(n) < (2 + phi) n for the same n."""
import sys
sys.path.insert(0, '.')
from infinite import fib_word, recurrence, ge_2_plus_phi
s = fib_word(300000)
G = [1, 2]
while G[-1] < 5000:
    G.append(G[-1] + G[-2])
def closed(n):
    i = max(i for i in range(len(G)) if G[i] <= n)
    return n + G[i + 2] - 1
ns = sorted(set(range(1, 301)) | {g + d for g in G if g <= 987 for d in (-1, 0, 1) if g + d >= 1})
bad, hit = [], []
for n in ns:
    R = recurrence(s, n)
    if R != closed(n):
        bad.append((n, R, closed(n)))
    if ge_2_plus_phi(R, n):
        hit.append(n)
best = max(ns, key=lambda n: closed(n) / n if n >= 20 else 0)
print(f'n checked={len(ns)} (max {max(ns)}); closed-form mismatches={bad[:5]}; n with R(n)/n >= 2+phi: {hit}')
print('R(G_i)/G_i for G_i in 21..987:', [(g, round(closed(g) / g, 6)) for g in G if 21 <= g <= 987])
