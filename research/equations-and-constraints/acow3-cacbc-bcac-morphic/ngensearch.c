/* Screening (evidence only): morphisms h from the alphabet of a source word SRCW to
   {0,1,2}*, with 1 <= |h(a)| <= LMAX (uniform if UNI=1), such that h(x) avoids the formula
   for every factor x of length <= LS of the source prefix; h(0) starts with 0 (renaming).
   Survivors are tested on a prefix of length NPRE of h(SRCW) with the exact matcher of
   fdeep.c.  usage: SRCW=... ngensearch FORMULA LMAX LS NPRE MAXOUT */
#define main fdeep_main
#include "fdeep.c"
#undef main
static int img[8][64], il[8], S, LMAX, LS, NPRE, maxout, found, uni;
static int cand[200000][16], cl[200000], nc;
static int *SW[20000]; static int SWL[20000], NSW;
static void reset(void) { tundo(&T, 0); tundo(&E, 0); n = 0; HP[0] = 0; }
static int avoids(const int *x, int m) { reset(); for (int i = 0; i < m; i++) if (!append_ok(x[i])) return 0; return 1; }
static int ok_upto(int k) {
    static int y[MAXD];
    for (int i = 0; i < NSW; i++) { int use = 1; for (int j = 0; j < SWL[i]; j++) if (SW[i][j] >= k) { use = 0; break; } if (!use) continue;
        int m = 0; for (int j = 0; j < SWL[i]; j++) for (int t = 0; t < il[SW[i][j]]; t++) y[m++] = img[SW[i][j]][t];
        if (!avoids(y, m)) return 0; }
    return 1;
}
static void choose(int k) {
    if (found >= maxout) return;
    if (k == S) {
        static int y[MAXD]; const char *s = getenv("SRCW"); int m = 0;
        for (const char *p = s; *p && m < NPRE; p++) for (int t = 0; t < il[*p - '0'] && m < NPRE; t++) y[m++] = img[*p - '0'][t];
        reset(); int i = 0; while (i < m && append_ok(y[i])) i++;
        if (i == m) { found++; printf("h="); for (int a = 0; a < S; a++) { for (int t = 0; t < il[a]; t++) putchar('0' + img[a][t]); putchar(a < S - 1 ? ',' : ' '); }
            printf("prefix %d/%d AVOIDS\n", i, m); fflush(stdout); }
        return;
    }
    for (int c = 0; c < nc; c++) {
        if (k == 0 && cand[c][0] != 0) continue;
        if (uni && k > 0 && cl[c] != il[0]) continue;
        int dup = 0; for (int a = 0; a < k; a++) if (il[a] == cl[c] && !memcmp(img[a], cand[c], cl[c] * sizeof(int))) dup = 1; if (dup) continue;
        memcpy(img[k], cand[c], cl[c] * sizeof(int)); il[k] = cl[c];
        if (ok_upto(k + 1)) choose(k + 1);
        if (found >= maxout) return;
    }
}
int main(int argc, char **argv) {
    if (!strcmp(argv[1], "ab.cacbc")) FORM = 1; else if (!strcmp(argv[1], "aba.bcac")) FORM = 2; else return 2;
    LMAX = atoi(argv[2]); LS = atoi(argv[3]); NPRE = atoi(argv[4]); maxout = atoi(argv[5]); K = 3; uni = getenv("UNI") ? atoi(getenv("UNI")) : 0;
    int lmin = getenv("LMIN") ? atoi(getenv("LMIN")) : 1;
    PW[0] = 1; for (int i = 1; i <= MAXD; i++) PW[i] = mulmod(PW[i - 1], B0);
    tinit(&T, 22); tinit(&E, 22);
    const char *src = getenv("SRCW"); int L = strlen(src); for (const char *p = src; *p; p++) if (*p - '0' + 1 > S) S = *p - '0' + 1;
    for (int l = 2; l <= LS; l++) for (int i = 0; i + l <= L && i < 3000; i++) { int dup = 0;
        for (int j = 0; j < NSW && !dup; j++) if (SWL[j] == l) { int same = 1; for (int t = 0; t < l; t++) if (SW[j][t] != src[i + t] - '0') { same = 0; break; } if (same) dup = 1; }
        if (!dup) { SW[NSW] = malloc(l * sizeof(int)); for (int t = 0; t < l; t++) SW[NSW][t] = src[i + t] - '0'; SWL[NSW++] = l; } }
    for (int l = lmin; l <= LMAX; l++) { long tot = 1; for (int i = 0; i < l; i++) tot *= 3;
        for (long c = 0; c < tot; c++) { long v = c; int y[16]; for (int i = l - 1; i >= 0; i--) { y[i] = v % 3; v /= 3; }
            if (avoids(y, l)) { memcpy(cand[nc], y, l * sizeof(int)); cl[nc++] = l; } } }
    fprintf(stderr, "S=%d candidates %d source factors %d\n", S, nc, NSW);
    choose(0);
    fprintf(stderr, "done found %d\n", found);
    return 0;
}
