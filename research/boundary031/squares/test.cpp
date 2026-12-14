// Uses the matrix arithmetic of ../flexible/triangles.cpp before its main.
#include <fstream>
#include <set>

void require(bool ok) {
    if (!ok) throw logic_error("unresolved square");
}
using Pair = array<Bits, 2>;

vector<Pair> reduce(const set<Pair> &rows) {
    vector<Pair> kept;
    for (auto x : rows)
        if (none_of(kept.begin(), kept.end(), [x](auto y) {
                return !(y[0] & ~x[0]) && !(y[1] & ~x[1]);
            }))
            kept.push_back(x);
    return kept;
}

// Possible sets of sums of the two paths and their intervening join.
vector<Bits> outside(const vector<Row> &rows) {
    set<Pair> first, last;
    for (auto &r : rows) {
        auto a = join_right(r.paths);
        first.insert({a[0] | a[2], a[1] | a[3]});
        auto &b = r.paths;
        last.insert({b[0] | b[1], b[2] | b[3]});
    }
    auto left = reduce(first), right = reduce(last);
    vector<Bits> kept;
    for (auto a : left)
        for (auto b : right) {
            Bits x = add(a[0], b[0]) | add(a[1], b[1]);
            if (any_of(kept.begin(), kept.end(), [x](Bits y){return !(y & ~x);})) continue;
            kept.erase(remove_if(kept.begin(), kept.end(), [x](Bits y){return !(x & ~y);}), kept.end());
            kept.push_back(x);
        }
    require(kept.size() == 304);
    return kept;
}

bool covers(Bits mask, const vector<Bits> &sets) {
    for (auto x : sets)
        if (!(mask & x)) return false;
    return true;
}
int unmarked(char c) {
    switch (c) {
        case 'O': return 0;
        case 'T': return 2;
        case 'P': return 4;
        case 'U': case 'B': return 8;
        case 'D': return 16;
        default: return 12;
    }
}

void pairs(const vector<Row> &rows) {
    auto two = outside(rows);
    map<Bits, vector<int>> entering;
    for (int i = 0; i < int(rows.size()); ++i) entering[rows[i].enter].push_back(i);
    long long checks = 0, misses = 0;
    for (int i = 0; i < int(rows.size()); ++i) {
        auto &a = rows[i];
        if (a.name != 'E') continue;
        auto x = join_left(join_right(a.paths));
        Bits bad = complement(a.leave);
        for (auto &[mark, ids] : entering) {
            if (bad & mark) continue;
            for (int j : ids) {
                ++checks;
                auto &b = rows[j];
                auto y = join_right(product(x, b.paths));
                Bits fast = ~Bits(0);
                for (auto v : y) fast &= v | (v << 32) | (v << 48);
                if ((fast >> 41) == (1ull << 23)-1) continue;
                Bits safe = ~Bits(0);
                for (auto v : y) {
                    Bits mask = complement(v);
                    for (int total : {24, 56}) {
                        int low = (total + 3 + 12 + unmarked(b.name))/2 + 1;
                        for (int d = low; d < total; ++d)
                            if (v >> d & 1) mask |= Bits(1) << (total-d);
                    }
                    safe &= mask;
                }
                if (!covers(safe, two)) {
                    require(b.name == 'O' || b.name == 'T' || b.name == 'P');
                    cout << i << ' ' << j << '\n';
                    ++misses;
                }
            }
        }
    }
    cerr << "pairs " << checks << " residuals " << misses << endl;
    require(misses == 10440);
}

void triples(const vector<Row> &rows) {
    vector<Bits> singles, blocked;
    for (auto &a : rows) {
        auto &p = a.paths;
        singles.push_back(p[0] | p[1] | p[2] | p[3]);
        blocked.push_back(complement(a.enter));
    }
    singles = minimal(singles);
    int n, i, j, s, t, x, y, w;
    long long tests = 0, full = 0, remaining = 0;
    while (cin >> n >> i >> j >> s >> t >> x >> y >> w) {
        ++tests;
        const auto &a = rows.at(x), &b = rows.at(y), &f = rows.at(w);
        auto &p = f.paths;
        // F traversed in reverse, with twist s on FA.
        Matrix r = join_left({p[0], p[2], p[1], p[3]});
        if (s) r = {r[1], r[0], r[3], r[2]};
        auto fa = product(join_right(r), a.paths);
        auto q = join_right(product(join_right(fa), b.paths));
        Matrix goal = {complement(q[0]), complement(q[2]), complement(q[1]), complement(q[3])};
        if (covers(goal[0] & goal[1] & goal[2] & goal[3], singles)) continue;
        full++;
        Bits bad = complement(b.leave);
        for (int h = 0; h < int(rows.size()); ++h) {
            auto &c = rows[h];
            if ((bad & c.enter) || (blocked[h] & f.leave)) continue;
            for (int u : {0, 1}) {
                auto m = c.paths;
                if (u) m = {m[2], m[3], m[0], m[1]};
                if (hits(goal, m)) continue;
                remaining++;
                cout << n << ' ' << i << ' ' << j << ' ' << s << ' ' << t << ' '
                     << x << ' ' << y << ' ' << w << ' ' << h << ' ' << u << '\n';
            }
        }
    }
    require(cin.eof() && tests == 106980 && full == 59232 && remaining == 541752);
    cerr << "triples " << tests << " detailed " << full << " squares " << remaining << endl;
}

int main(int argc, char **argv) {
    require(argc == 3);
    ifstream in(argv[1]);
    vector<Row> rows;
    Row r;
    while (in >> r.name >> r.enter >> r.leave >> r.paths[0] >> r.paths[1]
              >> r.paths[2] >> r.paths[3])
        rows.push_back(r);
    require(in.eof() && rows.size() == 62775);
    if (string(argv[2]) == "pairs") pairs(rows);
    else if (string(argv[2]) == "triples") triples(rows);
    else require(false);
}
