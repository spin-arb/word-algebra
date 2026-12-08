"""Write final.tsv for the 20 rows from the class verdicts below (class verdicts in V, from runs/)."""
import csv, sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from canon import canon  # noqa: E402  (canon.py prints its class table when run directly)
ROWS = """abacadbc abaca.bc
abacadcb abaca.cb
abacbdad aba.bdad
abacbdbc abacb.bc
abacbdca abacb.ca
abacdadb aba.dadb
abacdbcb abac.bcb
abcacdba abcac.ba
abcacdcb abcac.cb
abcadbda ab.adbda
abcbadac abcba.ac
abcbadbd ab.badbd
abcbadca abcba.ca
abcbdadb ab.bdadb
abcbdbad ab.bdbad
abcbdcac abcb.cac
abcdadba ab.dadba
abcdadbd ab.dadbd
abcdbada ab.dbada
abcdbdad ab.dbdad"""
UB = ("<= 4: isolated variable, so the index is that of the formula u.v (general absorption, parent record), "
      "divisible by AB.AC.BA.CA.CB of index 4 (Baker, McNulty and Taylor, literature-stated); >= 3: binary search terminated (parent)")
V = {
    "ab.acbca": ("4", "computed (two separately written exhaustive searches agree); literature-stated upper bound",
                 "ternary tree of ab.acbca finite: longest avoider 42, 4345852 nodes (ftree2.c and parent ftree.c); recurrent-word reduction of the parent record; " + UB),
    "ab.bacbc": ("3 or 4", "computed lower bound; literature-stated upper bound; evidence for 3 only",
                 "exact search reaches a 1500-letter ternary avoider (3348 nodes); h(b4), h = 00112,10122,00221,20211, avoids the formula on 2000 letters; no proof; " + UB),
}
for c in ("ab.bcbac", "ab.cbcac", "ab.cacbc", "aba.bcac"):
    V[c] = ("3 or 4", "computed lower bound; literature-stated upper bound", "ternary tree search not finished: " + open(os.path.join(here, "runs", "tree-%s.txt" % c)).read().strip().splitlines()[-1] + "; " + UB)
with open(os.path.join(here, "final.tsv"), "w", newline="") as f:
    o = csv.writer(f, delimiter="\t", lineterminator="\n")
    o.writerow(["pattern", "formula", "class", "index", "standing", "basis"])
    for line in ROWS.splitlines():
        p, fo = line.split()
        c = canon(fo)
        o.writerow([p, fo, c] + list(V[c]))
print(open(os.path.join(here, "final.tsv")).read())
