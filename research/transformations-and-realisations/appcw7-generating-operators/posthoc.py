"""Post-hoc (after the frozen panel): patterns where a word of one block lies strictly inside a word of another.
Exploratory; not part of the frozen decision rule. Run: python3 posthoc.py (imports operators.py from this directory)"""
import operators as O

O.out.clear()
O.READINGS = ("R2", "R4")
extra = {"W8": [["aba"], ["b"]], "W9": [["b"], ["aba"]], "W10": [["aab"], ["a"]], "W11": [["abba"]]}
for S in O.SOURCES:
    pats = dict(extra); pats.update(O.PATTERNS[S.A])
    for name, W in (pats.items() if S.A == "ab" else O.PATTERNS[S.A].items()):
        O.theorem_751_mean(S, name, W)
        O.theorem_751_var(S, name, W)
open("posthoc.out", "w").write("\n".join(O.out) + "\n")
