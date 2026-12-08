// screen ternary morphisms phi: {0,1,2}->{0,1,2}^+ for growth of D(n)=max over Lyndon |w|<=n of r(bwt(phi w))-r(bwt w), order 0<1<2
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXW 40000
#define MAXN 11
static char lw[MAXW][MAXN+1]; static int lwn[MAXW]; static int nl=0; static int rw[MAXW];
static char *S; static int SL;
static int cmp(const void*x,const void*y){int i=*(int*)x,j=*(int*)y; return memcmp(S+i,S+j,SL);}
static int rbwt(const char*s,int L){ static char buf[2000]; static int idx[1000]; memcpy(buf,s,L); memcpy(buf+L,s,L); S=buf; SL=L;
 for(int i=0;i<L;i++)idx[i]=i; qsort(idx,L,sizeof(int),cmp); int r=0; char prev=-1;
 for(int i=0;i<L;i++){char c=buf[(idx[i]+L-1)%L]; if(c!=prev){r++;prev=c;}} return r;}
static void genlyndon(int k,int n){ int w[MAXN+2]; int m; w[0]=-1; int len=1;
 while(len>0){ w[len-1]++; m=len; if(m<=n && n>=1){ /* w[0..len-1] is lyndon */ memcpy(lw[nl],"",0); for(int i=0;i<len;i++)lw[nl][i]=w[i]; lwn[nl]=len; nl++; }
  while(len<n){ w[len]=w[len-m]; len++; }
  while(len>0 && w[len-1]==k-1) len--; } }
int main(int argc,char**argv){ int N=atoi(argv[1]); int part=atoi(argv[2]), nparts=atoi(argv[3]);
 genlyndon(3,N); for(int i=0;i<nl;i++) rw[i]=rbwt(lw[i],lwn[i]);
 // read morphisms from stdin: three words of digits
 char a[3][32]; long cnt=0;
 while(scanf("%s %s %s",a[0],a[1],a[2])==3){ if((cnt++)%nparts!=part) continue;
  int la[3]; for(int t=0;t<3;t++){la[t]=strlen(a[t]); for(int i=0;i<la[t];i++)a[t][i]-='0';}
  int D[MAXN+1]; for(int i=0;i<=N;i++)D[i]=-999;
  char img[2000];
  for(int i=0;i<nl;i++){ int L=0; for(int j=0;j<lwn[i];j++){int c=lw[i][j]; memcpy(img+L,a[c],la[c]); L+=la[c];}
    int d=rbwt(img,L)-rw[i]; if(d>D[lwn[i]])D[lwn[i]]=d; }
  for(int t=0;t<3;t++){for(int i=0;i<la[t];i++)putchar('0'+a[t][i]); putchar(' ');}
  int m=-999; for(int i=1;i<=N;i++){ if(D[i]>m)m=D[i]; printf("%d%c",m,i==N?'\n':','); }
 }
 return 0;}
