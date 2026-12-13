// Exhaust balanced triangles and squares on O/T pieces and test
// simultaneous external contacts. See README.md for coverage.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
void require(bool ok) {
    if (!ok)
        throw logic_error("unexpected census");
}

using Mask = __uint128_t;
Mask bit(int i) { return Mask(1) << i; }
struct Graph {
    int deg[80]{}, edge[80][3]{}, len[80][3]{};
    void append(int x, int y, int k = 1) {
        for (int z : {x, y}) {
            int t = deg[z]++;
            require(t < 3);
            edge[z][t] = x ^ y ^ z;
            len[z][t] = k;
        }
    }
    bool valid_path(int v, int u, int d, Mask seen, int &tens) const {
        if (v == u) {
            if (d == 10)
                return ++tens <= 1;
            return !(d < 10 || d == 16 || d == 32);
        }
        for (int i = 0; i < deg[v]; i++) {
            int w = edge[v][i], n = len[v][i] + d;
            if (!(seen & bit(w)) && n <= 32 && !valid_path(w, u, n, seen | bit(w), tens))
                return false;
        }
        return true;
    }
    // Check a weighted path against the previous graph before insertion.
    bool insert(int x, int y, int d, int expected) {
        int t = 0;
        if (!valid_path(x, y, d, bit(x), t))
            return false;
        return t == expected;
    }
    bool cycles(int s, int v, int d, Mask seen, int &budget) const {
        for (int i = 0; i < deg[v]; i++) {
            int w = edge[v][i];
            if (w == s && d >= 3) {
                if (d < 10 || d == 16 || d == 32)
                    return false;
                if (d == 10 && --budget < 0)
                    return false;
            }
            if (w > s && !(seen & bit(w)) && d < 32 && !cycles(s, w, d + 1, seen | bit(w), budget))
                return false;
        }
        return true;
    }
    // Before identifying one additional pair of marks, every 32-cycle
    // has to contain both marks. Keep the intersection of its vertices.
    void support(int s, int v, int d, Mask seen, Mask &both) const {
        for (int i = 0; i < deg[v] && both; i++) {
            int w = edge[v][i];
            if (w == s && d == 32)
                both &= seen;
            if (w > s && !(seen & bit(w)) && d < 32)
                support(s, w, d + 1, seen | bit(w), both);
        }
    }
    bool divisible(int s, int v, int d, Mask seen) const {
        for (int i = 0; i < deg[v]; i++) {
            int w = edge[v][i];
            if (w == s && d % 8 == 0)
                return true;
            if (w > s && !(seen & bit(w)) && divisible(s, w, d + 1, seen | bit(w)))
                return true;
        }
        return false;
    }
    bool valid(int faces) const {
        int t = 2 * faces;
        for (int v = 0; v < 80; v++)
            if (!cycles(v, v, 1, bit(v), t))
                return false;
        return t == 0;
    }
};
struct Route {
    int a, b, d, mask;
};
struct Piece {
    int k, in, out;
    int count() const { return k ? 7 : 5; }
    int central(int i) const { return k && !i; }
    // Marks ordered by vertex parity, including the reversed central mark.
    int end(int i, int q) const { return k ? (i ? 2 + 2 * i + q : 2 - q) : 2 * i + q; }
    bool vacant(int i) const { return i != in && i != out; }
    Graph g;
    vector<Route> routes;
    void search(int a, int v, int d, Mask seen) {
        for (int j : {0, 1})
            if (v == end(out, j)) {
                int t = 0;
                for (int i = 0; i < count(); i++)
                    if (vacant(i) && (seen & bit(end(i, 0))))
                        t |= 1 << i;
                routes.push_back({a, j, d, t});
                return;
            }
        for (int i = 0; i < g.deg[v]; i++) {
            int w = g.edge[v][i];
            if (!(seen & bit(w)))
                search(a, w, d + 1, seen | bit(w));
        }
    }
    Piece(int k, int in, int out) : k(k), in(in), out(out) {
        for (int i = 0; i < 9; i++)
            g.append(i, i + 1);
        g.append(9, 0);
        if (k) {
            g.append(3, 10);
            for (int i = 10; i < 15; i++)
                g.append(i, i + 1);
            g.append(15, 0);
        }
        for (int a : {0, 1})
            search(a, end(in, a), 0, bit(end(in, 0)) | bit(end(in, 1)));
    }
};
vector<Piece> types;
int m, b, w[4], crossed[4];
const Piece &p(int i) { return types[w[i]]; }
int tag(int i) { return b >> i & 1; }
struct Chord {
    int u, v, s;
    bool present() const { return u >= 0; }
    bool blocks(int i) const {
        return present() && (crossed[i] >> u & 1) && (crossed[i + 2] >> v & 1);
    }
};
vector<Chord> choices[2];
vector<Mask> candidates;
int patterns, unhit, eligible[3], cores[3], passed[3];
// Each surviving 32-cycle must use both marks of some chord.
// candidates[j] records the choices of chord 13 that still work
// when we take choice j for chord 02. The empty choice is allowed.
bool lifts(int i, int root, int x, int n) {
    if (i >= m || i >= 4) {
        int d = n + (x ^ root);
        if (d <= 10 || d == 16)
            return false;
        if (d != 32)
            return true;
        if (m == 3)
            return false;
        Mask hit = 0;
        for (int j = 0; j < int(choices[1].size()); j++)
            if (choices[1][j].blocks(1))
                hit |= bit(j);
        Mask any = 0;
        for (int j = 0; j < int(candidates.size()); j++) {
            if (!choices[0][j].blocks(0))
                candidates[j] &= hit;
            any |= candidates[j];
        }
        return any;
    }
    for (auto r : p(i).routes) {
        crossed[i] = r.mask;
        if (!lifts(i + 1, i ? root : r.a, r.b ^ tag(i), n + r.d + (i ? (r.a ^ x) : 0)))
            return false;
    }
    return true;
}
// id is the set of old constituent faces using this free mark.
struct Slot {
    int id, x, y, center;
};
vector<Slot> free_marks;
struct Gap {
    int x, y, d;
};
struct Face {
    int wide = 0;
    vector<int> marks;
    vector<Gap> gaps;
};
vector<Face> rows;
Face now;
// Enumerate one additional ten-cycle. The least mark and its order
// are fixed. Each gap has a private edge, plus one at each wide end.
void extend(Graph &g, int u, int x, int remain, int used, int wide, int first, int last) {
    if (remain >= 1 + first + last && (remain & 1) == (1 ^ first ^ last) &&
        g.insert(x, u, remain, 1)) {
        now.gaps.push_back({x, u, remain});
        rows.push_back(now);
        now.gaps.pop_back();
    }
    for (int j = now.marks[0] + 1; j < int(free_marks.size()); j++) {
        auto s = free_marks[j];
        if (used & s.id)
            continue;
        for (int r = 0; r <= (wide < 2 && !s.center); r++)
            for (int a : {s.x, s.y})
                for (int d = 1 + last + r; d <= remain - 2; d += 2) {
                    if (!g.insert(x, a, d, 0))
                        continue;
                    g.append(x, a, d);
                    if (r)
                        now.wide |= 1 << j;
                    now.marks.push_back(j);
                    now.gaps.push_back({x, a, d});
                    extend(g, u, s.x ^ s.y ^ a, remain - 1 - d, used | s.id, wide + r, first, r);
                    now.marks.pop_back();
                    now.gaps.pop_back();
                    if (r)
                        now.wide ^= 1 << j;
                    g.deg[x]--;
                    g.deg[a]--;
                }
    }
}
// If the two rows meet only off the core, at most one gap per
// row is involved. Try both directions of their shared subpath.
bool compatible(Graph &g, const Face &a, const Face &b) {
    for (int x : a.marks)
        for (int y : b.marks)
            if (x == y)
                return (a.wide >> x & b.wide >> x & 1);
    Graph h = g;
    int fresh = 64;
    vector<vector<int>> rails;
    for (auto e : a.gaps) {
        vector<int> path{e.x};
        for (int k = 1; k < e.d; k++)
            path.push_back(fresh++);
        path.push_back(e.y);
        for (int j = 0; j < e.d; j++)
            h.append(path[j], path[j + 1]);
        rails.push_back(path);
    }
    auto pass = [&](int replaced, int s, int t, int l, int k) {
        Graph a = h;
        for (int i = 0; i < int(b.gaps.size()); i++)
            if (i != replaced) {
                auto e = b.gaps[i];
                if (!a.insert(e.x, e.y, e.d, replaced < 0 && i + 1 == int(b.gaps.size())))
                    return false;
                a.append(e.x, e.y, e.d);
            }
        if (replaced < 0)
            return true;
        auto e = b.gaps[replaced];
        if (!a.insert(e.x, s, k, 0))
            return false;
        a.append(e.x, s, k);
        return a.insert(t, e.y, e.d - k - l, 1);
    };
    if (pass(-1, 0, 0, 0, 0))
        return true;
    for (int l : {1, 3})
        for (const auto &p : rails)
            for (int i = 1; i + l + 1 < int(p.size()); i++)
                for (int j = 0; j < int(b.gaps.size()); j++)
                    for (int k = 1; k + l < b.gaps[j].d; k++)
                        if (pass(j, p[i], p[i + l], l, k) || pass(j, p[i + l], p[i], l, k))
                            return true;
    return false;
}
// Discard a row if some other demand has no remaining compatible row.
bool cover(Graph &g) {
    rows.clear();
    int n = free_marks.size();
    for (int i = 0; i < n; i++) {
        auto s = free_marks[i];
        now.marks = {i};
        for (int r = 0; r <= !s.center; r++) {
            now.wide = r ? (1 << i) : 0;
            extend(g, s.x, s.y, 9, s.id, r, r, r);
        }
    }
    if (all_of(free_marks.begin(), free_marks.end(),
               [&](Slot s) { return g.insert(s.x, s.y, 9, 1); }))
        return true;
    int m = rows.size();
    vector<vector<int>> by(n), data(m, vector<int>(m, -1));
    for (int i = 0; i < m; i++)
        for (int j : rows[i].marks)
            by[j].push_back(i);
    sort(by.begin(), by.end(), [](const auto &x, const auto &y) { return x.size() < y.size(); });
    vector<int> active(m, 1);
    bool changed;
    do {
        changed = false;
        for (auto &mark : by) {
            int count = 0;
            for (int i : mark)
                if (active[i]) {
                    for (auto &demand : by) {
                        bool found = false;
                        for (int j : demand)
                            if (active[j]) {
                                if (data[i][j] == -1)
                                    data[i][j] = data[j][i] =
                                        i == j || compatible(g, rows[i], rows[j]);
                                if (data[i][j]) {
                                    found = true;
                                    break;
                                }
                            }
                        if (!found) {
                            active[i] = 0;
                            changed = true;
                            break;
                        }
                    }
                    count += active[i];
                }
            if (!count)
                return false;
        }
    } while (changed);
    return true;
}
struct Role {
    int in, out, first, last, b0, b1, b2;
};
vector<Role> possible;
void remember() {
    for (int i = 0; i < 3; i++) {
        const int j = (i + 1) % 3, k = (j + 1) % 3;
        possible.push_back({p(i).in, p(i).out, w[j], w[k], tag(i), tag(j), tag(k)});
    }
}
int placements = 0;
int image(int h, int r, int s) {
    if (!h)
        return 0;
    int v = (h - 1) % 3;
    return 1 + 3 * (((h - 1) / 3) ^ s) + (r ? 2 - v : v);
}
void together(Role a, Role c, int r, int s) {
    c.in = image(c.in, r, s);
    c.out = image(c.out, r, s);
    c.b0 ^= r;
    c.b2 ^= r;
    if (c.in == a.in || c.in == a.out || c.out == a.in || c.out == a.out)
        return;
    int ids[5][16];
    int t[5] = {2, a.first, a.last, c.first, c.last};
    for (int i = 0; i < 5; i++)
        for (int j = 0; j < 16; j++)
            ids[i][j] = 16 * i + j;
    auto join = [&](int i, int x, int j, int y, int d) {
        for (int e : {0, 1})
            ids[j][types[t[j]].end(y, e)] = ids[i][types[t[i]].end(x, e ^ d)];
    };
    auto ring = [&](Role z, int i, int j) {
        join(0, z.out, i, types[t[i]].in, z.b0);
        join(i, types[t[i]].out, j, types[t[j]].in, z.b1);
        join(0, z.in, j, types[t[j]].out, z.b2);
    };
    ring(a, 1, 2);
    ring(c, 3, 4);
    Mask both = 0;
    for (int i = 1; i <= 4; i++)
        for (int j = 0; j < 7; j++)
            if (types[t[i]].vacant(j))
                both |= bit(ids[i][types[t[i]].end(j, 0)]);
    placements++;
    Graph g;
    for (int i = 0; i < 5; i++) {
        auto &h = types[t[i]].g;
        for (int j = 0; j < 16; j++)
            for (int z = 0; z < h.deg[j]; z++) {
                int v = h.edge[j][z];
                if (j > v)
                    continue;
                int x = ids[i][j], y = ids[i][v];
                if (x / 16 == i || y / 16 == i || x / 16 != y / 16)
                    g.append(x, y);
            }
    }
    for (int v = 0; v < 80 && both; v++)
        g.support(v, v, 1, bit(v), both);
    // A unique extra chord requires an unused mark on each side
    // present in every 32-cycle of the unglued graph.
    if (!both)
        return;
    require(!g.valid(10));
    for (int i : {1, 2})
        for (int j : {3, 4}) {
            auto &x = types[t[i]];
            auto &y = types[t[j]];
            for (int u = 0; u < 7; u++)
                if (x.vacant(u) && (both & bit(ids[i][x.end(u, 0)])))
                    for (int v = 0; v < 7; v++)
                        if (y.vacant(v) && (u || v) && (both & bit(ids[j][y.end(v, 0)])))
                            require(false);
        }
}
void build(Chord h, Chord l) {
    int num = h.present() + l.present();
    eligible[num]++;
    Graph g;
    int id[4][16], taken[4] = {}, faces = 0;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < 16; j++)
            id[i][j] = 16 * i + j;
    auto join = [&](int i, int x, int j, int y, int q) {
        taken[i] |= 1 << x;
        taken[j] |= 1 << y;
        for (int d : {0, 1})
            id[j][p(j).end(y, d)] = id[i][p(i).end(x, d ^ q)];
    };
    for (int i = 0; i < m; i++) {
        int j = (i + 1) % m;
        join(i, p(i).out, j, p(j).in, tag(i));
    }
    if (h.present())
        join(0, h.u, 2, h.v, h.s);
    if (l.present())
        join(1, l.u, 3, l.v, l.s);
    free_marks.clear();
    for (int i = 0; i < m; i++) {
        auto &piece = p(i);
        faces += 1 + piece.k;
        for (int j = 0; j < piece.count(); j++)
            if (!(taken[i] >> j & 1))
                free_marks.push_back(
                    {((piece.central(j) ? 3 : (piece.k ? 1 + (j >= 4) : 1)) << (2 * i)),
                     id[i][piece.end(j, 0)], id[i][piece.end(j, 1)], piece.central(j)});
        for (int t = 0; t < 16; t++)
            for (int z = 0; z < piece.g.deg[t]; z++) {
                int a = piece.g.edge[t][z];
                if (t > a)
                    continue;
                int x = id[i][t], y = id[i][a];
                if (x / 16 == i || y / 16 == i || x / 16 != y / 16)
                    g.append(x, y);
            }
    }
    if (!g.valid(faces))
        return;
    cores[num]++;
    if (!cover(g))
        return;
    passed[num]++;
    for (int v = 0; v < 64; v++)
        require(!g.divisible(v, v, 1, bit(v)));
    if (m == 3) {
        require(!num);
        int word = 10000 * w[0] + 100 * w[1] + w[2];
        require(word == 30303 || word == 30709 || word == 30907 || word == 70910 || word == 71009 ||
                word == 101010);
        remember();
    } else {
        require(w[0] == 0 && w[1] == 1 && w[2] == 0 && w[3] == 9 && b == 0);
        require(num == 1 && h.s == 1 && h.u == h.v + 1 && (h.u == 3 || h.u == 4));
        for (const auto &row : rows)
            require(row.marks.size() == 1);
    }
    for (int i = 0; i < m; i++)
        cout << w[i] << " ";
    cout << "b " << b << " chords " << h.u << "," << h.v << "," << h.s << " " << l.u << "," << l.v
         << "," << l.s << endl;
}
void attempt() {
    patterns++;
    for (int i = 0; i < 2; i++) {
        choices[i] = {{-1, -1, 0}};
        if (m == 3)
            continue;
        auto &a = p(i);
        auto &c = p(i + 2);
        for (int x = 0; x < a.count(); x++)
            if (a.vacant(x))
                for (int y = 0; y < c.count(); y++)
                    if (c.vacant(y) && !(a.central(x) && c.central(y)))
                        for (int t : {0, 1})
                            choices[i].push_back({x, y, t});
    }
    candidates.assign(choices[0].size(), bit(choices[1].size()) - 1);
    if (!lifts(0, 0, 0, 0))
        return;
    unhit++;
    for (int i = 0; i < int(candidates.size()); i++) {
        Mask mask = candidates[i];
        while (mask) {
            int j = __builtin_ctzll(mask);
            build(choices[0][i], choices[1][j]);
            mask &= mask - 1;
        }
    }
}
void setup(int i) {
    if (i < m && i < 4) {
        for (w[i] = 0; w[i] < int(types.size()); w[i]++)
            setup(i + 1);
        return;
    }
    for (int k = 0; k < m; k++) {
        if (p(k).central(p(k).out) && p((k + 1) % m).central(p((k + 1) % m).in))
            return;
        for (int j = 0; j < m; j++) {
            if (w[j] > w[(j + k) % m])
                return;
            if (w[j] < w[(j + k) % m])
                break;
        }
    }
    for (b = 0; b < (1 << m); b++)
        if (__builtin_popcount(b) % 2 == 0)
            attempt();
}
int main() {
    for (int k : {0, 1})
        for (int i = 0; i < (k ? 7 : 5); i++)
            for (int j = 0; j < (k ? 7 : 5); j++)
                if (i != j) {
                    if (!k) {
                        if (i == 0 && j <= 2)
                            types.emplace_back(k, i, j);
                        continue;
                    }
                    bool canon = true;
                    for (int r : {0, 1})
                        for (int s : {0, 1})
                            if (make_pair(image(i, r, s), image(j, r, s)) < make_pair(i, j))
                                canon = false;
                    if (canon)
                        types.emplace_back(k, i, j);
                }
    require(types.size() == 14);
    for (m = 3; m <= 4; m++) {
        patterns = unhit = 0;
        for (int i = 0; i <= 2; i++)
            eligible[i] = cores[i] = passed[i] = 0;
        setup(0);
        cout << "order " << m << " patterns " << patterns << " unhit " << unhit << endl;
        for (int i = 0; i < 3; i++)
            cout << "chords " << i << " candidates " << eligible[i] << " valid " << cores[i]
                 << " extensions " << passed[i] << endl;
        if (m == 3)
            require(patterns == 3472 && eligible[0] == 35 && cores[0] == 31 && passed[0] == 24);
        else
            require(patterns == 71056 && eligible[0] == 66 && eligible[1] == 10502 &&
                    eligible[2] == 330828 && cores[0] == 66 && cores[1] == 129 && cores[2] == 0 &&
                    passed[0] == 0 && passed[1] == 2);
    }
    for (auto a : possible)
        for (auto c : possible)
            for (int r : {0, 1})
                for (int s : {0, 1})
                    together(a, c, r, s);
    require(placements == 11264);
    cout << "two triangles on a common piece, placements " << placements << " valid 0" << endl;
}
