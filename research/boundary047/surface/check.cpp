// Strict local charge verification for the four passage intervals.
// Adapted from boundary046/wheel. The wildcard starts at degree 15.
// Replay needs only this file, rules.h, and a C++17 compiler.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
#include "rules.h"

namespace {
using std::int64_t;
using std::uint64_t;
using Counts = std::array<int,4>;
constexpr int low = 18, wildcard = 419;
constexpr Counts special = {4,1,0,0};

void require(bool test) {
    if (!test) throw std::logic_error("invalid certificate");
}

struct Interval {
    int a, b;
    Interval operator+(Interval y) const { return {a+y.a, b+y.b}; }
    Interval operator-(Interval y) const { return {a-y.a, b-y.b}; }
    bool allowed() const {
        for (int p : {4, 8, 16, 32, 64})
            if (a <= p && p <= b) return false;
        return true;
    }
};
constexpr Interval turn[] = {{1,1}, {2,3}, {4,7}, {6,15}};

struct Label {
    int degree;
    Counts counts;
    Interval sum;
};
std::vector<Label> labels;
int64_t donation[wildcard+1][4][2]; // donor, face type, special angle
std::map<std::array<int,4>, int64_t> edge;
int64_t floorPay[low][low];         // lower bound ignoring both flanks

void install() {
    static_assert(unit > 0 && unit % 25 == 0);
    for (int d = 4; d <= 14; ++d)
        for (int x = 0; x <= d; ++x)
            for (int y = 0; y <= d-x; ++y)
                for (int z = 0; z <= d-x-y; ++z) {
                    Counts c{x,y,z,d-x-y-z};
                    Interval sum{0,0};
                    for (int t = 0; t < 4; ++t)
                        for (int n = 0; n < c[t]; ++n) sum = sum + turn[t];
                    if (sum.allowed()) labels.push_back({d,c,sum});
                }
    require(labels.size() == wildcard);
    // For pricing alone a wildcard is a degree-15 vertex with no modifiers.
    labels.push_back({15, {}, {0,0}});
    for (int i = 0; i <= wildcard; ++i)
        require((labels[i].degree <= 6) == (i < low));
    for (auto t : modifiers)
        require(low <= t.label && t.label < wildcard && t.extra >= 0);
    for (int i = low; i <= wildcard; ++i) {
        const auto &v = labels[i];
        int d = v.degree;
        for (int u = 0; u < 4; ++u) for (int e : {0,1}) {
            int64_t numerator = unit * (d-6);
            for (auto t : modifiers) if (t.label == i) {
                numerator += d * t.shift[u];
                for (int j = 0; j < 4; ++j) numerator -= v.counts[j] * t.shift[j];
                numerator += d * (5*e-3) * t.extra;
            }
            require(numerator >= 0 && numerator % (2*d) == 0);
            donation[i][u][e] = numerator / d;
        }
    }
    for (auto [a,b,l,r,g] : transfers) {
        require(0 <= a && a < b && b < low);
        require(0 <= l && l <= r && r < 4*(wildcard+1));
        require(edge.emplace(std::array<int,4>{a,b,l,r}, g).second);
        require(edge.emplace(std::array<int,4>{b,a,l,r}, -g).second);
        floorPay[a][b] = std::min(floorPay[a][b], g);
        floorPay[b][a] = std::min(floorPay[b][a], -g);
    }
}

struct Wheel {
    const int center, d;
    // Rim edge i joins i to i+1. Its faces have types U[i]
    // towards the center and V[i] on the other side.
    std::array<int,6> U{}, V{}, id{};
    std::vector<int> choices[6];
    int64_t later[7]{};
    uint64_t masks = 0, prefixes = 0, funded = 0;

    explicit Wheel(int i) : center(i), d(labels[i].degree) {}
    int prev(int i) const { return (i+d-1)%d; }
    int next(int i) const { return (i+1)%d; }
    Interval spoke(int i) const { return turn[U[prev(i)]] + turn[U[i]]; }

    // For a low neighbor use the minimum signed payment when either
    // flank is unknown. For a donor, an unknown flank means no special
    // bonus and possibly having to split the allocation in half.
    int64_t income(int i, int x, int known) const {
        int l = prev(i), r = next(i);
        if (x < low) {
            if (l >= known || r >= known) return floorPay[center][x];
            int a = 4*id.at(l)+U[l], b = 4*id.at(r)+U[i];
            auto it = edge.find({center,x,std::min(a,b),std::max(a,b)});
            return it == edge.end() ? 0 : it->second;
        }
        auto share = [&](int j, int u) {
            bool e = j < known && labels[center].counts == special
                                && labels[id.at(j)].counts == special;
            int divisor = j < known && id.at(j) >= low ? 1 : 2;
            return donation[x][u][e] / divisor;
        };
        return share(l,U[l]) + share(r,U[i]);
    }

