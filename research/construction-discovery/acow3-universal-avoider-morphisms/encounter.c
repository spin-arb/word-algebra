/* Exact encounter test: does the word w (length L) contain h(p) for a non-erasing morphism h?
 * Backtracking over image lengths in order of first occurrence; repeated variables are checked
 * in O(1) with a longest-common-extension table lce[i][j] (L <= 4096).
 * stdin:  L  w_0 .. w_{L-1}   m  p_0 .. p_{m-1}   (pattern letters 0..v-1 in normal form)
 * stdout: "encountered start len_0 .. len_{v-1}"  or  "absent"
 * Build: cc -O2 -o encounter encounter.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int L, m, v;
static int w[4100], p[64];
static unsigned short *lce;
static int start_[16], len_[16];
static int rem_count[64][16]; /* rem_count[idx][x]: occurrences of x in p[idx..] */

#define LCE(i, j) lce[(size_t)(i) * (L + 1) + (j)]

static int rec(int idx, int pos) {
    if (idx == m) return 1;
    int x = p[idx];
    if (len_[x] > 0) {
        int l = len_[x];
        if (pos + l > L) return 0;
        if (LCE(start_[x], pos) < l) return 0;
        return rec(idx + 1, pos + l);
    }
    /* minimal remaining length: every later letter at least its bound length or 1 */
    int need = 0;
    for (int j = idx + 1; j < m; j++) need += len_[p[j]] > 0 ? len_[p[j]] : 1;
    int cnt = rem_count[idx][x];
    for (int l = 1; pos + l * cnt + need - (cnt - 1) <= L; l++) {
        start_[x] = pos;
        len_[x] = l;
        if (rec(idx + 1, pos + l)) return 1;
        len_[x] = 0;
    }
    return 0;
}

int main(void) {
    if (scanf("%d", &L) != 1 || L > 4096) return 2;
    for (int i = 0; i < L; i++) scanf("%d", &w[i]);
    scanf("%d", &m);
    v = 0;
    for (int i = 0; i < m; i++) { scanf("%d", &p[i]); if (p[i] + 1 > v) v = p[i] + 1; }
    for (int i = m - 1; i >= 0; i--)
        for (int x = 0; x < v; x++)
            rem_count[i][x] = (i + 1 < m ? rem_count[i + 1][x] : 0) + (p[i] == x);
    lce = calloc((size_t)(L + 1) * (L + 1), sizeof(unsigned short));
    for (int i = L - 1; i >= 0; i--)
        for (int j = L - 1; j >= 0; j--)
            LCE(i, j) = (w[i] == w[j]) ? LCE(i + 1, j + 1) + 1 : 0;
    for (int s = 0; s < L; s++) {
        memset(len_, 0, sizeof len_);
        if (rec(0, s)) {
            printf("encountered %d", s);
            for (int x = 0; x < v; x++) printf(" %d", len_[x]);
            printf("\n");
            return 0;
        }
    }
    printf("absent\n");
    return 0;
}
