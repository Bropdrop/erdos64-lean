#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
// Membership of length d is encoded by bit d. Distinct graph vertices
// are also indexed by bits. See README.md for all finite ranges.
using U = uint64_t;
void require(bool ok) {
    if (!ok)
        throw logic_error("unexpected merged-block state");
}

using M = array<U, 6>;
struct Path {
    U used;
    int i, l;
};
// Paths between ordered marks. Entries 0..3 index one path by the
// two endpoint bits. Entries 4 and 5 index two disjoint paths by
// the permutation of endpoints (identity, transposition).
struct Pair {
    vector<Path> raw;
    vector<pair<int, M>> list;
    map<int, M> memo;
    void build(vector<Path> &paths, const vector<array<int, 2>> &marks) {
        raw = paths;
        map<int, M> m;
        auto add = [&](U used, int i, int d) {
            if (d >= 32)
                return;
            int mask = 0;
            for (size_t j = 0; j < marks.size(); ++j)
                if ((used >> marks[j][0] & 1) && (used >> marks[j][1] & 1))
                    mask |= 1 << j;
            m[mask][i] |= 1ULL << d;
        };
        for (auto &x : paths) {
            add(x.used, x.i, x.l);
            if (x.i < 2)
                for (auto &y : paths)
                    if (y.i >= 2 && !(x.used & y.used))
                        add(x.used | y.used, 4 + x.i, x.l + y.l);
        }
        for (auto &v : m)
            list.push_back(v);
    }
    const M &get(int mask) {
        auto [it, ok] = memo.try_emplace(mask);
        if (ok)
            for (auto &v : list)
                if (!(v.first & mask)) {
                    for (int j = 0; j < 6; j++)
                        it->second[j] |= v.second[j];
                }
        return it->second;
    }
};
struct Block {
    char name;
    int n, m;
    vector<vector<int>> g;
    vector<array<int, 2>> marks;
    vector<vector<Pair>> p;
    vector<vector<U>> returns;
    // Nontrivial paths between the two ends of a mark. The diagonal
    // records all paths; entry (i,j) avoids both vertices of mark j.
    void return_paths() {
        returns.assign(m, vector<U>(m));
        for (int i = 0; i < m; i++) {
            auto dfs = [&](auto &self, int v, int d, U seen) -> void {
                if (v == marks[i][1]) {
                    if (d > 1)
                        for (int j = 0; j < m; j++)
                            if (i == j ||
                                (!(seen >> marks[j][0] & 1) && !(seen >> marks[j][1] & 1)))
                                returns[i][j] |= U(1) << d;
                    return;
                }
                for (int w : g[v])
                    if (!(seen >> w & 1))
                        self(self, w, d + 1, seen | (U(1) << w));
            };
            dfs(dfs, marks[i][0], 0, U(1) << marks[i][0]);
        }
    }

