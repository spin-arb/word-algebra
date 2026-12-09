/* Fast linear-time offline suffix automaton for overlapping and non-overlapping
 * s-factorisations (Crochemore factorisation) of words over alphabets of size <= 16.
 * Cross-checked against quadratic brute force in check.py (K3).
 */
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define ALPHA 16

typedef struct {
    int next[ALPHA];
    int link;
    int len;
    int first_end;
} State;

static int build_sam(const char *w, int n, const int char_map[256], State **out_st) {
    int cap = 2 * n + 2;
    State *st = (State *)malloc((size_t)cap * sizeof(State));
    if (!st) return -1;
    for (int a = 0; a < ALPHA; a++) st[0].next[a] = -1;
    st[0].link = -1;
    st[0].len = 0;
    st[0].first_end = 0;
    int sz = 1;
    int last = 0;

    for (int i = 0; i < n; i++) {
        int c = char_map[(unsigned char)w[i]];
        int cur = sz++;
        for (int a = 0; a < ALPHA; a++) st[cur].next[a] = -1;
        st[cur].len = st[last].len + 1;
        st[cur].first_end = i + 1;
        int p = last;
        while (p != -1 && st[p].next[c] == -1) {
            st[p].next[c] = cur;
            p = st[p].link;
        }
        if (p == -1) {
            st[cur].link = 0;
        } else {
            int q = st[p].next[c];
            if (st[p].len + 1 == st[q].len) {
                st[cur].link = q;
            } else {
                int clone = sz++;
                memcpy(st[clone].next, st[q].next, sizeof(st[q].next));
                st[clone].len = st[p].len + 1;
                st[clone].link = st[q].link;
                st[clone].first_end = st[q].first_end;
                while (p != -1 && st[p].next[c] == q) {
                    st[p].next[c] = clone;
                    p = st[p].link;
                }
                st[q].link = clone;
                st[cur].link = clone;
            }
        }
        last = cur;
    }

    int *cnt = (int *)calloc((size_t)(n + 1), sizeof(int));
    int *order = (int *)malloc((size_t)sz * sizeof(int));
    for (int v = 0; v < sz; v++) cnt[st[v].len]++;
    for (int l = 1; l <= n; l++) cnt[l] += cnt[l - 1];
    for (int v = sz - 1; v >= 0; v--) order[--cnt[st[v].len]] = v;
    for (int idx = sz - 1; idx >= 1; idx--) {
        int v = order[idx];
        int p = st[v].link;
        if (p != -1 && st[v].first_end < st[p].first_end) {
            st[p].first_end = st[v].first_end;
        }
    }
    free(cnt);
    free(order);
    *out_st = st;
    return sz;
}

int s_factorise_c(const char *w, int n, int non_overlapping,
                  int *starts, int *ends, int *forced) {
    int char_map[256];
    for (int i = 0; i < 256; i++) char_map[i] = -1;
    int alpha_used = 0;
    for (int i = 0; i < n; i++) {
        unsigned char ch = (unsigned char)w[i];
        if (char_map[ch] == -1) {
            if (alpha_used >= ALPHA) return -2;
            char_map[ch] = alpha_used++;
        }
    }

    State *st = NULL;
    int sz = build_sam(w, n, char_map, &st);
    if (sz < 0) return -1;

    int count = 0;
    int pos = 0;
    while (pos < n) {
        int v = 0;
        int len = 0;
        int best_v = 0;
        while (pos + len < n) {
            int c = char_map[(unsigned char)w[pos + len]];
            int nxt = st[v].next[c];
            if (nxt == -1) break;
            int e = st[nxt].first_end;
            int clen = len + 1;
            int ok = non_overlapping ? (e <= pos) : (e - clen < pos);
            if (!ok) break;
            v = nxt;
            len = clen;
            best_v = v;
        }
        if (len == 0) {
            starts[count] = pos;
            ends[count] = pos + 1;
            forced[count] = 0;
            count++;
            pos += 1;
        } else {
            int e = st[best_v].first_end;
            starts[count] = pos;
            ends[count] = pos + len;
            forced[count] = (e > pos) ? 1 : 0;
            count++;
            pos += len;
        }
    }
    free(st);
    return count;
}
