/* Screening (evidence only): fixed points of q-uniform morphisms g on {0,1,2} with g(0)
   starting with 0, tested for avoidance of formula F on a prefix of length NPRE with the
   verified matcher of ftree2.c.  usage: fpsearch F Q NPRE */
#define main ftree2_main
#include "ftree2.c"
#undef main
static int setup(const char *f) {
    char buf[128]; strncpy(buf, f, 127); char *d = strchr(buf, '.'); *d = 0;
    strcpy(F1, buf); strcpy(F2, d + 1); L1 = strlen(F1); L2 = strlen(F2);
    char map[128] = {0}; int nv = 0; char *fs[2] = {F1, F2};
    for (int k = 0; k < 2; k++) for (char *p = fs[k]; *p; p++) { unsigned char ch = (unsigned char)*p; if (!map[ch]) map[ch] = 'a' + nv++; *p = map[ch]; }
    memset(inF1, 0, sizeof inF1); for (int i = 0; i < L1; i++) inF1[F1[i] - 'a'] = 1;
    return 0;
}
static int test(const int *x, int m) {
    tundo(&T, 0); tundo(&P, 0); n = 0; HP[0] = 0;
    for (int i = 0; i < m; i++) if (!append_ok(x[i])) return i;
    return m;
}
int main(int argc, char **argv) {
    setup(argv[1]); int q = atoi(argv[2]), N = atoi(argv[3]); K = 3;
    PW[0] = 1; for (int i = 1; i <= MAXD; i++) PW[i] = mulmod(PW[i - 1], B);
    tinit(&T, 24); tinit(&P, 22);
    long tot = 1; for (int i = 0; i < 3 * q; i++) tot *= 3;
    static int g[3][64], x[MAXD], y[MAXD];
    for (long code = 0; code < tot; code++) {
        long c = code; for (int a = 0; a < 3; a++) for (int i = 0; i < q; i++) { g[a][i] = c % 3; c /= 3; }
        if (g[0][0] != 0 || g[0][1] == 0 && q == 2) continue;
        int m = 1; x[0] = 0;
        while (m < N) { int k = 0; for (int i = 0; i < m && k < N; i++) for (int j = 0; j < q && k < N; j++) y[k++] = g[x[i]][j]; if (k <= m) break; memcpy(x, y, k * sizeof(int)); m = k; }
        if (m < N) continue;
        int r = test(x, N);
        if (r == N) { printf("%s q=%d ", argv[1], q); for (int a = 0; a < 3; a++) { for (int i = 0; i < q; i++) putchar('0' + g[a][i]); putchar(a < 2 ? ',' : '\n'); } fflush(stdout); }
    }
    return 0;
}
