/* Screening (evidence only): random q-uniform morphisms h from the alphabet of a source
   word (given as a digit string in SRCW) to {0,1,2}, tested for avoidance of formula F on
   a prefix of h(source) of length NPRE with the verified matcher of ftree2.c.
   usage: SRCW=... imgsearch F Q NPRE TRIES SEED */
#define main ftree2_main
#include "ftree2.c"
#undef main
static void setup(const char *f) {
    char buf[128]; strncpy(buf, f, 127); char *d = strchr(buf, '.'); *d = 0;
    strcpy(F1, buf); strcpy(F2, d + 1); L1 = strlen(F1); L2 = strlen(F2);
    char map[128] = {0}; int nv = 0; char *fs[2] = {F1, F2};
    for (int k = 0; k < 2; k++) for (char *p = fs[k]; *p; p++) { unsigned char ch = (unsigned char)*p; if (!map[ch]) map[ch] = 'a' + nv++; *p = map[ch]; }
    memset(inF1, 0, sizeof inF1); for (int i = 0; i < L1; i++) inF1[F1[i] - 'a'] = 1;
}
static int test(const int *x, int m) {
    tundo(&T, 0); tundo(&P, 0); n = 0; HP[0] = 0;
    for (int i = 0; i < m; i++) if (!append_ok(x[i])) return i;
    return m;
}
int main(int argc, char **argv) {
    setup(argv[1]); int q = atoi(argv[2]), N = atoi(argv[3]); long tries = atol(argv[4]); srand(atoi(argv[5])); K = 3;
    const char *s = getenv("SRCW"); int S = 0; for (const char *p = s; *p; p++) if (*p - '0' + 1 > S) S = *p - '0' + 1;
    PW[0] = 1; for (int i = 1; i <= MAXD; i++) PW[i] = mulmod(PW[i - 1], B);
    tinit(&T, 24); tinit(&P, 22);
    static int g[10][64], x[MAXD]; int best = 0;
    for (long t = 0; t < tries; t++) {
        for (int a = 0; a < S; a++) for (int i = 0; i < q; i++) g[a][i] = rand() % 3;
        int k = 0; for (const char *p = s; *p && k < N; p++) for (int j = 0; j < q && k < N; j++) x[k++] = g[*p - '0'][j];
        int r = test(x, k);
        if (r > best || r == k) { if (r > best) best = r; printf("%s q=%d prefix %d/%d h=", argv[1], q, r, k); for (int a = 0; a < S; a++) { for (int i = 0; i < q; i++) putchar('0' + g[a][i]); putchar(a < S - 1 ? ',' : '\n'); } fflush(stdout); }
    }
    return 0;
}
