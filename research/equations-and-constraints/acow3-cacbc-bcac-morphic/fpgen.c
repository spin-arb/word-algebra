/* Screening (evidence only): fixed points of non-uniform morphisms g on {0,1,2},
   |g(a)| in 1..LMAX, g(0) starting with 0 and of length >= 2, tested for avoidance of
   formula F on a prefix of length N1 (fast reject) then N2, with the verified matcher of
   ftree2.c.  usage: fpgen F LMAX N1 N2 */
#define main ftree2_main
#include "../acow3-four-variable-index-3-or-4/ftree2.c"
#undef main
static void setup(const char *f) {
    char buf[128]; strncpy(buf, f, 127); char *d = strchr(buf, '.'); *d = 0;
    strcpy(F1, buf); strcpy(F2, d + 1); L1 = strlen(F1); L2 = strlen(F2);
    char map[128] = {0}; int nv = 0; char *fs[2] = {F1, F2};
    for (int k = 0; k < 2; k++) for (char *p = fs[k]; *p; p++) { unsigned char ch = (unsigned char)*p; if (!map[ch]) map[ch] = 'a' + nv++; *p = map[ch]; }
    memset(inF1, 0, sizeof inF1); for (int i = 0; i < L1; i++) inF1[F1[i] - 'a'] = 1; lastv = F1[L1 - 1] - 'a';
}
static int test(const int *x, int m) {
    tundo(&T, 0); tundo(&P, 0); tundo(&PB, 0); n = 0; HP[0] = 0;
    for (int i = 0; i < m; i++) if (!append_ok(x[i])) return i;
    return m;
}
static int W[4000][8], WL[4000], NW;
int main(int argc, char **argv) {
    setup(argv[1]); int LMAX = atoi(argv[2]), N1 = atoi(argv[3]), N2 = atoi(argv[4]); K = 3;
    PW[0] = 1; for (int i = 1; i <= MAXD; i++) PW[i] = mulmod(PW[i - 1], B);
    tinit(&T, 22); tinit(&P, 22); tinit(&PB, 20);
    for (int l = 1; l <= LMAX; l++) { int t = 1; for (int i = 0; i < l; i++) t *= 3;
        for (int c = 0; c < t; c++) { int v = c; for (int i = l - 1; i >= 0; i--) { W[NW][i] = v % 3; v /= 3; } WL[NW++] = l; } }
    static int x[MAXD], y[MAXD]; long tested = 0, found = 0;
    for (int a = 0; a < NW; a++) { if (W[a][0] != 0 || WL[a] < 2) continue;
     for (int b = 0; b < NW; b++) for (int c = 0; c < NW; c++) {
        int *g[3] = {W[a], W[b], W[c]}; int gl[3] = {WL[a], WL[b], WL[c]};
        int m = 1; x[0] = 0;
        while (m < N2) { int k = 0; for (int i = 0; i < m && k < N2; i++) for (int j = 0; j < gl[x[i]] && k < N2; j++) y[k++] = g[x[i]][j]; if (k <= m) break; memcpy(x, y, k * sizeof(int)); m = k; }
        if (m < N2) continue;
        int seen[3] = {0}; for (int i = 0; i < 200; i++) seen[x[i]] = 1; if (!seen[1] || !seen[2]) continue;
        tested++;
        if (test(x, N1) < N1) continue;
        int r = test(x, N2);
        if (r == N2) { found++; printf("%s LMAX=%d g=", argv[1], LMAX); for (int t = 0; t < 3; t++) { for (int i = 0; i < gl[t]; i++) putchar('0' + g[t][i]); putchar(t < 2 ? ',' : '\n'); } fflush(stdout); }
     } }
    fprintf(stderr, "tested %ld found %ld\n", tested, found);
    return 0;
}