    bool solvent(int known) const {
        int64_t balance = unit * (d-6) + later[known];
        for (int i = 0; i < known; ++i) balance += income(i,id[i],known);
        return balance >= unit / 25;
    }

    // Determine whether the known incident faces at position i fit its
    // label. Exterior bits with indices strictly below fixed are known.
    bool fits(int i, int x, int fixed) const {
        if (x == wildcard) return true;
        Counts remaining = labels[x].counts;
        for (int j : {prev(i),i}) {
            if (--remaining.at(U.at(j)) < 0) return false;
            if (j < fixed && --remaining.at(V.at(j)) < 0) return false;
        }
        return true;
    }

    // A proper consecutive run induces a path with a fan above it.
    // For a full run the only test here is the whole wheel.
    bool segment(int first, int n) const {
        Interval rim{0,0}, spokes{0,0};
        for (int k = 0; k < n; ++k) {
            int j = (first+k)%d;
            if (id[j] == wildcard) return true;
            rim = rim + labels[id[j]].sum;
            spokes = spokes + spoke(j);
            if (k > 0 || n == d) rim = rim - turn[U[prev(j)]] - turn[V[prev(j)]];
        }
        if (n < d && !rim.allowed()) return false;
        return (rim + labels[center].sum - spokes).allowed();
    }

    // The first i labels and max(0,i-1) exterior bits are fixed.
    void visit(int i) {
        ++prefixes;
        if (solvent(i)) {
            ++funded;
            return;
        }
        if (i == d) {
            for (int t = 0; t < 4; ++t) {
                V.at(d-1) = t;
                if (!fits(0,id[0],d) || !fits(d-1,id.at(d-1),d)) continue;
                if (!segment(0,d)) continue;
                bool ok = true;
                for (int l = 1; l < d && ok; ++l)
                    for (int n = d-l+1; n < d && ok; ++n) ok = segment(l,n);
                if (ok) {
                    std::cerr << "Unfunded center " << center;
                    for (int j = 0; j < d; ++j)
                        std::cerr << " " << id[j] << "/" << U[j] << "/" << V[j];
                    std::cerr << "\n";
                    throw std::logic_error("unfunded legal wheel");
                }
            }
            return;
        }
        for (int x : choices[i]) {
            id[i] = x;
            bool ok = true;
            // Induced three-vertex paths through the center.
            for (int j = 0; j < i-1; ++j) {
                if (j == 0 && i == d-1) continue;
                if (x == wildcard || id[j] == wildcard) continue;
                Interval p = labels[center].sum + labels[x].sum + labels[id[j]].sum;
                if (!(p - spoke(j) - spoke(i)).allowed()) ok = false;
            }
            if (!ok) continue;
            if (i == 0) {
                visit(1);
                continue;
            }
            for (int t = 0; t < 4; ++t) {
                V[i-1] = t;
                if (!fits(i,x,i) || !fits(i-1,id[i-1],i)) continue;
                bool pass = true;
                for (int n = 2; n <= i+1 && n < d && pass; ++n)
                    pass = segment(i+1-n,n);
                if (pass) visit(i+1);
            }
        }
    }

    void check() {
        require(4 <= d && d <= 6);
        for (int mask = 0; mask < (1 << (2*d)); ++mask) {
            Counts counts{};
            int rotation = mask;
            bool canonical = true;
            for (int i = 0; i < d; ++i) {
                U[i] = (mask >> (2*i)) & 3;
                ++counts[U[i]];
                rotation = (rotation >> 2) | ((rotation & 3) << (2*d-2));
                if (rotation < mask) canonical = false;
            }
            if (!canonical || counts != labels[center].counts) continue;
            ++masks;
            for (int i = d-1; i >= 0; --i) {
                choices[i].clear();
                int64_t least = unit * 100;
                for (int x = 0; x <= wildcard; ++x) {
                    if (!fits(i,x,0)) continue;
                    if (x != wildcard &&
                        !(labels[center].sum + labels[x].sum - spoke(i)).allowed()) continue;
                    choices[i].push_back(x);
                    least = std::min(least,income(i,x,0));
                }
                require(!choices[i].empty());
                later[i] = least + later[i+1];
            }
            visit(0);
        }
        require(masks > 0);
        std::cout << center << " masks " << masks << " prefixes " << prefixes
                  << " funded " << funded << '\n';
    }
};
} // namespace

int main() {
    install();
    for (int i = 0; i < low; ++i) Wheel(i).check();
}
