import re,os,collections,json,sys
pat=re.compile(r"(?:§|[Ss]ections?|Theorems?|Propositions?|Lemmas?|Corollar(?:y|ies)|Examples?|Remarks?|Problems?|Exercises?|Notes? to)\s*(\d+)\.(\d+)")
wp=re.compile(r"(?<![a-z])(cow|acow|appcw)(?:-ms|-ch1-ms)?(?![a-z])")
res={w:collections.defaultdict(set) for w in ("cow","acow","appcw")}
un=0
for r in ("library","research"):
  for d,_,fs in os.walk(r):
    for f in fs:
      if not f.endswith((".md",".toml",".tsv")): continue
      t=open(os.path.join(d,f),errors="replace").read()
      ws=[(m.start(),m[1]) for m in wp.finditer(t)]
      if not ws: continue
      for m in pat.finditer(t):
        prev=[w for p,w in ws if p<m.start() and m.start()-p<=400]
        if prev: res[prev[-1]][int(m[1])].add(int(m[2]))
        else: un+=1
out={w:{k:sorted(x) for k,x in sorted(v.items())} for w,v in res.items()}
print(json.dumps(out)); print("unattributed",un)
