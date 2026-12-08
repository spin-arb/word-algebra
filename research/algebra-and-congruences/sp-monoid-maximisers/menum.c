/* Every labelled monoid table on {0..n-1} with 0 the identity; sp of each.
   Written for investigation sp-monoid-maximisers, independent of enum2.c / complete.c.
   Usage: menum n thr [job njobs]  -> prints tables with sp >= thr (n*n digits, then sp) on stdout;
   on stderr the labelled count, the sp histogram and the maximum. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, thr, t[8][8], job = 0, njobs = 1;
static long long split;
static long long count, hist[4096];
static int memo[256];
static unsigned idem;
static int ok(int i, int j) { /* triples touching the new cell (i,j) */
  int v = t[i][j];
  for (int z = 0; z < n; z++) { /* (x,y)=(i,j): (v z) vs i (j z) */
    int yz = t[j][z]; if (yz < 0) continue;
    int a = t[v][z], b = t[i][yz]; if (a >= 0 && b >= 0 && a != b) return 0; }
  for (int x = 0; x < n; x++) { /* (y,z)=(i,j): (x i) j vs x v */
    int xy = t[x][i]; if (xy < 0) continue;
    int a = t[xy][j], b = t[x][v]; if (a >= 0 && b >= 0 && a != b) return 0; }
  for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) {
    if (t[x][y] == i) { int yz = t[y][j]; if (yz >= 0) { int b = t[x][yz]; if (b >= 0 && b != v) return 0; } }
    if (t[x][y] == j) { int xy = t[i][x]; if (xy >= 0) { int a = t[xy][y]; if (a >= 0 && a != t[i][j]) return 0; } }
  }
  return 1;
}
/* second loop: cell (i,j) as x*(yz) with x=i, yz=j: (i y) z vs i (y z)=t[i][j] where t[y][z]==j.
   In the loop above, for (x,y) with t[x][y]==j we take y':=x, z':=y : need (i x) y == t[i][j]. */
static int lp(unsigned set) {
  if (memo[set] >= 0) return memo[set];
  int best = 0;
  for (int x = 0; x < n; x++) {
    unsigned ns = 1u << x;
    for (int p = 0; p < n; p++) if (set >> p & 1) ns |= 1u << t[p][x];
    if (ns & idem) continue;
    int v = 1 + lp(ns); if (v > best) best = v;
  }
  return memo[set] = best;
}
static void leaf(void) {
  count++;
  idem = 0; for (int x = 0; x < n; x++) if (t[x][x] == x) idem |= 1u << x;
  for (int s = 0; s < (1 << n); s++) memo[s] = -1;
  int sp = lp(0) + 1;
  hist[sp]++;
  if (sp >= thr) { for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) putchar('0' + t[i][j]); printf(" %d\n", sp); }
}
static void rec(int c) {
  int m = n - 1;
  if (c == m * m) { leaf(); return; }
  if (c == 3 && njobs > 1 && (split++ % njobs) != job) return; /* job split on the first three cells */
  int i = 1 + c / m, j = 1 + c % m;
  for (int v = 0; v < n; v++) { t[i][j] = v; if (ok(i, j)) rec(c + 1); }
  t[i][j] = -1;
}
int main(int argc, char **argv) {
  n = atoi(argv[1]); thr = argc > 2 ? atoi(argv[2]) : 1 << 30;
  if (argc > 4) { job = atoi(argv[3]); njobs = atoi(argv[4]); }
  memset(t, -1, sizeof t);
  for (int x = 0; x < n; x++) { t[0][x] = x; t[x][0] = x; }
  if (n == 1) { leaf(); }
  else rec(0);
  long long mx = 0; for (int k = 0; k < 4096; k++) if (hist[k]) mx = k;
  fprintf(stderr, "n=%d labelled_monoids=%lld max_sp=%lld hist:", n, count, mx);
  for (int k = 0; k < 4096; k++) if (hist[k]) fprintf(stderr, " %d:%lld", k, hist[k]);
  fprintf(stderr, "\n");
  return 0;
}
