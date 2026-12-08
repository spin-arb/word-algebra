# cross-check: fdeep and ftree2 WORD mode give the same avoiding-prefix length (evidence for the gate)
# Paths: the base avoiders were /tmp files of the session (dump.ab.cacbc.1, a 250-letter random-order avoider of ab.cacbc; aba8000.txt, the word in runs/trees.txt).
import random,subprocess,os,sys
random.seed(int(sys.argv[1]))
base={'ab.cacbc':open('/tmp/wk/dump.ab.cacbc.1').read().strip(),'aba.bcac':open('/tmp/wk/aba8000.txt').read().strip()}
bad=0;tot=0;agree_avoid=0
for f,b in base.items():
  for t in range(int(sys.argv[2])):
    if t%3==0: x=''.join(random.choice('012') for _ in range(random.randint(10,40)))
    else:
      L=random.randint(40,150); st=random.randint(0,len(b)-L); x=list(b[st:st+L]); i=random.randrange(L); x[i]=random.choice('012'); x=''.join(x)
    r=[]
    for prog in ['/tmp/wk/fdeep2','/tmp/wk/ftree2']:
      env=dict(os.environ,WORD=x,TBITS='20',EBITS='20')
      r.append(subprocess.run([prog,f,'3','1','1'],env=env,capture_output=True,text=True,timeout=600).stdout.split()[2])
    tot+=1
    if r[0]==str(len(x)): agree_avoid+=1
    if r[0]!=r[1]: bad+=1; print('MISMATCH',f,x,r,flush=True)
print('compared',tot,'mismatches',bad,'whole-word avoiders',agree_avoid)
