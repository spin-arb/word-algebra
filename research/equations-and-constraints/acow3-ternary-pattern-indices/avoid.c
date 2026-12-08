/* Exhaustive extension search for words over k letters avoiding a pattern.
   usage: avoid PATTERN K NODECAP DEPTHCAP
   Pattern variables are lowercase letters; an instance is h(p) with h non-erasing.
   Only instances that are suffixes of the current word are tested at each extension,
   which suffices because every proper prefix was already tested.
   Output: status (terminated|nodecap|depthcap) nodes avoiders maxlen witness. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXD 4096
static char pat[64]; static int plen;
static int w[MAXD]; static int n;
static int st[26], ln[26]; /* start index and length of each variable's image */
static int setv[26];
/* match pattern positions [0..i) ending at word position end (exclusive), right to left */
static int m(int i, int end){
  if(i==0) return 1;
  int v=pat[i-1]-'a';
  if(setv[v]){
    int L=ln[v]; if(L>end) return 0;
    if(memcmp(&w[end-L],&w[st[v]],L*sizeof(int))) return 0;
    return m(i-1,end-L);
  }
  /* remaining pattern letters need at least 1 letter each */
  for(int L=1; L<=end-(i-1); L++){
    setv[v]=1; ln[v]=L; st[v]=end-L;
    if(m(i-1,end-L)){ setv[v]=0; return 1; }
    setv[v]=0;
  }
  return 0;
}
static int suffix_instance(void){ memset(setv,0,sizeof setv); return m(plen,n); }
static long long nodes, cap; static int K, dcap, maxlen, hitd, hitn; static int best[MAXD];
static void dfs(void){
  nodes++; if(n>maxlen){maxlen=n; memcpy(best,w,n*sizeof(int));}
  if(nodes>=cap){hitn=1; return;}
  if(n>=dcap){hitd=1; return;} /* a branch reaching the depth cap ends the search: unknown */
  for(int c=0;c<K && !hitn && !hitd;c++){
    w[n++]=c;
    if(!suffix_instance()) dfs();
    n--;
  }
}
int main(int argc,char**argv){
  strcpy(pat,argv[1]); plen=strlen(pat); K=atoi(argv[2]); cap=atoll(argv[3]); dcap=atoi(argv[4]);
  /* symmetry: fix first letter as 0 (count avoiders for all first letters = K*count - (K-1) for empty) */
  n=0; nodes=0; maxlen=0;
  dfs();
  printf("%s %s %lld %d ", pat, hitn?"nodecap":(hitd?"depthcap":"terminated"), nodes, maxlen);
  for(int i=0;i<maxlen;i++) putchar('a'+best[i]);
  putchar('\n');
  return 0;
}
