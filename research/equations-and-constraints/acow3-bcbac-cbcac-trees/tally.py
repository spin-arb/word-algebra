"""tally.py OUTDIR: combine a split run. Exact total = nodes(top, depth < D) + sum of subtree nodes."""
import sys, os
o = sys.argv[1]
top = open(os.path.join(o, "top.txt")).read().split("\n")
pre = [l.split()[1] for l in top if l.startswith("PREFIX")]
last = [l for l in top if l and not l.startswith("PREFIX")][-1].split()
topnodes, topmax = int(last[3]), int(last[4])
sub = {}
if os.path.exists(os.path.join(o, "sub.txt")):
    for l in open(os.path.join(o, "sub.txt")):
        f = l.split()
        if len(f) >= 6 and f[3] == "terminated": sub[f[2]] = (int(f[4]), int(f[5]), f[6] if len(f) > 6 else "")
        elif len(f) >= 4 and f[2] == "deadprefix": sys.exit("dead prefix " + f[3])
        elif l.strip(): sub.setdefault(f[2], None); print("not terminated:", l.strip())
fin = [p for p in pre if sub.get(p)]
tot = topnodes + sum(sub[p][0] for p in fin)
mx = max([topmax] + [sub[p][1] for p in fin])
wit = [sub[p][2] for p in fin if sub[p][1] == mx]
print(f"prefixes {len(pre)} finished {len(fin)} nodes {tot} maxlen {mx} status {'terminated' if len(fin)==len(pre) else 'partial'}")
if wit: print("witness", wit[0])
