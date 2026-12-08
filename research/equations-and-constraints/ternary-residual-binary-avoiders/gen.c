/* Search for a synchronizing q-uniform morphism h: {0,1,2}* -> {0,1}* such that
   h(w) is (beta+, n)-free and avoids pattern P for every alpha+-free source word w of
   length <= ELL (depth-first construction of h(0)h(1)h(2), pruning on suffixes),
   in the manner of Ochem (2006, sec. 2). Output is a candidate only; cert.c decides.

   usage: gen PATTERN Q NUM DEN N ELL SEED NODECAP
   beta = NUM/DEN. Variable bounds come from bounds.h (squares and Lemma 3.1). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "common.h"

static int Q, ELL;
static char H[6 * 512];          /* h(0)h(1)h(2) as '0'/'1' */
static int len;                  /* letters of H defined */
static char dws[200000][16];
static int nd;
static long nodes, cap;

/* all alpha+-free source words (SRC="S AN AD", default 3 7 4) of length 1..ELL */
static char cur[64];
static void enum_dej(int l) {
    if (l > 0) { memcpy(dws[nd], cur, l); dws[nd][l] = 0; nd++; if (nd >= 200000) { fprintf(stderr, "too many\n"); exit(1);} }
    if (l == ELL) return;
    for (char c = '0'; c < '0' + S; c++) { cur[l] = c; if (dej_suffix_ok(cur, l + 1)) enum_dej(l + 1); }
}

/* check the image of w truncated to the defined prefix of the last letter */
static char buf[64 * 512];
/* environment SRC="S AN AD" selects the source alphabet and alpha */
static int check_node(void) {
    if (len == 0) return 1;
    int full = len / Q, part = len % Q;
    int curL = part ? full : full - 1;   /* the letter whose image just grew */
    int curpart = part ? part : Q;
    for (int i = 0; i < nd; i++) {
        const char *w = dws[i]; int l = strlen(w), ok = 1, mid = 0;
        for (int j = 0; j < l; j++) if (w[j] - '0' > curL) { ok = 0; break; }
        if (!ok) continue;
        for (int j = 0; j < l - 1; j++) if (w[j] - '0' == curL) mid = 1;
        int last = (w[l - 1] - '0' == curL);
        if (part) { if (mid || !last) continue; }   /* partial letter only at the end */
        else if (!mid && !last) continue;           /* already checked earlier */
        int N = 0;
        for (int j = 0; j < l - 1; j++) { memcpy(buf + N, H + (w[j] - '0') * Q, Q); N += Q; }
        memcpy(buf + N, H + (w[l - 1] - '0') * Q, last ? curpart : Q); N += last ? curpart : Q;
        if (mid) {
            for (int e = 1; e <= N; e++) if (!free_suffix_ok(buf, e) || pat_suffix_occurs(buf, e)) return 0;
        } else {
            if (!free_suffix_ok(buf, N) || pat_suffix_occurs(buf, N)) return 0;
        }
    }
    return 1;
}

static int dfs(void) {
    if (++nodes > cap) return -1;
    if (len == S * Q) {
        if (!synchronizing(H, Q)) return 0;
        return 1;
    }
    int first = rand() & 1;
    for (int t = 0; t < 2; t++) {
        H[len++] = (char)('0' + (first ^ t));
        if (check_node()) { int r = dfs(); if (r) return r; }
        len--;
    }
    return 0;
}

int main(int argc, char **argv) {
    { const char *e = getenv("SRC"); if (e) sscanf(e, "%d %d %d", &S, &AN, &AD); }  /* source alphabet size and alpha = AN/AD */
    if (argc < 9) { fprintf(stderr, "usage\n"); return 2; }
    set_pattern(argv[1]); Q = atoi(argv[2]);
    set_beta(atoi(argv[3]), atoi(argv[4]), atoi(argv[5]));
    ELL = atoi(argv[6]); srand(atoi(argv[7])); cap = atol(argv[8]);
    if (!compute_bounds(400)) { printf("UNBOUNDED %s\n", argv[1]); return 0; }
    enum_dej(0);
    int r = dfs();
    if (r == 1) {
        printf("FOUND %s q=%d beta=%s/%s n=%s ell=%d nodes=%ld\n", argv[1], Q, argv[3], argv[4], argv[5], ELL, nodes);
        for (int c = 0; c < S; c++) printf("%.*s\n", Q, H + c * Q);
    } else printf("%s %s q=%d nodes=%ld\n", r < 0 ? "CAP" : "NONE", argv[1], Q, nodes);
    return 0;
}
