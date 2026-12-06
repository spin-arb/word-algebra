/* R2: exact sesquipower avoidance thresholds, incremental DP (no memo).
 * usage: thresh_c MODE(0=star,1=plus) k n [node_budget]
 * For word w[0..j), D[i] = min(n, degree of w[i..j)) computed right-to-left:
 * deg(w[i..j)) = 1 + max{ D[j-l] : w[i..i+l)==w[j-l..j), 2l<=j-i (2l<j-i plus) }.
 * Every factor of the prefix has degree < n by construction of the DFS, so
 * only suffixes of the new word need checking.  First-occurrence normal form. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <signal.h>
static volatile sig_atomic_t stop_req = 0;
static void on_term(int s) { (void)s; stop_req = 1; }
#define MAXL 20000
static char w[MAXL];
static int D[MAXL];
static int mode, k, n; static long long budget, nodes = 0; static int best = 0;
static char wit[MAXL]; static int complete = 1;
static int bad(int j) { /* w[0..j) ; check suffixes */
  for (int i = j - 1; i >= 0; i--) {
    int len = j - i, m = 0;
    for (int l = 1; 2 * l <= len; l++) {
      if (mode == 1 && 2 * l == len) break;
      if (D[j - l] <= m) continue;
      if (memcmp(w + i, w + j - l, l) == 0) { m = D[j - l]; if (m >= n - 1) break; }
    }
    D[i] = m + 1;
    if (D[i] >= n) return 1;
  }
  return 0;
}
static void dfs(int j, int used) {
  if (!complete) return;
  if (++nodes > budget || stop_req) { complete = 0; return; }
  if (j > best) { best = j; memcpy(wit, w, j); wit[j] = 0; }
  int lim = used + 1 < k ? used + 1 : k;
  for (int c = 0; c < lim; c++) {
    w[j] = 'a' + c;
    if (!bad(j + 1)) dfs(j + 1, c + 1 > used ? c + 1 : used);
    if (!complete) return;
  }
}
int main(int argc, char **argv) {
  mode = atoi(argv[1]); k = atoi(argv[2]); n = atoi(argv[3]);
  budget = argc > 4 ? atoll(argv[4]) : 4000000000000LL;
  signal(SIGTERM, on_term);
  dfs(0, 0);
  printf("mode=%s k=%d n=%d max_avoiding_length=%d threshold=%s%d nodes=%lld complete=%s\n",
         mode ? "plus" : "star", k, n, best, complete ? "" : ">=", best + 1, nodes,
         complete ? "True" : "False");
  printf("witness %s\n", wit);
  return 0;
}
