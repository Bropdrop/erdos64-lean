// Matrix trace tests. Emit surviving short placements for the core checker.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Bits = uint64_t;
using M = array<Bits, 4>;
struct Row {
    int id, flags;
    char k;
    M full;
    vector<M> cut, more;
};
void require(bool ok) {
    if (!ok)
        throw logic_error("unexpected profile");
}
Bits add(Bits x, Bits y) {
    Bits r = 0;
    while (x) {
        r |= y << __builtin_ctzll(x);
        x &= x - 1;
    }
    return r;
}
M mul(const M &x, const M &y) {
    M z;
    for (int i = 0; i < 4; i++) {
        int a = i & 2, b = i & 1;
        z[i] = add(x[a], y[b]) | add(x[a + 1], y[b + 2]);
    }
    return z;
}
M goal(const M &x, bool small = false) {
    M r{};
    for (int j = 0; j < 4; j++) {
        Bits y = x[(j >> 1) + ((j & 1) << 1)];
        while (y) {
            int d = __builtin_ctzll(y);
            require(d > 0);
            if (d <= 10)
                r[j] |= (1ULL << (11 - d)) - 1;
            if (d < 16)
                r[j] |= 1ULL << (16 - d);
            if (!small) {
                if (d < 32)
                    r[j] |= 1ULL << (32 - d);
                r[j] |= 1ULL << (64 - d);
            }
            y &= y - 1;
        }
    }
    return r;
}
bool hit(const M &x, const M &y) {
    return (x[0] & y[0]) | (x[1] & y[1]) | (x[2] & y[2]) | (x[3] & y[3]);
}
bool even(const M &x) { return x[0] & 0x5555555555555555ULL; }

struct Pair {
    int i, j;
    M xy;
};
struct Choice {
    M first, second, both;
};
struct Half {
    const Row &a, &b;
    M full, short_goal, target;
    vector<Choice> choices;
    Half(const Row &a, const Row &b, bool left)
        : a(a), b(b), full(mul(a.full, b.full)), short_goal(goal(full, true)), target(goal(full)) {
        for (auto &x : a.cut)
            for (auto &y : b.cut) {
                M u = mul(x, b.full), v = mul(a.full, y), w = mul(x, y);
                choices.push_back({left ? u : goal(u), left ? v : goal(v), w});
            }
    }
};

int main() {
    int n;
    require(bool(cin >> n) && n > 0);
    vector<Row> data(n);
    vector<int> p, base, ext, neighbors, no_u;
    for (int i = 0; i < n; i++) {
        Row &r = data[i];
        r.id = i;
        int x, y;
        require(bool(cin >> r.k >> r.flags >> x >> y));
        auto read = [](M &m) {
            for (auto &b : m)
                require(bool(cin >> b) && !(b & 1));
        };
        read(r.full);
        r.cut.resize(x);
        r.more.resize(y);
        for (auto &m : r.cut)
            read(m);
        for (auto &m : r.more)
            read(m);
        if (string("POTBU").find(r.k) != string::npos) {
            base.push_back(i);
            if (r.k == 'P')
                p.push_back(i);
            if (r.k != 'B' && r.k != 'U')
                neighbors.push_back(i);
            if (r.k != 'U')
                no_u.push_back(i);
        } else {
            ext.push_back(i);
        }
    }
    auto u = [&](int i) { return data[i].k == 'U'; };
    auto xy = [&](int a, int b) { return mul(data[a].full, data[b].full); };
    Bits tri = 0, flexible = 0, raw = 0;
    vector<Pair> pair[2];
    for (int c : base)
        for (int d : base)
            pair[u(c) || u(d)].push_back({c, d, xy(c, d)});
    for (int a : p)
        for (int b : base) {
            M first = xy(a, b), t = goal(first);
            for (int c : base) {
                if (!u(b) && !u(c) && even(first) != even(data[c].full))
                    continue;
                if (!hit(t, data[c].full)) {
                    require(!u(b) && !u(c));
                    cout << "T " << a << " " << b << " " << c << "\n";
                    tri++;
                }
            }
            // A chord in a U square would give a triangle through U.
            for (int k = !u(b); k <= 1; k++)
                for (auto &q : pair[k]) {
                    flexible++;
                    if (hit(t, q.xy))
                        continue;
                    int c = q.i, d = q.j;
                    require(u(b) + u(c) + u(d) == 1);
                    int h = u(b) ? b : (u(c) ? c : d);
                    require(!(data[h].flags & 4) && !data[h].more.empty());
                    ++raw;
                    // All five higher U marks are then available for detours.
                    for (auto &m : data[h].more) {
                        M left = u(b) ? goal(mul(data[a].full, m)) : t;
                        M right = u(c) ? mul(m, data[d].full) :
                                  (u(d) ? mul(data[c].full, m) : q.xy);
                        require(hit(left, right));
                    }
                }
        }
    cerr << "triangle misses " << tri << " U squares " << flexible << " needing detours " << raw << endl;
    // Neither neighbor of P can be B. Test both possible chords simultaneously.
    vector<Half> right;
    for (int c : no_u)
        for (int d : neighbors)
            right.emplace_back(data[c], data[d], false);
    Bits total = 0, kept = 0;
    for (int a : p)
        for (int b : neighbors) {
            Half x(data[a], data[b], true);
            for (auto &y : right) {
                if (even(x.full) != even(y.full))
                    continue;
                ++total;
                if (hit(x.short_goal, y.full))
                    continue;
                for (size_t i = 0; i < x.choices.size(); ++i) {
                    auto &v = x.choices[i];
                    if (hit(v.both, y.target))
                        continue;
                    for (size_t j = 0; j < y.choices.size(); ++j) {
                        auto &w = y.choices[j];
                        if (!hit(x.target, w.both) && !hit(v.first, w.second) && !hit(v.second, w.first)) {
                            cout << "S " << a << " " << b << " " << y.a.id << " " << y.b.id << " "
                                 << i << " " << j << "\n";
                            ++kept;
                        }
                    }
                }
            }
        }
    cerr << "balanced squares " << total << " needing core " << kept << endl;

    // Following the triangle and square grouping, the opposite position can
    // also be a triangle block or Q. Only the other diagonal can exist.
    Bits checked = 0, failed = 0;
    for (int a : p)
        for (int b : base) {
            if (!(data[b].flags & 2))
                continue;
            M first = xy(a, b), t = goal(first), s = goal(first, true);
            for (int d : base) {
                if (!(data[d].flags & 1))
                    continue;
                vector<M> reduced;
                for (auto &h : data[b].cut)
                    reduced.push_back(goal(mul(data[a].full, h)));
                for (int c : ext) {
                    M second = xy(c, d);
                    bool flex = u(b) || u(d) || data[c].k == 'Q';
                    if (!flex && even(first) != even(second))
                        continue;
                    ++checked;
                    if (hit(s, second))
                        continue;
                    if (!hit(t, second)) {
                        if (++failed < 10)
                            cerr << "miss " << a << " " << b << " " << c << " " << d << endl;
                        continue;
                    }
                    if (flex)
                        continue;
                    for (auto &h : reduced)
                        if (!hit(h, second))
                            for (auto &z : data[d].cut)
                                if (!hit(t, mul(data[c].full, z)))
                                    failed++;
                }
            }
        }
    cerr << "opposite grouped " << checked << " failed " << failed << endl;
    require(!failed);
}
