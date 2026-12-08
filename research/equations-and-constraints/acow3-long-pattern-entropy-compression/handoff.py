"""R6b handoff: which longer 3-variable patterns, if shown 2-avoidable, would close the k = 3 case of Theorem 2(b) from master records.
Greedy hitting set over factors of length 8..12 of the 221 uncovered length-12 patterns, preferring short factors."""
exec(open("basecases.py").read().split("\nout = []")[0])
unc = [p for p in patterns(3, 12) if len(set(p)) == 3 and not any(index(q) == "2" for q in factors(p))]
cand = {}
for p in unc:
    for q in set(factors(p)):
        if len(q) >= 8 and len(set(q)) == 3:
            cand.setdefault(q, set()).add(p)
left = set(unc); chosen = []
while left:
    q = max(cand, key=lambda q: (len(cand[q] & left), -len(q), q))
    chosen.append((q, len(cand[q] & left))); left -= cand[q]
lines = [f"uncovered length-12 patterns: {len(unc)}", f"greedy cover by {len(chosen)} factors (pattern, newly covered):"]
lines += [f"  {q}\t{n}\tdoubled={all(q.count(c) >= 2 for c in set(q))}" for q, n in chosen]
lines += ["uncovered list:"] + unc
open("runs/handoff.out", "w").write("\n".join(lines) + "\n")
print("\n".join(lines[:len(chosen) + 2]))
