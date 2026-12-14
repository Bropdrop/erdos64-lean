// Unit joins on a shortest balanced circuit of selected faces.
// Adapted from boundary029/lifts/check.cpp. The exterior conditions here
// distinguish selected neighbors from mandatory unselected wide partners.
// See README.md for geometry, completeness, and interpretation of the output.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using ll = long long;
int m, w[9], d[9], e[9], b, all, L[256], ch[256];
ll patterns, empty0, raw;
int bit(int x, int i) { return x >> i & 1; }
void init() {
    for (int i = 0; i < m; i++)
        e[i] = 10 - w[i] - w[(i + m - 1) % m] - d[i];
    for (int x = 0; x <= all; x++) {
        L[x] = ch[x] = 0;
        for (int i = 0; i < m; i++) {
            L[x] += bit(x, i) ? e[i] : d[i];
            ch[x] += bit(x, i) ? w[i] : 0;
        }
    }
}
int ct;
int length(int x) { return L[x] + ch[x ^ (x >> 1) ^ ((x & 1) << (m - 1)) ^ b]; }
bool hit(int l) { return l <= 10 || l == 16 || l == 32 || l == 64; }
int nexti(int i) { return (i + 1) % m; }
int prev(int i) { return (i + m - 1) % m; }
int A[8], B[8]; // long flag at inlet and outlet of face i when sharing only middle
int fixs, pat;
ll cnt0, cnt1, cnt2, cnt_f;
// The bounds are 8*8 original vertices and at most six new vertices.
using Mask = __uint128_t;
int I, J, X, Y, K;
ll selected;

struct Graph {
    int n = 0, g[80][3], deg[80] = {}, f[80] = {};
    void add(int a, int c) {
        if (a == c || a < 0 || c < 0 || a >= 80 || c >= 80) abort();
        for (int i = 0; i < deg[a]; i++)
            if (g[a][i] == c) return;
        if (deg[a] == 3 || deg[c] == 3) abort();
        g[a][deg[a]++] = c;
        g[c][deg[c]++] = a;
    }
    int count;
    bool visit(int z, int x, int t, Mask seen) {
        for (int j = 0; j < deg[x]; j++) {
            int v = g[x][j];
            if (v == z) {
                if (t > 2 && (t < 10 || t == 16 || t == 32 || (t == 10 && ++count > 2 * m)))
                    return false;
            } else if (v > z && !(seen >> v & 1) && t < 32) {
                if (!visit(z, v, t + 1, seen | (Mask(1) << v))) return false;
            }
        }
        return true;
    }
    bool ok() {
        count = 0;
        for (int i = 0; i < n; i++)
            if (!visit(i, i, 1, Mask(1) << i)) return false;
        if (count != 2 * m) abort();
        return true;
    }
};

