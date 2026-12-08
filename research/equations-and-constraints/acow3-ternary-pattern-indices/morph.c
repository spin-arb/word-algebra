/* R3(e): search binary morphic witnesses for patterns.
   usage: morph MODE N PATTERN...
   MODE u: fixed points a->u, b->v of uniform binary morphisms, |u|=|v|=2..6, u starting with a.
   MODE t: images of the square-free ternary fixed point of a->abc, b->ac, c->b under binary
           morphisms with image lengths 1..5 (all three images nonempty).
   For each pattern prints the first candidate (in enumeration order) whose N-letter prefix
   has no factor that is an instance of the pattern (exhaustive over all positions). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 20000
static char pat[64]; static int plen; static unsigned char w[MAXN]; static int st[26], ln[26], setv[26];
static int m(int i,int end){
  if(i==0) return 1;
  int v=pat[i-1]-'a';
  if(setv[v]){int L=ln[v]; if(L>end) return 0; if(memcmp(&w[end-L],&w[st[v]],L)) return 0; return m(i-1,end-L);}
  for(int L=1;L<=end-(i-1);L++){setv[v]=1;ln[v]=L;st[v]=end-L; if(m(i-1,end-L)){setv[v]=0;return 1;} setv[v]=0;}
  return 0;
}
/* prefix of length N avoids pattern iff no prefix w[0..e) has an instance as suffix */
static int avoids(int N){ for(int e=1;e<=N;e++){ memset(setv,0,sizeof setv); if(m(plen,e)) return 0;} return 1; }
static unsigned char t[MAXN];
static int ternary(int N){ /* a->abc b->ac c->b, letters 0,1,2 */
  static const char *img[3]={"\0\1\2","\0\2","\1"}; static const int il[3]={3,2,1};
  t[0]=0; int n=1;
  for(int it=0;it<40 && n<N;it++){ static unsigned char nt[MAXN]; int k=0;
    for(int i=0;i<n && k<N;i++) for(int j=0;j<il[t[i]] && k<N;j++) nt[k++]=img[t[i]][j];
    memcpy(t,nt,k); n=k; }
  return n;
}
static int LT=5;
int main(int argc,char**argv){ if(getenv("LT")) LT=atoi(getenv("LT"));
  char mode=argv[1][0]; int N=atoi(argv[2]);
  for(int a=3;a<argc;a++){
    strcpy(pat,argv[a]); plen=strlen(pat); int found=0;
    if(mode=='u'){
      for(int L=2;L<=6 && !found;L++) for(int U=0;U<(1<<(L-1)) && !found;U++) for(int V=0;V<(1<<L) && !found;V++){
        unsigned char im[2][8]; for(int i=0;i<L;i++){ im[0][i]=(U>>(L-2-i+ (i==0?1:0)))&1; }
        /* u = a followed by L-1 bits of U */
        im[0][0]=0; for(int i=1;i<L;i++) im[0][i]=(U>>(L-1-i))&1;
        for(int i=0;i<L;i++) im[1][i]=(V>>(L-1-i))&1;
        if(!memcmp(im[0],im[1],L)) continue;
        w[0]=0; int n=1; static unsigned char nw[MAXN];
        while(n<N){ int k=0; for(int i=0;i<n && k<N;i++) for(int j=0;j<L && k<N;j++) nw[k++]=im[w[i]][j]; memcpy(w,nw,k); if(k==n) break; n=k; }
        if(n<N) continue;
        if(avoids(N)){ found=1; printf("%s u N=%d a->",pat,N); for(int i=0;i<L;i++) putchar('a'+im[0][i]); printf(" b->"); for(int i=0;i<L;i++) putchar('a'+im[1][i]); putchar('\n'); }
      }
    } else if(mode=='n'){
      /* deviation 4: fixed points a->u (u starts with a, |u|>=2), b->v of binary morphisms, |u|,|v| in 1..7 */
      for(int lu=2;lu<=7&&!found;lu++)for(int lv=1;lv<=7&&!found;lv++)for(int U=0;U<(1<<(lu-1))&&!found;U++)for(int V=0;V<(1<<lv)&&!found;V++){
        unsigned char im[2][8]; int ls[2]={lu,lv}; im[0][0]=0; for(int i=1;i<lu;i++) im[0][i]=(U>>(lu-1-i))&1;
        for(int i=0;i<lv;i++) im[1][i]=(V>>(lv-1-i))&1;
        w[0]=0; int n=1; static unsigned char nw[MAXN];
        while(n<N){ int k=0; for(int i=0;i<n && k<N;i++) for(int j=0;j<ls[w[i]] && k<N;j++) nw[k++]=im[w[i]][j]; memcpy(w,nw,k); if(k==n) break; n=k; }
        if(n<N) continue;
        if(avoids(N)){ found=1; printf("%s n N=%d a->",pat,N); for(int i=0;i<lu;i++) putchar('a'+im[0][i]); printf(" b->"); for(int i=0;i<lv;i++) putchar('a'+im[1][i]); putchar('\n'); }
      }
    } else {
      int tn=ternary(N);
      for(int l0=1;l0<=LT&&!found;l0++)for(int l1=1;l1<=LT&&!found;l1++)for(int l2=1;l2<=LT&&!found;l2++)
      for(int x=0;x<(1<<l0)&&!found;x++)for(int y=0;y<(1<<l1)&&!found;y++)for(int z=0;z<(1<<l2)&&!found;z++){
        int ls[3]={l0,l1,l2}, bits[3]={x,y,z}; int k=0;
        for(int i=0;i<tn && k<N;i++){int c=t[i]; for(int j=0;j<ls[c] && k<N;j++) w[k++]=(bits[c]>>(ls[c]-1-j))&1;}
        if(k<N) continue;
        if(avoids(N)){ found=1; printf("%s t N=%d",pat,N); for(int c=0;c<3;c++){ printf(" %c->",'a'+c); for(int j=0;j<ls[c];j++) putchar('a'+((bits[c]>>(ls[c]-1-j))&1)); } putchar('\n'); }
      }
    }
    if(!found) printf("%s %c N=%d none\n",pat,mode,N);
    fflush(stdout);
  }
}
