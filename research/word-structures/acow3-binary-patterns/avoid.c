/* avoid: exhaustive DFS over words on k letters avoiding a pattern or a simple formula.
   usage: avoid K PIECES CAP [MAXDEPTH]     PIECES = "aabab" (pattern) or "ab.bc.ca.ba.ac" (simple formula)
   A word encounters the formula when one non-erasing h makes every piece a factor.
   Prints: finite|CUT nodes=N maxlen=L example=W  (nodes include the empty word).
   Only new encounters are tested at each extension: some piece must end at the last letter. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 100000
static char w[MAXN]; static int n;
static char pcs[16][64]; static int pl[16], np;
static int st[26], ln[26];
static int match_rest(int k);
/* match piece k starting at pos; if anchored, must end exactly at n */
static int mp(int k, int i, int pos, int anch) {
  const char *p = pcs[k]; int m = pl[k];
  if (i == m) { if (anch && pos != n) return 0; return anch ? match_rest(-1) : match_rest(k + 1); }
  int v = p[i] - 'a';
  if (ln[v]) {
    if (pos + ln[v] > n || memcmp(w + st[v], w + pos, ln[v])) return 0;
    return mp(k, i + 1, pos + ln[v], anch);
  }
  for (int l = 1; pos + l <= n; l++) {
    st[v] = pos; ln[v] = l;
    if (mp(k, i + 1, pos + l, anch)) return 1;
  }
  ln[v] = 0; return 0;
}
static int anchor_piece;
/* after the anchored piece, match every other piece somewhere (k counts over pieces skipping the anchor) */
static int match_rest(int k) {
  if (k == -1) k = 0;
  while (k < np && k == anchor_piece) k++;
  if (k >= np) return 1;
  int saved[26]; memcpy(saved, ln, sizeof ln); int sst[26]; memcpy(sst, st, sizeof st);
  for (int t = 0; t + pl[k] <= n; t++) {
    if (mp(k, 0, t, 0)) return 1;
    memcpy(ln, saved, sizeof ln); memcpy(st, sst, sizeof st);
  }
  return 0;
}
static int new_encounter(void) {
  for (int a = 0; a < np; a++) {
    anchor_piece = a;
    for (int s = n - pl[a]; s >= 0; s--) {
      memset(ln, 0, sizeof ln);
      if (mp(a, 0, s, 1)) return 1;
    }
  }
  return 0;
}
static long long nodes, cap; static int maxlen, K; static char best[MAXN];
static int cut, maxdepth = MAXN - 1;
static void dfs(void) {
  nodes++;
  if (n > maxlen) { maxlen = n; memcpy(best, w, n); best[n] = 0; }
  if (nodes >= cap || n >= maxdepth) { cut = 1; return; }
  for (int c = 0; c < K && !cut; c++) {
    w[n++] = 'a' + c;  /* alphabet letters printed as a,b,c,d */
    if (!new_encounter()) dfs();
    n--;
  }
}
int main(int argc, char **argv) {
  K = atoi(argv[1]); cap = atoll(argv[3]); if (argc > 4) maxdepth = atoi(argv[4]);
  char *f = strdup(argv[2]); char *tok = strtok(f, ".");
  while (tok) { strcpy(pcs[np], tok); pl[np] = strlen(tok); np++; tok = strtok(NULL, "."); }
  dfs();
  printf("%s nodes=%lld maxlen=%d example=%s\n", cut ? "CUT" : "finite", nodes, maxlen, best);
  return 0;
}
