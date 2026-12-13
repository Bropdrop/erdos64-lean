// Tests a balanced square with one possible extra identification.
// All bit shifts concern positive costs. The maximum total is 8*13.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <utility>
#include <vector>
using namespace std;
using V = __uint128_t;
V bit(int i) { return V(1) << i; }
V target = bit(16) | bit(32) | bit(64);
using Key = pair<V, V>;
struct Pos {
    int w, x, y;
};
using Out = set<Key>;
Out dp[15][5][4][5];
vector<Pos> p;
int m, start;
long long parents, residue, remaining;
bool hit(V x, V y) {
    if ((x & bit(64)) && (y & 1))
        return true;
    uint64_t v = x;
    while (v) {
        if ((target >> __builtin_ctzll(v)) & y)
            return true;
        v &= v - 1;
    }
    return false;
}
int count(int i) {
    int t = 0;
    for (int j = 1; j <= i; j++)
        t += p[j].w == 1;
    return t;
}

long long trial, exterior;
void reject_core(int n, int adj[][3], int deg[], int u[][4]) {
    if (n > 110)
        abort();
    int ten = 0;
    auto dfs = [&](auto &&self, int r, int v, int l, V seen) -> bool {
        for (int j = 0; j < deg[v]; j++) {
            int x = adj[v][j];
            if (x == r && l >= 3) {
                if (l < 10 || l == 16 || l == 32 || (l == 10 && ++ten > 2 * m))
                    return true;
            } else if (x > r && !(seen & bit(x)) && l < 32 &&
                       self(self, r, x, l + 1, seen | bit(x)))
                return true;
        }
        return false;
    };
    ++trial;
    for (int i = 0; i < n; i++)
        if (dfs(dfs, i, i, 1, bit(i)))
            return;
    // A forced narrow partner must have an admissible first gap.
    ++exterior;
    for (int h = 0; h < m; h++)
        if (p[h].w == 3 && deg[u[h][1]] == 2 && deg[u[h][2]] == 2) {
            int left = u[h][1], right = u[h][2];
            auto single = [&](auto &&self, int v, int l, V seen) -> bool {
                if (v == right)
                    return l == 23 || l == 55;
                if (l == 55)
                    return false;
                for (int j = 0; j < deg[v]; j++) {
                    int x = adj[v][j];
                    if (!(seen & bit(x)) && self(self, x, l + 1, seen | bit(x)))
                        return true;
                }
                return false;
            };
            if (!single(single, left, 0, bit(left)))
                continue;
            bool gap = false;
            for (int root : {left, right}) {
                uint32_t z[110]{};
                auto filled = [&](auto &&self, int v, int l, V seen) -> void {
                    z[v] |= 1U << l;
                    if (l == 31)
                        return;
                    for (int j = 0; j < deg[v]; j++) {
                        int x = adj[v][j];
                        if (!(seen & bit(x)))
                            self(self, x, l + 1, seen | bit(x));
                    }
                };
                filled(filled, root, 0, bit(root));
                for (int k = 0; k < n; k++)
                    if (deg[k] == 2 && k != left && k != right)
                        for (int d = 1; d <= 4; d++)
                            if (!(z[k] & ((1u << (32 - d)) | (1u << (16 - d)) |
                                          ((1u << (11 - d)) - 1))))
                                gap = true;
            }
            if (!gap)
                return;
        }
    abort();
}