    void read() {
        cin >> name >> n >> m;
        require(cin && n > 0 && n < 64 && m > 0 && m <= 15);
        g.resize(n);
        marks.resize(m);
        for (auto &row : g) {
            int q;
            cin >> q;
            row.resize(q);
            for (auto &v : row)
                cin >> v;
        }
        for (auto &r : marks)
            cin >> r[0] >> r[1];
        require(bool(cin));
        return_paths();
        p.resize(m, vector<Pair>(m));
        for (int i = 0; i < m; i++)
            for (int j = 0; j < m; j++)
                if (i != j) {
                    vector<Path> paths;
                    auto dfs = [&](auto &self, int x, int v, U seen, int d) -> void {
                        if (v == marks[j][0] || v == marks[j][1]) {
                            paths.push_back({seen, 2 * x + (v == marks[j][1]), d});
                            return;
                        }
                        if (d < 31)
                            for (int w : g[v])
                                if (!(seen >> w & 1) && w != marks[i][x ^ 1])
                                    self(self, x, w, seen | (1ULL << w), d + 1);
                    };
                    for (int x : {0, 1})
                        dfs(dfs, x, marks[i][x], 1ULL << marks[i][x], 0);
                    p[i][j].build(paths, marks);
                }
    }
};
struct Link {
    int i, j, s;
};
U sum(U a, U b) {
    U out = 0;
    while (a) {
        out |= b << __builtin_ctzll(a);
        a &= a - 1;
    }
    return out;
}
U cycles(const M &a, const M &b, int s, int t) {
    U out = 0;
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            out |= sum(a[i], b[j]) << __builtin_popcount(i ^ j ^ (2 * s + t));
    for (int z = 0; z < 2; z++)
        out |= sum(a[4 + z], b[4 + (1 ^ s ^ t ^ z)]);
    return out;
}
struct Placement {
    Block *left, *right;
    Link first, second;
};
vector<Placement> allowed;
bool returns_hit(U x, U y) {
    while (x) {
        int d = __builtin_ctzll(x);
        x &= x - 1;
        if ((d < 32 && (y >> (32 - d) & 1)) || (y >> (64 - d) & 1))
            return true;
    }
    return false;
}
bool has_return(Block &a, Block &b, Link x, Link y) {
    return returns_hit(a.returns[x.i][y.i], b.returns[x.j][x.j]) ||
           returns_hit(a.returns[x.i][x.i], b.returns[x.j][y.j]);
}
int singles(Block &a, Block &b) {
    int n = 0;
    for (int i = 0; i < a.m; i++)
        for (int j = 0; j < b.m; j++)
            n += !returns_hit(a.returns[i][i], b.returns[j][j]);
    return n;
}
void scan(Block &a, Block &b) {
    const U bad = ((1ULL << 11) - 1) | (1ULL << 16), pow = 1ULL << 32;
    vector<Link> links;
    for (int i = 0; i < a.m; i++)
        for (int j = 0; j < b.m; j++)
            for (int s = 0; s < 2; s++)
                links.push_back({i, j, s});
    vector<vector<int>> good(links.size(), vector<int>(links.size()));
    long long cnt[16]{}, pass[16]{};
    auto hit = [&](Link x, Link y, int u = 0, int v = 0) {
        return cycles(a.p[x.i][y.i].get(u), b.p[x.j][y.j].get(v), x.s, y.s);
    };
    vector<int> pool;
    for (size_t i = 0; i < links.size(); i++) {
        pool.push_back(i);
        for (size_t j = i + 1; j < links.size(); j++) {
            Link x = links[i], y = links[j];
            if (x.i == y.i || x.j == y.j)
                continue;
            U c = hit(x, y);
            if (!(c & bad))
                good[i][j] = 1 + bool(c & pow);
        }
    }
    vector<int> done;
    int accepted = 0;
    // Use a selected pair of links, protecting one end of each extra link.

    auto fails = [&]() {
        int m = done.size();
        for (int i = 0; i < m; i++)
            for (int j = i + 1; j < m; j++) {
                if (good[done[i]][done[j]] == 1)
                    continue;
                if (m == 2)
                    return true;
                for (int mask = 0; mask < 1 << m; mask++) {
                    if ((mask >> i & 1) || (mask >> j & 1))
                        continue;
                    int u = 0, v = 0;
                    for (int z = 0; z < m; z++)
                        if (z != i && z != j) {
                            Link r = links[done[z]];
                            if (mask >> z & 1)
                                u |= 1 << r.i;
                            else
                                v |= 1 << r.j;
                        }
                    if (hit(links[done[i]], links[done[j]], u, v) & pow)
                        return true;
                }
            }
        return false;
    };
    auto dfs = [&](auto &self, vector<int> &rest) -> void {
        int m = done.size();
        if (m >= 2) {
            cnt[m]++;
            if (!fails()) {
                pass[m]++;
                require(m == 2 && a.name != 'U' && b.name != 'U');
                Link x = links[done[0]], y = links[done[1]];
                require(hit(x, y) & 0xaaaaaaaaaaaaaaaaULL);
                if (!has_return(a, b, x, y) && !has_return(a, b, y, x)) {
                    require(b.name == 'O' && string("RSVWX").find(a.name) != string::npos);
                    accepted++;
                    allowed.push_back({&a, &b, x, y});
                }
            }
        }
        for (int x : rest) {
            vector<int> keep;
            for (int y : rest)
                if (good[x][y])
                    keep.push_back(y);
            done.push_back(x);
            self(self, keep);
            done.pop_back();
        }
    };
    dfs(dfs, pool);
    cout << a.name << b.name;
    for (int i = 2; i < 16 && cnt[i]; i++)
        cout << " " << cnt[i] << "/" << pass[i];
    cout << " remaining " << accepted << endl;
}
using Z = array<U, 4>;
Z arm(Block &a, int i, int j, int s, int t, int mask = 0) {
    auto v = a.p[i][j].get(mask);
    Z result{};
    for (int x = 0; x < 4; x++)
        for (int y = 0; y < 4; y++)
            result[x] |= v[y] << __builtin_popcount(x ^ y ^ (2 * s + t));
    return result;
}

