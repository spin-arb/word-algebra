/* naive.c: independent recount of SYM=1 ternary avoider subtrees for a formula F1.F2
   (vars a..c), written for the integration re-check without reference to ftree*.c.
   Definition: w encounters F1.F2 iff some non-erasing h has h(F1), h(F2) both factors of w.
   Since a parent avoids, a child w (length n) encounters iff some witness uses a factor ending
   at n: (A) an F2 occurrence ending at n whose F1 image is a factor anywhere, or (B) an F1
   occurrence ending at n extendable to an F2 occurrence anywhere. Both found by plain
   recursion over variable lengths with letter-by-letter comparison.
   usage: naive F1.F2 MODE ARG  ; MODE split D  -> nodes of depth<D (empty word included) and prefixes
                                  MODE prefix W -> nodes of the subtree at W (W included), maxlen */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char w[512]; static int n;
static const char *F1, *F2; static int l1, l2;
static int hs[3], hl[3]; /* start, length of each variable's image; hl=0 unassigned */
static int eqs(int s, int t, int l) { return memcmp(w + s, w + t, l) == 0; }
static int factor_img(const char *f, int lf) { /* is h(f) a factor of w ? */
    int L = 0; for (int i = 0; i < lf; i++) L += hl[f[i] - 'a'];
    for (int s = 0; s + L <= n; s++) { int p = s, ok = 1;
        for (int i = 0; i < lf && ok; i++) { int v = f[i] - 'a'; ok = eqs(p, hs[v], hl[v]); p += hl[v]; }
        if (ok) return 1; }
    return 0;
}
/* match fragment f from index i at position p; need_end: occurrence must end at n; then call k */
static int (*cont)(void);
static int match(const char *f, int lf, int i, int p, int need_end) {
    if (i == lf) return (!need_end || p == n) ? cont() : 0;
    int v = f[i] - 'a';
    if (hl[v]) { if (p + hl[v] <= n && eqs(p, hs[v], hl[v])) return match(f, lf, i + 1, p + hl[v], need_end); return 0; }
    for (int L = 1; p + L <= n; L++) { hs[v] = p; hl[v] = L; if (match(f, lf, i + 1, p + L, need_end)) { hl[v] = 0; return 1; } }
    hl[v] = 0; return 0;
}
static int contA(void) { return factor_img(F1, l1); }
static int contB2(void) { return 1; }
static int contB(void) { /* F1 occurrence ending at n assigned; find F2 anywhere */
    int sh[3], sl[3]; memcpy(sh, hs, sizeof sh); memcpy(sl, hl, sizeof sl);
    int (*old)(void) = cont; cont = contB2; int r = 0;
    for (int s = 0; s < n && !r; s++) r = match(F2, l2, 0, s, 0);
    cont = old; memcpy(hs, sh, sizeof sh); memcpy(hl, sl, sizeof sl); return r;
}
static int encounters_new(void) {
    memset(hl, 0, sizeof hl); cont = contA;
    for (int s = 0; s < n; s++) if (match(F2, l2, 0, s, 1)) return 1;
    memset(hl, 0, sizeof hl); cont = contB;
    for (int s = 0; s < n; s++) if (match(F1, l1, 0, s, 1)) return 1;
    return 0;
}
static long long nodes; static int maxlen, D; static char best[512];
static void dfs(int split) {
    nodes++; if (n > maxlen) { maxlen = n; memcpy(best, w, n); }
    if (split && n == D) { nodes--; printf("PREFIX %.*s\n", n, w); return; }
    int um = -1; for (int i = 0; i < n; i++) if (w[i] - '0' > um) um = w[i] - '0';
    for (int c = 0; c < 3 && c <= um + 1; c++) { w[n++] = '0' + c; if (!encounters_new()) dfs(split); n--; }
}
int main(int argc, char **argv) {
    static char buf[64]; strcpy(buf, argv[1]); char *dot = strchr(buf, '.'); *dot = 0; F1 = buf; F2 = dot + 1; l1 = strlen(F1); l2 = strlen(F2);
    if (!strcmp(argv[2], "split")) { D = atoi(argv[3]); n = 0; dfs(1); printf("TOP %s nodes_below_depth %d = %lld\n", argv[1], D, nodes); }
    else { const char *x = argv[3]; n = 0;
        for (int i = 0; x[i]; i++) { w[n++] = x[i]; if (encounters_new()) { printf("%s %s deadprefix\n", argv[1], x); return 0; } }
        dfs(0); printf("%s %s %lld %d %.*s\n", argv[1], x, nodes, maxlen, maxlen, best); }
    return 0;
}