Mask pow2(int i) { return Mask(1) << i; }
struct Site {
    int x, y, r, mask;
    Mask pts;
};
// Test one new path against all old simple routes. "ten" is true
// if the allowance of one ten-cycle has already been consumed.
bool paths(Graph &g, int x, int y, int len, Mask seen, bool &ten) {
    if (x == y) {
        if (len < 10 || len == 16 || len == 32 || (len == 10 && ten)) return false;
        if (len == 10) ten = true;
        return true;
    }
    if (len >= 32) return true;
    for (int j = 0; j < g.deg[x]; j++) {
        int z = g.g[x][j];
        Mask t = pow2(z);
        if (!(t & seen) && !paths(g, z, y, len + 1, seen | t, ten)) return false;
    }
    return true;
}
bool pairable(Graph &g, const Site &p, const Site &q) {
    if ((p.mask & q.mask) || (p.pts & q.pts)) return false;
    // Join p.x to u, p.y to v.
    for (int u : {q.x, q.y})
        for (int l = 1; l < 10 - p.r - q.r; l++) {
            int v = u ^ q.x ^ q.y;
            bool ten = true;
            if (!paths(g, p.x, u, l, pow2(p.x), ten)) continue;
            int a = p.x;
            int old = g.n;
            for (int j = 1; j < l; j++) {
                g.deg[g.n] = 0;
                g.add(a, g.n);
                a = g.n++;
            }
            g.add(a, u);
            ten = false;
            bool ok = paths(g, p.y, v, 10 - p.r - q.r - l, pow2(p.y), ten);
            g.n = old;
            g.deg[p.x]--;
            g.deg[u]--;
            if (ok) return true;
        }
    return false;
}
bool solve(Graph &g) {
    vector<Site> sites;

    auto take = [&](int x, int y, int v, int u) {
        bool wide = v != -1;
        int l = wide ? 3 : 1;
        if (y <= x || g.deg[y] != 2) return;
        Mask pts = pow2(x) | pow2(y);
        int mask = g.f[x] | g.f[y];
        if (wide) {
            if (!(g.f[x] & g.f[v] & g.f[u] & g.f[y])) return;
            if ((g.f[x] & g.f[v]) != g.f[x] || (g.f[y] & g.f[u]) != g.f[y]) return;
            if ((g.f[v] ^ g.f[u]) & ~mask) return;
            mask |= g.f[u] | g.f[v];
            pts |= pow2(v) | pow2(u);
            if (__builtin_popcount(g.f[v]) >= 3 || __builtin_popcount(g.f[u]) >= 3) return;
        } else if (g.f[x] != g.f[y])
            return;
        sites.push_back({x, y, l, mask, pts});
    };
    for (int x = 0; x < g.n; x++) {
        if (g.deg[x] != 2) continue;
        for (int i = 0; i < 2; i++) {
            int v = g.g[x][i];
            take(x, v, -1, -1);
            for (int j = 0; j < g.deg[v]; j++) {
                int u = g.g[v][j];
                if (u == x) continue;
                for (int k = 0; k < g.deg[u]; k++) {
                    int y = g.g[u][k];
                    if (y != v) take(x, y, v, u);
                }
            }
        }
    }

    // At a position without a chord there is at least one more selected
    // neighbor. It has only unit contacts, at most two on the circuit.
    int needed = K == 0 ? all : all ^ (1 << I) ^ (1 << J);
    int have = 0;
    for (int f = 0; f < m; f++) {
        if (!bit(needed, f) || bit(have, f)) continue;
        for (const Site &p : sites) {
            if (p.r != 1 || p.mask != (1 << f)) continue;
            bool ten = false;
            if (paths(g, p.x, p.y, 9, pow2(p.x), ten)) {
                have |= p.mask;
                break;
            }
            for (const Site &q : sites) {
                if (q.r == 1 && pairable(g, p, q)) {
                    have |= p.mask | q.mask;
                    break;
                }
            }
            if (bit(have, f)) break;
        }
        if (!bit(have, f)) return false;
    }
    selected++;

    // Every even gap requires a wide run at one end. Its second wide
    // face is unselected, so allow arbitrarily many other core contacts.
    auto partner = [&](auto &&self, int start, int pos, int len, int used) -> bool {
        bool ten = false;
        if (paths(g, start, pos, len, pow2(start), ten)) return true;
        for (const Site &q : sites) {
            if ((q.mask & used) || q.r + 2 > len) continue;
            for (int y : {q.x, q.y}) {
                int z = q.x ^ q.y ^ y;
                for (int l = 1; l + q.r < len; l++) {
                    bool forbid = true;
                    if (!paths(g, pos, y, l, pow2(pos), forbid)) continue;
                    int oldn = g.n;
                    int a = pos;
                    for (int j = 1; j < l; j++) {
                        g.deg[g.n] = 0;
                        g.add(a, g.n);
                        a = g.n++;
                    }
                    g.add(a, y);
                    bool ok = self(self, start, z, len - l - q.r, used | q.mask);
                    g.n = oldn;
                    g.deg[pos]--;
                    g.deg[y]--;
                    if (ok) return true;
                }
            }
        }
        return false;
    };
    for (int i = 0; i < m; i++) {
        if (d[i] % 2) continue;
        bool ok = false;
        for (const Site &p : sites) {
            if (p.r != 3) continue;
            if (p.mask != ((1 << i) | (1 << prev(i))) &&
                p.mask != ((1 << i) | (1 << nexti(i)))) continue;
            if (!bit(g.f[p.x], i)) continue;
            if (partner(partner, p.x, p.y, 7, p.mask)) {
                ok = true;
                break;
            }
        }
        if (!ok) return false;
    }
    return true;
}
int Q[8][4], P[8][2][8], N; // contact vertices; arc vertices
void base() {
    N = 0;
    for (int i = 0; i < m; i++)
        for (int j = 0; j <= w[i]; j++)
            Q[i][j] = N++;
    for (int i = 0; i < m; i++)
        for (int a : {0, 1}) {
            int h = prev(i), l = a ? e[i] : d[i], *p = P[i][a];
            p[0] = Q[h][w[h] * (a ^ bit(b, h))];
            for (int j = 1; j < l; j++)
                p[j] = N++;
            p[l] = Q[i][w[i] * a];
        }
}
set<array<int, 4>> seen;
void trycase(int *left, int *right, int a,
             int c) { // map left (on face I) to right path of K edges
    ++cnt0;
    int h[80];
    for (int i = 0; i < N; i++)
        h[i] = i;
    if (K) {
        // color parity using color of start of each outgoing edge
        int tx = 0;
        for (int i = I; i != J; i = nexti(i))
            tx ^= bit(b, i) ^ (d[nexti(i)] & 1);
        int delta = (X ^ (a ? e[I] : d[I]) ^ a ^ tx) & 1;
        int other = (Y ^ (c ? e[J] : d[J]) ^ c) & 1;
        int rev = delta ^ other ^ 1;
        for (int j = 0; j <= K; j++)
            h[left[j]] = right[rev ? K - j : j];
    }
    array<int, 4> key{};
    if (K) key = {left[0], left[K], h[left[0]], h[left[K]]};
    if (!seen.insert(key).second) return;
    Graph g;
    g.n = N;
    for (int i = 0; i < m; i++) {
        auto push = [&](int *p, int l) {
            for (int j = 0; j < l; j++)
                g.add(h[p[j]], h[p[j + 1]]);
            for (int j = 0; j <= l; j++)
                g.f[h[p[j]]] |= 1 << i;
        };
        push(Q[i], w[i]);
        push(Q[prev(i)], w[prev(i)]);
        push(P[i][0], d[i]);
        push(P[i][1], e[i]);
    }
    if (!g.ok()) return;
    ++cnt1;
    if (!solve(g)) return;
    ++cnt2;
}
// Complete mixed contacts. Try all positions of the possible shortcut.
void assign(int i) {
    if (i < m) {
        for (int a = 0; a <= int(w[prev(i)] == 1); a++)
            for (int c = 0; c <= int(w[i] == 1); c++) {
                if ((d[i] - a - c) % 2 != 1 || (i && a && B[i - 1]) ||
                    (i == m - 1 && c && A[0]))
                    continue;
                A[i] = a;
                B[i] = c;
                assign(i + 1);
            }
        return;
    }
    cnt_f++;
    base();
    if (!ct) {
        K = 0;
        trycase(nullptr, nullptr, 0, 0);
    }
    for (I = 0; I < m; I++)
        if (bit(fixs, I))
            for (int a : {0, 1}) {
                if (ct && bit(pat, I) != a) continue;
                int l = a ? e[I] : d[I];
                for (int f = A[I] + 1; f < l - B[I]; f += 2)
                    for (int size : {1, 3})
                        if (f + size < l - B[I]) {
                            for (J = I + 2; J < m - (I == 0); J++)
                                if (bit(fixs, J))
                                    for (int c : {0, 1}) {
                                        if (ct && bit(pat, J) != c) continue;
                                        int r = c ? e[J] : d[J];
                                        for (int p = A[J] + 1; p < r - B[J]; p += 2)
                                            for (int z : {1, 3})
                                                if (p + z < r - B[J]) {

                                                    if (size == 3 && z == 3) continue;
                                                    X = f + (size > z);
                                                    Y = p + (z > size);
                                                    K = min(z, size);
                                                    trycase(P[I][a] + X, P[J][c] + Y, a, c);
                                                }
                                    }
                        }
            }
}
// All direct hits must be blocked by the same contact.
void test() {
    int a = all, r = 0;
    ct = 0;
    patterns++;
    for (int x = 0; x <= all; x++) {
        int l = length(x);
        if (hit(l)) {
            a &= x;
            r |= x;
            ct++;
            if (a == 0 && r == all) return;
        }
    }
    if (!ct) empty0++;
    fixs = a | (all ^ r);
    pat = a;
    seen.clear();
    assign(0);
}
// Dihedral reduction is only on the alternating word of lengths and widths.
void gen(int i) {
    if (i < m) {
        for (d[i] = 1; d[i] <= (10 - w[i] - w[(i + m - 1) % m]) / 2; d[i]++)
            gen(i + 1);
        return;
    }
    for (int j = 0; j < m; j++)
        for (int t : {1, -1}) {
            for (int k = 0; k < m; k++) {
                int h = (j + t * k + m) % m;
                int x = d[k] * 4 + w[k], y = d[h] * 4 + w[(h + (t == 1 ? 0 : m - 1)) % m];
                if (y < x) return;
                if (y > x) break;
            }
        }
    raw++;
    init();
    for (b = 0; b <= all; b++)
        if (length(0) % 2 == 0) test();
}
int main(int argc, char **argv) {
    if (argc > 2) return 2;
    int at = argc == 2 ? atoi(argv[1]) : 0;
    if (argc == 2 && (at < 5 || at > 8)) return 2;
    for (m = 5; m <= 8; m++) {
        if (at && m != at) continue;
        all = (1 << m) - 1;
        patterns = empty0 = raw = cnt0 = cnt1 = cnt2 = cnt_f = 0;
        selected = 0;
        for (int i = 0; i < m; i++) w[i] = 1;
        gen(0);
        cout << "order " << m << " words " << raw << " patterns " << patterns
             << " without direct hit " << empty0 << " flag assignments " << cnt_f
             << " placements before deduplication " << cnt0 << " cores " << cnt1
             << " selected extensions " << selected << " unselected extensions " << cnt2
             << endl;
        if (cnt2) return 1;
    }
}
