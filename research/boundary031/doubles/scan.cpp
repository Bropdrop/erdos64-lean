// General multiple-link test adapted from boundary030/merged/links.cpp.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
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
    vector<pair<int, M>> list;
    map<int, M> memo;
    void build(vector<Path> &paths, const vector<array<int, 2>> &marks) {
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
        require(cin && n > 0 && n < 64 && m > 0 && m <= 19);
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
void scan(int i, int j, Block &a, Block &b) {
    const U bad = ((1ULL << 11) - 1) | (1ULL << 16), pow = 1ULL << 32;
    vector<Link> links;
    for (int i = 0; i < a.m; i++)
        for (int j = 0; j < b.m; j++)
            for (int s = 0; s < 2; s++)
                links.push_back({i, j, s});
    vector<vector<int>> good(links.size(), vector<int>(links.size()));
    long long cnt[20]{}, pass[20]{};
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
    vector<pair<Link, Link>> accepted;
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
                require(m == 2);
                Link x = links[done[0]], y = links[done[1]];
                if (!has_return(a, b, x, y) && !has_return(a, b, y, x)) {
                    accepted.emplace_back(x, y);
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
    cout << "SCAN " << i << " " << j << " " << singles(a, b) << " " << accepted.size();
    for (int m = 2; m < 20 && cnt[m]; m++)
        cout << " " << cnt[m] << " " << pass[m];
    cout << "\n";
    for (auto [x, y] : accepted)
        cout << "CASE " << i << " " << j << " " << x.i << " " << x.j << " " << x.s << " " << y.i
             << " " << y.j << " " << y.s << "\n";
}
// Each additional block meeting E via two links must use both
// constituents of E. For a pair of E blocks this holds on both sides.
void between_e(vector<Block> &blocks, int start) {
    struct Record {
        U full1, full2, cut1, cut2;
        M paths;
        bool forward;
    };
    vector<Record> rows;
    long long single = 0, total = 0, testing = 0;
    for (int i = start; i < (int)blocks.size(); ++i) {
        Block &b = blocks[i];
        require(b.name == 'E' && (b.m == 12 || b.m == 14));
        for (int j = start; j < (int)blocks.size(); ++j)
            single += singles(b, blocks[j]);
        for (int a = 0; a < b.m; a++)
            for (int c = 0; c < b.m; c++)
                if ((a < 7) != (c < 7))
                    rows.push_back({b.returns[a][a], b.returns[c][c], b.returns[a][c],
                                    b.returns[c][a], b.p[a][c].get(0), a < 7});
    }
    const U bad = ((1ULL << 11) - 1) | (1ULL << 16) | (1ULL << 32);
    for (const auto &x : rows) {
        if (!x.forward)
            continue;
        for (const auto &y : rows) {
            total++;
            if (returns_hit(x.full1, y.cut1) || returns_hit(x.cut1, y.full1) ||
                returns_hit(x.full2, y.cut2) || returns_hit(x.cut2, y.full2))
                continue;
            testing++;
            for (int s : {0, 1})
                for (int t : {0, 1})
                    require(cycles(x.paths, y.paths, s, t) & bad);
        }
    }
    cout << "EE " << single << " " << rows.size() << " " << total << " " << testing << "\n";
}
int main() {
    int n, q;
    cin >> n;
    require(cin && n > 0);
    vector<Block> blocks(n);
    for (auto &b : blocks)
        b.read();
    cin >> q;
    require(cin && q > 0);
    for (int k = 0; k < q; k++) {
        int i, j;
        cin >> i >> j;
        require(cin && 0 <= i && i < n && 0 <= j && j < n);
        scan(i, j, blocks[i], blocks[j]);
    }
    int start;
    if (cin >> start) {
        require(start > 0 && start < n);
        between_e(blocks, start);
    }
}
