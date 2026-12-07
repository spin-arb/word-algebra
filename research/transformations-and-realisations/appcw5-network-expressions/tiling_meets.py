"""p. 245 example: meets of w = ATATACTATCAT with its own shifts (d = 0, quorum 2).

For each shift s, the meet keeps w[i] where w[i] = w[i+s] and puts a don't care
('.') elsewhere; leading and trailing don't cares are stripped. Every motif
(with solid first and last letters) that occurs at two positions p < p + s is
obtained from the meet for shift s by replacing letters by don't cares and
cutting, so these meets are the candidates for maximal repeated motifs.
Run: python3 -I tiling_meets.py > tiling_meets.out
"""
w = "ATATACTATCAT"


def occ(m):
    return [p for p in range(len(w) - len(m) + 1)
            if all(c == "." or c == w[p + i] for i, c in enumerate(m))]


meets = {}
for s in range(1, len(w)):
    raw = "".join(w[i] if w[i] == w[i + s] else "." for i in range(len(w) - s))
    if raw.strip("."):
        lead = len(raw) - len(raw.lstrip("."))
        m = raw.strip(".")
        meets[s] = (lead, m)
        print(f"shift {s}: meet {m} at offset {lead}; occurrences of the meet {occ(m)}")
print()
for name, m in (("x1", "ATA...TAT"), ("x2", "ATAT..T"), ("x3", "TATA..AT")):
    print(f"{name} = {m}: occurrences in w {occ(m)}; equals a shift meet: {any(m == mm for _, mm in meets.values())}")
