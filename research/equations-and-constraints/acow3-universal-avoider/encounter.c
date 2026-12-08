/* Exhaustive pattern-encounter test over a finite word (compiled helper for avoider.py).
 * stdin: line 1 "N" then N integers (the word); then one pattern per line as a string of
 * letters 'a'.. (variables), terminated by EOF.
 * stdout per pattern: "<pattern> <0|1|-1> <start> <lens...>"  (1 encountered, 0 not,
 * -1 node budget exceeded = unknown). Equality of factors uses an LCP table.
 * Build: cc -O2 -o encounter encounter.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int N, *w;
static unsigned short *lcp; /* lcp[i*(N+1)+j] = longest common extension of w[i..], w[j..] */
static char pat[64];
static int P, nv, st[8], ln[8];
static long long nodes, cap;

static inline int LCP(int i, int j) { return lcp[(long)i * (N + 1) + j]; }

static int rec(int i, int pos, int minrest) {
    /* i: index in pattern; pos: current word position; minrest: minimal length of p[i..] */
    if (++nodes > cap) return -1;
    if (i == P) return 1;
    int x = pat[i] - 'a';
    if (ln[x]) {
        if (pos + ln[x] > N) return 0;
        if (LCP(st[x], pos) < ln[x]) return 0;
        int r = rec(i + 1, pos + ln[x], minrest - ln[x]);
        return r;
    }
    /* first occurrence: try every length; later occurrences of x count too */
    int cnt = 0;
    for (int k = i; k < P; k++) if (pat[k] - 'a' == x) cnt++;
    int rest_other = minrest - cnt; /* min length of the other remaining positions (x at 1) */
    for (int L = 1; pos + cnt * L + rest_other <= N; L++) {
        st[x] = pos; ln[x] = L;
        int r = rec(i + 1, pos + L, rest_other + (cnt - 1) * L);
        if (r) { if (r == 1) return 1; ln[x] = 0; return -1; }
    }
    ln[x] = 0;
    return 0;
}

int main(int argc, char **argv) {
    cap = argc > 1 ? atoll(argv[1]) : 4000000000LL;
    if (scanf("%d", &N) != 1) return 1;
    w = malloc(sizeof(int) * N);
    for (int i = 0; i < N; i++) if (scanf("%d", &w[i]) != 1) return 1;
    lcp = calloc((long)(N + 1) * (N + 1), sizeof(unsigned short));
    for (int i = N - 1; i >= 0; i--)
        for (int j = N - 1; j >= 0; j--)
            lcp[(long)i * (N + 1) + j] = (w[i] == w[j]) ? lcp[(long)(i + 1) * (N + 1) + j + 1] + 1 : 0;
    while (scanf("%63s", pat) == 1) {
        P = strlen(pat); nv = 0;
        for (int k = 0; k < P; k++) if (pat[k] - 'a' + 1 > nv) nv = pat[k] - 'a' + 1;
        int res = 0, s;
        nodes = 0;
        for (s = 0; s < N && res == 0; s++) {
            memset(ln, 0, sizeof ln);
            res = rec(0, s, P);
        }
        if (res == 1) {
            printf("%s 1 %d", pat, s - 1);
            for (int x = 0; x < nv; x++) printf(" %d", ln[x]);
            printf("\n");
        } else printf("%s %d %lld\n", pat, res, nodes);
        fflush(stdout);
    }
    return 0;
}
