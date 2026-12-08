/* Exhaustive search of K-letter words avoiding a formula (fragments separated by '.').
   w encounters f1.f2...fm if one non-erasing h makes every h(fi) a factor of w.
   At each extension only encounters with some h(fi) a suffix are new; for each such binding
   the other fragments are searched as factors anywhere, extending the binding.
   usage: frand FORMULA K NODECAP DEPTHCAP [LMAX [SEED]] (letter order shuffled at every node; evidence only, never a verdict) (only occurrences with every |h(x)| <= LMAX are forbidden; a finite tree is still a proof) -> FORMULA status nodes maxlen witness */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXD 2048
static char frag[8][32]; static int nf, flen[8];
static int w[MAXD], n; static int st[26], ln[26], setv[26];
static int LMAX=1<<30; static int rest(int done_mask);
/* match fragment f positions [0..i) ending at word position end, right to left; then continue */
static int mf(int f, int i, int end, int mask){
  if(i==0) return rest(mask|(1<<f));
  int v=frag[f][i-1]-'a';
  if(setv[v]){ int L=ln[v]; if(L>end) return 0;
    if(memcmp(&w[end-L],&w[st[v]],L*sizeof(int))) return 0; return mf(f,i-1,end-L,mask); }
  for(int L=1; L<=end-(i-1) && L<=LMAX; L++){ setv[v]=1; ln[v]=L; st[v]=end-L;
    if(mf(f,i-1,end-L,mask)){ setv[v]=0; return 1; } setv[v]=0; }
  return 0;
}
static int rest(int mask){
  int f=-1; for(int g=0;g<nf;g++) if(!(mask&(1<<g))){f=g;break;}
  if(f<0) return 1;
  for(int end=n; end>=1; end--) if(mf(f,flen[f],end,mask)) return 1;
  return 0;
}
static int new_encounter(void){
  memset(setv,0,sizeof setv);
  for(int f=0;f<nf;f++) if(mf(f,flen[f],n,0)) return 1;
  return 0;
}
static long long nodes,cap; static int K,dcap,maxlen,hitn,hitd,best[MAXD];
static void dfs(void){
  nodes++; if(n>maxlen){maxlen=n;memcpy(best,w,n*sizeof(int));}
  if(nodes>=cap){hitn=1;return;} if(n>=dcap){hitd=1;return;}
  int o[8]; for(int i=0;i<K;i++)o[i]=i; for(int i=K-1;i>0;i--){int j=rand()%(i+1),t=o[i];o[i]=o[j];o[j]=t;}
  for(int ci=0;ci<K&&!hitn&&!hitd;ci++){ int c=o[ci]; w[n++]=c; if(!new_encounter()) dfs(); n--; }
}
int main(int argc,char**argv){
  char buf[256]; strcpy(buf,argv[1]); nf=0;
  for(char*t=strtok(buf,".");t;t=strtok(NULL,".")){strcpy(frag[nf],t);flen[nf]=strlen(t);nf++;}
  K=atoi(argv[2]); if(argc>5) LMAX=atoi(argv[5]); srand(argc>6?atoi(argv[6]):1); cap=atoll(argv[3]); dcap=atoi(argv[4]);
  w[0]=0; n=1; /* first letter fixed by symmetry */
  dfs();
  printf("%s %d %s %lld %d ",argv[1],K,hitn?"nodecap":(hitd?"depthcap":"terminated"),nodes,maxlen);
  for(int i=0;i<maxlen;i++) putchar('0'+best[i]); putchar('\n'); return 0;
}
