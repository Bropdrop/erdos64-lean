// Endpoint sets of lengths below 128. See README.md for the segment bounds.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using namespace std;
using Bits = __uint128_t;
using State = array<Bits, 2>;
using Pair = array<State, 2>;
using Profile = vector<int>;
using Rows = vector<Profile>;

Rows read_rows() {
    int n;
    if (!(cin >> n) || n < 1) abort();
    Rows p(n);
    for (auto &r : p) {
        int m;
        if (!(cin >> m) || m < 1) abort();
        r.resize(m);
        for (int &v : r)
            if (!(cin >> v) || v < 4 || v / 4 >= 128) abort();
    }
    return p;
}

Pair extend(Pair prev, const Profile &path) {
    Pair next = {};
    for (int j = 0; j < 2; j++) {
        auto s = prev[j];
        s = {s[0] | (s[1] << 1), s[1] | (s[0] << 1)};
        for (int x : path)
            next[j][x & 1] |= s[(x >> 1) & 1] << (x / 4);
    }
    return next;
}

int low(Bits x) {
    return uint64_t(x) ? __builtin_ctzll(uint64_t(x)) : 64 + __builtin_ctzll(uint64_t(x >> 64));
}

int high(Bits x) {
    return x >> 64 ? 127 - __builtin_clzll(uint64_t(x >> 64)) : 63 - __builtin_clzll(uint64_t(x));
}

bool test(Pair states, int limit, bool flexible) {
    constexpr Bits R = ~Bits(0) / 15; // every fourth bit starting at zero
    int l = 0, h = 128;
    for (auto s : states)
        for (int v = 0; v < 2; v++) {
            Bits t = s[v] | (s[1-v] << 1);
            if (!t) return false;
            for (int i = 0; i < 4; i++) {
                if (!flexible && !(t & ((R | (R << 2)) << (i % 2)))) continue;
                Bits w = t & (t >> 4) & (R << i);
                if (!w) return false;
                int a = low(w);
                if (a > 40) return false;
                w &= (Bits(1) << (a+53)) - 1;
                l = max(l, a);
                h = min(h, high(w));
            }
        }
    return 2*l - h <= limit;
}

void run(const Rows &first, const Rows &all, bool flex) {
    Pair unit = {State{1,0}, State{0,1}};
    int limit = flex ? 33 : 23;
    long long pairs = 0, triples = 0, quads = 0;
    for (auto &a : first) {
        auto s = extend(unit, a);
        for (auto &b : all) {
            auto t = extend(s, b);
            pairs++;
            if (test(t, limit, flex)) continue;
            for (auto &c : all) {
                auto z = extend(t, c);
                triples++;
                if (test(z, limit+3, flex)) continue;
                for (auto &d : all) {
                    quads++;
                    if (!test(extend(z, d), limit+6, flex)) abort();
                }
            }
        }
    }
    cout << "flexible " << flex << " pairs " << pairs << " triples " << triples
         << " quadruples " << quads << endl;
}

// The first position is the flexible block made by the last grouping.
void last_group(const Rows &first, const Rows &all) {
    Pair unit = {State{1,0}, State{0,1}};
    long long pairs = 0, triples = 0;
    for (auto &a : first) {
        auto s = extend(unit, a);
        if (test(s, 27, true)) continue;
        for (auto &b : all) {
            auto t = extend(s, b);
            pairs++;
            if (test(t, 30, true)) continue;
            for (auto &c : all) {
                triples++;
                if (!test(extend(t, c), 33, true)) abort();
            }
        }
    }
    cout << "last grouping singles " << first.size() << " pairs " << pairs
         << " triples " << triples << endl;
}

int main() {
    auto ordinary = read_rows();
    auto signed_new = read_rows();
    auto flexible = read_rows();
    ordinary.insert(ordinary.end(), signed_new.begin(), signed_new.end());
    run(signed_new, ordinary, false);
    ordinary.insert(ordinary.end(), flexible.begin(), flexible.end());
    run(flexible, ordinary, true);
    auto last = read_rows();
    ordinary.insert(ordinary.end(), last.begin(), last.end());
    last_group(last, ordinary);
}
