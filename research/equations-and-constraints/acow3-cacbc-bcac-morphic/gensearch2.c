/* Copy of the parent gensearch.c with three lines changed so that it runs against the final
   ftree2.c: lastv is set, and the PB table is initialised and reset.  The committed parent
   gensearch.c, compiled against the committed ftree2.c, dereferences the uninitialised PB
   table and segfaults (exit 139) on every input tried here. */
/* Screening (evidence only): q-uniform morphisms h:{0..S-1}->{0,1,2}^q such that h(w) avoids
   formula F for every factor w of length <= LS of the source prefix SRCW (S = its alphabet size), found by depth-first choice of
   h(0), h(1), h(2) (Ochem's generator idea), then screened on h(SRCW) (a square-free source
   prefix, e.g. vtm) of length NPRE.  usage: SRCW=... gensearch F Q LS NPRE MAXOUT */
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
static int avoids(const int *x, int m) {
    tundo(&T, 0); tundo(&P, 0); tundo(&PB, 0); n = 0; HP[0] = 0;
    for (int i = 0; i < m; i++) if (!append_ok(x[i])) return 0;
    return 1;
}
static int S = 0; static int q, LS, NPRE, maxout, found;
static int img[8][64], cand[1 << 16][16], nc;
static int sw[64][16], swl[64], nsw;   /* square-free source words (letters < 3) */
static int sqfree(const int *x, int m) { for (int p = 1; 2 * p <= m; p++) if (!memcmp(x + m - 2 * p, x + m - p, p * sizeof(int))) return 0; return 1; }
static int *SW[200000]; static int SWL[200000], NSW;
static void gen_sw_unused(int *x, int m) { if (m >= 2) { SW[NSW] = malloc(m * sizeof(int)); memcpy(SW[NSW], x, m * sizeof(int)); SWL[NSW++] = m; } if (m == LS) return; for (int c = 0; c < 3; c++) { x[m] = c; if (sqfree(x, m + 1)) gen_sw(x, m + 1); } }
static int ok_upto(int k) {   /* all source words using letters < k */
    static int y[4096];
    for (int i = 0; i < NSW; i++) { int use = 1; for (int j = 0; j < SWL[i]; j++) if (SW[i][j] >= k) { use = 0; break; } if (!use) continue;
        int m = 0; for (int j = 0; j < SWL[i]; j++) for (int t = 0; t < q; t++) y[m++] = img[SW[i][j]][t];
        if (!avoids(y, m)) return 0; }
    return 1;
}
static void choose(int k) {
    if (found >= maxout) return;
    if (k == S) {
        static int y[MAXD]; const char *s = getenv("SRCW"); int m = 0;
        for (const char *p = s; *p && m < NPRE; p++) for (int t = 0; t < q && m < NPRE; t++) y[m++] = img[*p - '0'][t];
        tundo(&T, 0); tundo(&P, 0); tundo(&PB, 0); n = 0; HP[0] = 0; int i = 0; while (i < m && append_ok(y[i])) i++;
        printf("q=%d h=", q); for (int a = 0; a < S; a++) { for (int t = 0; t < q; t++) putchar('0' + img[a][t]); putchar(a < S - 1 ? ',' : ' '); }
        printf("source-prefix %d/%d%s\n", i, m, i == m ? " AVOIDS" : ""); fflush(stdout); if (i == m) found++;
        return;
    }
    for (int c = 0; c < nc; c++) {
        if (k == 0 && cand[c][0] != 0) continue;   /* symmetry: h(0) starts with 0 */
        int dup = 0; for (int a = 0; a < k; a++) if (!memcmp(img[a], cand[c], q * sizeof(int))) dup = 1; if (dup) continue;
        memcpy(img[k], cand[c], q * sizeof(int));
        if (ok_upto(k + 1)) choose(k + 1);
        if (found >= maxout) return;
    }
}
int main(int argc, char **argv) {
    setup(argv[1]); q = atoi(argv[2]); LS = atoi(argv[3]); NPRE = atoi(argv[4]); maxout = atoi(argv[5]); K = 3;
    PW[0] = 1; for (int i = 1; i <= MAXD; i++) PW[i] = mulmod(PW[i - 1], B);
    tinit(&T, 22); tinit(&P, 20); tinit(&PB, 20);
    { const char *src = getenv("SRCW"); int L = strlen(src); for (const char *p = src; *p; p++) if (*p - '0' + 1 > S) S = *p - '0' + 1;
      for (int l = 2; l <= LS; l++) for (int i = 0; i + l <= L && i < 3000; i++) { int dup = 0;
        for (int j = 0; j < NSW && !dup; j++) if (SWL[j] == l) { int same = 1; for (int t = 0; t < l; t++) if (SW[j][t] != src[i + t] - '0') { same = 0; break; } if (same) dup = 1; }
        if (!dup) { SW[NSW] = malloc(l * sizeof(int)); for (int t = 0; t < l; t++) SW[NSW][t] = src[i + t] - '0'; SWL[NSW++] = l; } } }
    long tot = 1; for (int i = 0; i < q; i++) tot *= 3;
    for (long c = 0; c < tot; c++) { long v = c; int y[16]; for (int i = q - 1; i >= 0; i--) { y[i] = v % 3; v /= 3; } if (avoids(y, q)) { memcpy(cand[nc++], y, q * sizeof(int)); } }
    fprintf(stderr, "q=%d S=%d candidates %d source factors %d\n", q, S, nc, NSW);
    choose(0);
    return 0;
}
