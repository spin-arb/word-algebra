"""W3: forced s-phrases of shifts T^k c of characteristic Sturmian words (Conjecture 6 evidence).
Run: python3 w3.py /path/to/sam > w3.out  (about 4 minutes)."""
import subprocess, sys, tempfile
SAM = sys.argv[1]
phi = (1 + 5 ** 0.5) / 2

def ch(ds, n):
    sp, s, k = "b", "a", 0
    while len(s) < n: sp, s, k = s, s * ds[k] + sp, k + 1
    return s[:n]

def shifts(ds, K, N):
    with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
        f.write(ch(ds, K + N + 10)); f.flush()
        out = subprocess.run([SAM, "shifts", str(K), str(N)], stdin=open(f.name), capture_output=True, check=True).stdout.decode()
    return [tuple(map(int, l.split())) for l in out.split("\n") if l]

def forced(ds, k, N):
    with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
        f.write(ch(ds, k + N + 10)); f.flush()
        out = subprocess.run([SAM, "forced", str(k), str(N)], stdin=open(f.name), capture_output=True, check=True).stdout.decode()
    return [tuple(map(int, l.split())) for l in out.split("\n") if l]

# Fibonacci slope: all shifts k < 20000, prefix 400 000 (columns: k nforced lastend zs zno)
r = shifts([1] * 200, 20000, 400000)
none = [t[0] for t in r if t[1] == 0]
hist = {}
for t in r: hist[t[1]] = hist.get(t[1], 0) + 1
print("FIB shifts k<20000, prefix 400000")
print("  shifts with no forced phrase:", none)
print("  forced-count histogram:", dict(sorted(hist.items())))
c6 = phi ** 6 - 1
print("  max last forced end:", max(t[2] for t in r), "at k =", max(r, key=lambda t: t[2])[0])
print("  shifts k>=1 with last end > (phi^6-1)(k+1) + 1:", [(t[0], t[2]) for t in r if t[0] >= 1 and t[2] > c6 * (t[0] + 1) + 1])
print("  shifts k>=1 with last end > (phi^6-1)(k+1):", [(t[0], t[2]) for t in r if t[0] >= 1 and t[2] > c6 * (t[0] + 1)])
F = [1, 2]
while F[-1] < 10 ** 7: F.append(F[-1] + F[-2])
rows = []
for i, f in enumerate(F):
    if 2 <= f - 1 < 20000: rows.append((f - 1, r[f - 1][2], F[i + 6] - f - 1))
print("  k = F - 1 (F Fibonacci): (k, last end, F^(+6) - F - 1):", rows, "all equal:", all(a == b for _, a, b in rows))
print("  forced phrases (x len dist) of T^2 f:", forced([1] * 200, 2, 2000))
print("  forced phrases (x len dist) of T^17709 f:", forced([1] * 200, 17709, 400000))

# Other slopes: shifts k < 2000, prefix 100 000 and 400 000
for name, ds in [("(1,1,2,1,1,...)", [1, 1, 2] + [1] * 200), ("(3,1,1,...)", [3] + [1] * 200),
                 ("(1,2,2,1,1,...)", [1, 2, 2] + [1] * 200), ("(2,2,2,...)", [2] * 200),
                 ("(1,2,1,2,...)", [1, 2] * 100), ("(1,1,1,2,...)", [1, 1, 1, 2] * 60)]:
    a, b = shifts(ds, 2000, 100000), shifts(ds, 2000, 400000)
    grow = sum(1 for x, y in zip(a, b) if y[1] > x[1])
    print(f"{name} shifts k<2000: none-forced {sum(1 for t in b if t[1] == 0)}; forced count at 400000 in [{min(t[1] for t in b)}, {max(t[1] for t in b)}]; "
          f"count grows from prefix 100000 to 400000 for {grow} of 2000; max last end {max(t[2] for t in b)}")
