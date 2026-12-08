#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char *S; static int SL;
static int cmp(const void*x,const void*y){int i=*(int*)x,j=*(int*)y; return memcmp(S+i,S+j,SL);}
static int rbwt(const char*s,int L){ static char buf[20000]; static int idx[10000]; memcpy(buf,s,L); memcpy(buf+L,s,L); S=buf; SL=L;
 for(int i=0;i<L;i++)idx[i]=i; qsort(idx,L,sizeof(int),cmp); int r=0; char prev=-1;
 for(int i=0;i<L;i++){char c=buf[(idx[i]+L-1)%L]; if(c!=prev){r++;prev=c;}} return r;}
int main(int argc,char**argv){ char a[3][32]; int la[3]; srand(7);
 while(scanf("%s %s %s",a[0],a[1],a[2])==3){ for(int t=0;t<3;t++){la[t]=strlen(a[t]);}
  int best[4]={-99,-99,-99,-99}; int lens[4]={20,60,200,600};
  for(int li=0;li<4;li++) for(int it=0;it<(li<3?3000:300);it++){ int n=lens[li]; char w[1000],img[8000]; int L=0;
   int mode=rand()%3; for(int i=0;i<n;i++){ int c; if(mode==0)c=rand()%3; else if(mode==1){ c=(i==0)?rand()%3:((rand()%4)?w[i-1]:rand()%3);} else { c=(rand()%5==0)?2:rand()%2; } w[i]=c; memcpy(img+L,a[c],la[c]); L+=la[c]; }
   for(int i=0;i<L;i++) img[i]-='0';
   int d=rbwt(img,L)-rbwt(w,n); if(d>best[li])best[li]=d; }
  printf("%s %s %s  maxDelta@20,60,200,600: %d %d %d %d\n",a[0],a[1],a[2],best[0],best[1],best[2],best[3]); }
}