U goal(U a) {
    U z = 0;
    while (a) {
        int x = __builtin_ctzll(a);
        if (x <= 10)
            z |= (1ULL << (11 - x)) - 1;
        if (x < 16)
            z |= 1ULL << (16 - x);
        if (x < 32)
            z |= 1ULL << (32 - x);
        if (x > 0)
            z |= 1ULL << (64 - x);
        a &= a - 1;
    }
    return z;
}
using Key = pair<int, int>;
void test(Block &b, map<Key, map<Z, vector<Z>>> &placements) {
    long long pairs = 0, extra = 0;
    int n = 0;
    for (auto &[k, t] : placements) {
        n += t.size();
        auto [i, j] = k;
        for (auto &[q, r] : placements) {
            auto [u, v] = q;
            if (i >= u || j == u || j == v)
                continue;
            // Two disjoint paths in the center join the two pairs crosswise.
            // Track their total length by their endpoints at both pairs.
            U a[4][4]{};
            for (int swap : {0, 1}) {
                for (auto x : b.p[i][swap ? v : u].raw)
                    for (auto y : b.p[j][swap ? u : v].raw) {
                        if (x.used & y.used)
                            continue;
                        U mask = x.used | y.used;
                        bool ok = true;
                        for (int m : {i, j, u, v})
                            if ((mask >> b.marks[m][0] & 1) && (mask >> b.marks[m][1] & 1))
                                ok = false;
                        if (!ok)
                            continue;
                        int l = (x.i & 2) + (y.i >> 1),
                            h = swap ? (y.i & 1) * 2 + (x.i & 1) : (x.i & 1) * 2 + (y.i & 1);
                        a[l][h] |= 1ULL << (x.l + y.l);
                    }
            }
            pairs += t.size() * r.size();

            auto works = [&](Z x, Z y) {
                for (int l = 0; l < 4; l++)
                    for (int h = 0; h < 4; h++)
                        if (goal(sum(x[l], a[l][h])) & y[h])
                            return true;
                return false;
            };
            for (auto &[x, z] : t)
                for (auto &[y, w] : r) {
                    require(works(x, y));
                    for (auto &xx : z)
                        for (auto &yy : w) {
                            extra++;
                            require(works(xx, y) || works(x, yy));
                        }
                }
        }
    }
    cout << "Center " << b.name << " rows " << n << " pairs " << pairs << " extra " << extra
         << endl;
}
int main() {
    Block b[10];
    string order = "OTBURSVWXQ";
    for (int i = 0; i < 10; i++) {
        b[i].read();
        require(b[i].name == order[i]);
    }
    for (int i = 4; i < 10; i++)
        for (int j = 0; j <= i; j++) {
            int n = singles(b[i], b[j]);
            if (j >= 4 || j == 2)
                require(n == 0);
            scan(b[i], b[j]);
        }
    for (int i : {2, 3})
        for (int j = 2; j <= i; j++)
            require(singles(b[i], b[j]) == 0);
    require(allowed.size() == 1190);
    map<char, map<Key, map<Z, vector<Z>>>> data;
    auto add = [&](Block &center, Block &a, int i, int j, int s, int u, int v, int t) {
        auto k = arm(a, j, v, s, t);
        auto &z = data[center.name][{i, u}][k];
        if (a.name == 'O')
            for (int h = 0; h < a.m; h++)
                if (h != j && h != v) {
                    auto r = arm(a, j, v, s, t, 1 << h);
                    if (find(z.begin(), z.end(), r) == z.end())
                        z.push_back(r);
                }
    };
    for (const auto &row : allowed) {
        Block &x = *row.left;
        Block &y = *row.right;
        auto [i, j, s] = row.first;
        auto [u, v, t] = row.second;
        cout << "CASE " << x.name << " " << y.name << " " << i << " " << j << " " << s << " " << u
             << " " << v << " " << t << "\n";
        require(i < u);
        add(x, y, i, j, s, u, v, t);
        if (v < j) {
            swap(i, u);
            swap(j, v);
            swap(s, t);
        }
        add(y, x, j, i, s, v, u, t);
    }
    for (auto &k : b)
        if (!data[k.name].empty())
            test(k, data[k.name]);
}
