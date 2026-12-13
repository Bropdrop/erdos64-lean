// First pass for triangles containing E and at least one other type.
// Output each ordered triple of surviving row IDs to the Python driver.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Bits = uint64_t;
using Matrix = array<Bits, 4>;
struct Row {
    char name;
    Bits enter, leave;
    Matrix paths;
};

Bits add(Bits a, Bits b) {
    Bits out = 0;
    for (; a; a &= a - 1)
        out |= b << __builtin_ctzll(a);
    return out;
}

Matrix join_right(const Matrix &a) {
    return {a[0] | (a[1] << 1), a[1] | (a[0] << 1),
            a[2] | (a[3] << 1), a[3] | (a[2] << 1)};
}

Matrix join_left(const Matrix &a) {
    return {a[0] | (a[2] << 1), a[1] | (a[3] << 1),
            a[2] | (a[0] << 1), a[3] | (a[1] << 1)};
}

Matrix product(const Matrix &a, const Matrix &b) {
    Matrix out;
    for (int i = 0; i < 4; ++i) {
        int u = i & 2, v = i & 1;
        out[i] = add(a[u], b[v]) | add(a[u+1], b[v+2]);
    }
    return out;
}

Bits complement(Bits x) {
    Bits out = 0;
    for (; x; x &= x-1) {
        int i = __builtin_ctzll(x);
        if (i <= 10) out |= (Bits(1) << (11-i)) - 1;
        if (i < 16) out |= Bits(1) << (16-i);
        if (i < 32) out |= Bits(1) << (32-i);
        out |= Bits(1) << (64-i);
    }
    return out;
}

bool hits(const Matrix &t, const Matrix &x) {
    return (t[0] & x[0]) | (t[1] & x[1]) | (t[2] & x[2]) | (t[3] & x[3]);
}

vector<Bits> minimal(vector<Bits> v) {
    sort(v.begin(), v.end());
    v.erase(unique(v.begin(), v.end()), v.end());
    vector<Bits> out;
    for (Bits x : v)
        if (none_of(out.begin(), out.end(), [x](Bits y) {return !(y & ~x);}))
            out.push_back(x);
    return out;
}

int main() {
    vector<Row> rows;
    map<Bits, vector<size_t>> entering;
    vector<Bits> singles;
    Row r;
    while (cin >> r.name >> r.enter >> r.leave >> r.paths[0] >> r.paths[1]
               >> r.paths[2] >> r.paths[3]) {
        if (r.name != 'E') entering[r.enter].push_back(rows.size());
        auto &p = r.paths;
        singles.push_back(p[0] | p[1] | p[2] | p[3]);
        rows.push_back(r);
    }
    if (rows.size() != 62775) throw logic_error("input");
    singles = minimal(singles);
    long long pairs = 0, groups = 0, detailed = 0;
    for (size_t i = 0; i < rows.size(); ++i) {
        const Row &a = rows[i];
        if (a.name != 'E') continue;
        Matrix both = join_left(join_right(a.paths));
        Bits bad = complement(a.leave), last = complement(a.enter);
        for (const auto &[enter, choices] : entering) {
            if (bad & enter) continue;
            for (size_t j : choices) {
                const Row &b = rows[j];
                ++pairs;
                Matrix q = join_right(product(both, b.paths));
                Bits good = ~Bits(0);
                for (Bits p : q) good &= p | (p << 32) | (p << 48);
                bool universal = (good >> 53) == 2047;
                if (string("RSVWX").find(b.name) != string::npos) {
                    ++groups;
                    if (!universal) throw logic_error("extra link");
                }
                if (universal) continue;
                Matrix t = {complement(q[0]), complement(q[2]),
                            complement(q[1]), complement(q[3])};
                Bits common = t[0] & t[1] & t[2] & t[3];
                if (all_of(singles.begin(), singles.end(),
                           [common](Bits x) {return (x & common) != 0;})) continue;
                ++detailed;
                Bits other = complement(b.leave);
                for (size_t k = 0; k < rows.size(); ++k) {
                    const Row &c = rows[k];
                    if (hits(t, c.paths) || (last & c.leave) || (other & c.enter)) continue;
                    cout << i << " " << j << " " << k << "\n";
                }
            }
        }
    }
    cerr << "E pairs " << pairs << " with triangle blocks " << groups
         << " minimal length sets " << singles.size() << " detailed pairs " << detailed << endl;
}
