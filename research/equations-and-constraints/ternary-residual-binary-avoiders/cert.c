/* Certificate checker for rule R1 (steps a, b, d; step c is the written bound
   derivation, with its box maximum computed here).
   usage: cert PATTERN NUM DEN N FILE   (FILE: three lines h(0), h(1), h(2))
   Exit status 0 and "PASS" only when every step passes. */
#include "common.h"

static char H[6 * 1024]; static int Q;
static char cur[256]; static long cnt[256];
static char x[256 * 1024];
static int failb = 0, faild = 0, LB, MD;

static int img(const char *w, int l) { int N = 0; for (int j = 0; j < l; j++) { memcpy(x + N, H + (w[j] - '0') * Q, Q); N += Q; } return N; }

/* (b): every alpha+-free w with |w| <= LB has h(w) (beta+, n)-free.
   (d): every alpha+-free w with |w| == MD has h(w) avoiding P. */
static void rec(int l) {
    if (l > 0) {
        cnt[l]++;
        /* incremental: h(prefix) was checked at length l-1, so only repetitions ending in the last block are new */
        if (l <= LB) { int N = img(cur, l), bad = 0; for (int e = N - Q + 1; e <= N && !bad; e++) if (!free_suffix_ok(x, e)) bad = 1; if (bad) { if (!failb++) fprintf(stderr, "b fails on %.*s\n", l, cur); } }
        if (l == MD) { int N = img(cur, l); if (pat_occurs_any(x, N)) { if (!faild++) fprintf(stderr, "d fails on %.*s\n", l, cur); } }
    }
    if (l == (LB > MD ? LB : MD)) return;
    for (char c = '0'; c < '0' + S; c++) { cur[l] = c; if (dej_suffix_ok(cur, l + 1)) rec(l + 1); }
}

int main(int argc, char **argv) {
    { const char *e = getenv("SRC"); if (e) sscanf(e, "%d %d %d", &S, &AN, &AD); }  /* source alphabet size and alpha = AN/AD */
    if (argc < 6) return 2;
    set_pattern(argv[1]); set_beta(atoi(argv[2]), atoi(argv[3]), atoi(argv[4]));
    FILE *f = fopen(argv[5], "r"); char line[2048]; int c = 0;
    while (c < S && fgets(line, sizeof line, f)) {
        line[strcspn(line, "\r\n")] = 0; if (!*line || line[0] == '#') continue;
        if (c == 0) Q = strlen(line); else if ((int)strlen(line) != Q) { printf("FAIL non-uniform\n"); return 1; }
        memcpy(H + c * Q, line, Q); c++;
    }
    double beta = (double)NUM / DEN, alpha = (double)AN / AD;
    if (!((long)NUM * AD > (long)AN * DEN && NUM < 2 * DEN && AN > AD)) { printf("FAIL need 1 < alpha < beta < 2\n"); return 1; }
    /* Lemma 2.1 bound |w| < max(2b/(b-a), 2(q-1)(2b-1)/(q(b-1))), in floating point; LB is the largest
       integer below it. For the certificates here the bound is 25.33 (b = 19/10, a = 7/4) or exactly 58
       (b = 29/20, a = 7/5), where LB = 57 or 58 both cover every length < 58. crosscheck.py recomputes
       the bound with exact fractions. */
    double L1 = 2 * beta / (beta - alpha), L2 = 2.0 * (Q - 1) * (2 * beta - 1) / (Q * (beta - 1));
    double Lm = L1 > L2 ? L1 : L2; LB = (int)Lm; if (LB == Lm) LB--;   /* largest integer < Lm */
    int sync = synchronizing(H, Q);
    if (!compute_bounds(300)) { printf("FAIL bounds not finite in box 300\n"); return 1; }
    MD = (MAXOCC - 1 + Q - 1) / Q + 1;   /* ceil((M-1)/q) + 1 */
    rec(0);
    printf("pattern=%s q=%d beta=%d/%d n=%d source S=%d alpha=%d/%d\n", PAT, Q, NUM, DEN, NN, S, AN, AD);
    printf("(a) synchronizing: %s\n", sync ? "yes" : "NO");
    printf("(b) Lemma 2.1 bound %.4f: all alpha+-free words of length <= %d checked, failures %d\n", Lm, LB, failb);
    printf("(c) box maxima a<=%d b<=%d c<=%d, max occurrence length M=%d (%d feasible vectors)\n", BND[0], BND[1], BND[2], MAXOCC, NFEAS);
    printf("(d) all %ld alpha+-free words of length %d: h(w) occurrences of P (any lengths): %d\n", cnt[MD], MD, faild);
    long tot = 0; for (int l = 1; l <= LB; l++) tot += cnt[l];
    printf("    words enumerated up to length %d: %ld\n", LB, tot);
    int ok = sync && !failb && !faild;
    printf("%s\n", ok ? "PASS" : "FAIL");
    return ok ? 0 : 1;
}
