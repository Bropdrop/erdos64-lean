// Invoked by rings.py. Each segment consists of two blocks.
// See README.md for the four ways of avoiding the two diagonal marks.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using Bits = std::uint64_t;
using Matrix = std::array<Bits, 4>;

struct Profile {
    char type;
    Matrix full;
    std::vector<Matrix> avoid;
};

Bits add(Bits a, Bits b) {
    Bits out = 0;
    while (a) {
        out |= b << __builtin_ctzll(a);
        a &= a - 1;
    }
    return out;
}

Matrix product(const Matrix& a, const Matrix& b) {
    Matrix c;
    for (int i = 0; i < 4; ++i) {
        int r = i & 2, t = i & 1;
        c[i] = add(a[r], b[t]) | add(a[r + 1], b[t + 2]);
    }
    return c;
}

// The opposite half uses positive lengths, so never needs bit 0.
Bits complements(Bits a, bool short_test) {
    Bits out = 0;
    while (a) {
        int p = __builtin_ctzll(a);
        a &= a - 1;
        if (short_test) {
            if (p <= 10) out |= (Bits(1) << (11 - p)) - 1;
            if (p < 16) out |= Bits(1) << (16 - p);
        } else if (p < 32) {
            out |= Bits(1) << (32 - p);
        }
    }
    return out;
}

Matrix target(const Matrix& a, bool short_test = false) {
    return {complements(a[0], short_test), complements(a[2], short_test),
            complements(a[1], short_test), complements(a[3], short_test)};
}

bool intersect(const Matrix& a, const Matrix& b) {
    return (a[0] & b[0]) | (a[1] & b[1]) | (a[2] & b[2]) | (a[3] & b[3]);
}

struct Choice {
    Matrix first, second, both;
};

struct Segment {
    Matrix full, short_goal, goal;
    bool even, begins_b;
    std::vector<Choice> choices;
    std::vector<Choice> opposite;
};

int main() {
    std::size_t n;
    if (!(std::cin >> n) || !n) return 2;
    std::vector<Profile> data(n);
    for (auto& p : data) {
        std::size_t k;
        if (!(std::cin >> p.type >> k) || !k) return 2;
        for (Bits& a : p.full)
            if (!(std::cin >> a) || !a || a >> 29) return 2;
        p.avoid.resize(k);
        for (auto& m : p.avoid)
            for (int j = 0; j < 4; ++j)
                if (!(std::cin >> m[j]) || (m[j] & ~p.full[j])) return 2;
    }
    std::vector<Segment> rows;
    for (const auto& a : data) for (const auto& b : data) {
        Segment s;
        s.full = product(a.full, b.full);
        s.short_goal = target(s.full, true);
        s.goal = target(s.full);
        s.even = s.full[0] & 0x5555555555555555ULL;
        s.begins_b = a.type == 'B';
        for (const Matrix& x : a.avoid) for (const Matrix& y : b.avoid) {
            Matrix u = product(x, b.full), v = product(a.full, y), w = product(x, y);
            s.choices.push_back({u, v, w});
            s.opposite.push_back({target(u), target(v), w});
        }
        rows.push_back(std::move(s));
    }
    Bits total = 0, balanced = 0, long_test = 0;
    for (const Segment& p : rows) if (p.begins_b) for (const Segment& q : rows) {
        ++total;
        if (p.even != q.even) continue;
        ++balanced;
        if (intersect(p.short_goal, q.full)) continue;
        ++long_test;
        for (const Choice& x : p.choices) {
            if (intersect(x.both, q.goal)) continue;
            for (const Choice& y : q.opposite) {
                if (intersect(y.both, p.goal) || intersect(x.first, y.second) ||
                    intersect(x.second, y.first)) continue;
                std::cerr << "Surviving protected square\n";
                return 1;
            }
        }
    }
    std::cout << "B square profiles " << total << " balanced " << balanced
              << " needing 32 " << long_test << " survivors 0\n";
    return long_test ? 0 : 2;
}