#ifndef WIDE_TEST
void test_graph(int tw, int pos, bool A, bool B) {
    int u[15][4], path[15][2][9], n = 0;
    vector<pair<int, int>> edges;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j <= p[i].w; j++) {
            u[i][j] = n++;
            if (j)
                edges.push_back({u[i][j - 1], u[i][j]});
        }
    }
    for (int i = 0; i < m; i++)
        for (int k = 0; k < 2; k++) {
            int l = k ? p[i].y : p[i].x;
            int j = (i + 1) % m;
            path[i][k][0] = u[i][p[i].w * (k ^ (!i ? tw : 0))];
            for (int h = 1; h <= l; h++) {
                path[i][k][h] = (h == l ? u[j][p[j].w * k] : n++);
                edges.push_back({path[i][k][h - 1], path[i][k][h]});
            }
        }
    auto glue = [&](int a, int b, int c, int d) {
        int adj[110][3]{}, deg[110]{};
        for (auto [x, y] : edges) {
            if ((x == c && y == d) || (x == d && y == c))
                continue;
            x = x == c ? a : (x == d ? b : x);
            y = y == c ? a : (y == d ? b : y);
            if (deg[x] >= 3 || deg[y] >= 3)
                abort();
            adj[x][deg[x]++] = y;
            adj[y][deg[y]++] = x;
        }
        reject_core(n, adj, deg, u);
    };
    for (int r = 1; r + 1 < p[0].y; r++) {
        int a = path[0][1][r], b = path[0][1][r + 1];
        auto both = [&](int c, int d) {
            glue(a, b, c, d);
            glue(a, b, d, c);
        };
        if (p[pos].w == 3)
            both(u[pos][1], u[pos][2]);
        for (int k = 0; k < 2; k++) {
            if ((k ? A : B))
                continue;
            int l = k ? p[pos].y : p[pos].x;
            for (int j = 1; j + 1 < l; j++)
                both(path[pos][k][j], path[pos][k][j + 1]);
        }
    }
}

// The first test fixed choice zero. Now use choice one and
// require avoidance at the other end of the diagonal.
void inspect(int tw) {
    ++parents;
    V R[15][2];
    R[m][0] = bit(tw ? 0 : start);
    R[m][1] = bit(tw ? start : 0);
    for (int j = m - 1; j >= 1; j--) {
        auto [a, x, y] = p[j];
        V X = R[j + 1][0] << x, Y = R[j + 1][1] << y;
        R[j][0] = X | Y << a;
        R[j][1] = Y | X << a;
    }
    V u = 0, v = bit(p[0].y);
    for (int i = 1; i < m; i++) {
        auto [a, x, y] = p[i];
        V X = (u | v << a) << x, Y = (v | u << a) << y;
        if (count(i) == 2) {
            bool A = hit(X, R[i + 1][0]), B = hit(Y, R[i + 1][1]);
            bool bad = (x >= 3 && !B) || (y >= 3 && !A) ||
                       (a == 3 && !hit(u << x, R[i + 1][0]) && !hit(v << y, R[i + 1][1]));
            if (!A && !B)
                residue++;
            if (bad) {
                ++remaining;
                test_graph(tw, i, A, B);
            }
        }
        u = X;
        v = Y;
    }
}
#else
void inspect(int tw);
#endif
// Only states that hit for every suffix are memoized.
int f0;
bool search(int n, int units, int w, V x, V y) {
    if (n == m) {
        if (units || w != start)
            return false;
        V v = f0 ? (y | x << start) : (x | y << start);
        if (v & target)
            return false;
        inspect(f0);
        return true;
    }
    auto &d = dp[m - n][units][w][start + f0 - 1];
    auto key = Key{x, y};
    auto pos = d.find(key);
    if (pos != d.end())
        return false;
    int a = w;
    if (a == 1 && units == 0)
        return false;
    if (a != 1 && units == m - n)
        return false;
    units -= a == 1;
    bool ok = false;
    for (int b : {1, 3}) {
        if (n == m - 1 ? b != start : (b == 1 ? units == 0 : units == m - n - 1))
            continue;
        for (int i = 1; i < 10 - a - b; i++) {
            if (a == 3 && b == 3 && i == 2)
                continue;
            int j = 10 - a - b - i;
            p.push_back({a, i, j});
            int save = f0;
            f0 ^= i % 2;
            if (search(n + 1, units, b, (x | y << a) << i, (y | x << a) << j))
                ok = true;
            f0 = save;
            p.pop_back();
        }
    }
    if (!ok)
        d.insert(key);
    return ok;
}
#ifndef WIDE_TEST
int main() {
    for (m = 9; m <= 13; m++) {
        parents = residue = remaining = trial = exterior = 0;
        for (int a : {1, 3})
            for (int b : {1, 3}) {
                for (int i = 1; i <= 10 - a - b - 3; i++) {
                    if (a == 3 && b == 3 && i == 2)
                        continue;
                    start = a;
                    p = {{a, i, 10 - a - b - i}};
                    f0 = i % 2;
                    search(1, 4 - (a == 1), b, bit(i), 0);
                }
            }
        if (residue)
            abort();
        cout << "order " << m << " initial misses " << parents << " positions " << remaining
             << " glued " << trial << " exterior " << exterior << " survivors 0" << endl;
    }
}
#endif
