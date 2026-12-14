// Local charge verification for wheels that may have gaps in the rim.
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
constexpr int low = 18, wildcard = 290;
constexpr int gapFlank = 4 * (wildcard+1);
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
    for (int d = 4; d <= 13; ++d)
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
    // For pricing alone a wildcard is a degree-14 vertex with no modifiers.
    labels.push_back({14, {}, {0,0}});
    for (int i = 0; i <= wildcard; ++i)
        require((labels[i].degree <= 6) == (i < low));
    static_assert(unit % 60 == 0);
    std::array<int64_t,wildcard+1> bonus{};
    for (auto t : modifiers) {
        require(low <= t.label && t.label < wildcard && t.extra >= 0);
        bonus[t.label] += t.extra;
        require(bonus[t.label] <= unit/30);
    }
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
    // At a triangle through a high site with two 7s, its corner
    // opposite the high site sees two 7s. Each other corner sees
    // the high site and one 7. Try both routes through this triangle.
    for (int side : {0,1}) {
        int possible = 0;
        for (int i = 0; i < wildcard; ++i) {
            auto v = labels[i];
            if (v.counts[2] < 2-side || v.counts[0] < side) continue;
            Interval outside = v.sum - turn[2] - turn[side ? 0 : 2];
            Interval detour{side ? 4 : 6,15};
            if (!(outside+detour).allowed()) continue;
            ++possible;
            require(v.degree >= (side ? 12 : 8));
            require(donation[i][2][0] >= unit/(side ? 2 : 4));
            if (side) {
                require(donation[i][0][0] >= unit/2);
                require(bonus[i] == 0);
            }
        }
        std::cout << (side ? "side" : "opposite") << " labels " << possible << '\n';
    }
    for (auto [a,b,l,r,g] : transfers) {
        require(0 <= a && a < b && b < low);
        require(0 <= l && l <= r && r <= gapFlank);
        require(edge.emplace(std::array<int,4>{a,b,l,r}, g).second);
        require(edge.emplace(std::array<int,4>{b,a,l,r}, -g).second);
        floorPay[a][b] = std::min(floorPay[a][b], g);
        floorPay[b][a] = std::min(floorPay[b][a], -g);
    }
}

struct Wheel {
    const int center, d;
    // Gap i is a nontriangular face (U[i]=0). Otherwise the
    // edge from i to i+1 has face types U[i] and V[i].
    int gapMask = 0;
    bool gap(int i) const { return (gapMask >> i) & 1; }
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
            int a = gap(l) ? gapFlank : 4*id.at(l)+U[l];
            int b = gap(i) ? gapFlank : 4*id.at(r)+U[i];
            auto it = edge.find({center,x,std::min(a,b),std::max(a,b)});
            return it == edge.end() ? 0 : it->second;
        }
        auto share = [&](int j, int f) {
            int u = U[f];
            if (gap(f)) return donation[x][0][0]/2 + unit/5;
            bool e = j < known && labels[center].counts == special
                                && labels[id.at(j)].counts == special;
            int divisor = j < known && id.at(j) >= low ? 1 : 2;
            return donation[x][u][e] / divisor;
        };
        return share(l,l) + share(r,i);
    }

    bool solvent(int known) const {
        int64_t balance = unit * (d-6) + later[known];
        for (int i = 0; i < d; ++i) {
            if (gap(i)) balance += unit/2;
            if (i < known) balance += income(i,id[i],known);
        }
        return balance >= 0;
    }

    // Determine whether the known incident faces at position i fit its
    // label. Exterior bits with indices strictly below fixed are known.
    bool fits(int i, int x, int fixed) const {
        if (x == wildcard) return true;
        Counts remaining = labels[x].counts;
        for (int j : {prev(i),i}) {
            if (--remaining.at(U.at(j)) < 0) return false;
            if (!gap(j) && j < fixed && --remaining.at(V.at(j)) < 0) return false;
        }
        return true;
    }

    // A proper run can be used without its center only if it is connected.
    // For a full run the only test here is the whole wheel.
    bool segment(int first, int n) const {
        Interval rim{0,0}, spokes{0,0};
        bool connected = true;
        for (int k = 0; k < n; ++k) {
            int j = (first+k)%d;
            if (id[j] == wildcard) return true;
            rim = rim + labels[id[j]].sum;
            spokes = spokes + spoke(j);
            if (k > 0 || n == d) {
                if (gap(prev(j))) connected = false;
                else rim = rim - turn[U[prev(j)]] - turn[V[prev(j)]];
            }
        }
        if (n < d && connected && !rim.allowed()) return false;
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
                if (gap(d-1) && t) break;
                V.at(d-1) = t;
                if (!fits(0,id[0],d) || !fits(d-1,id.at(d-1),d)) continue;
                if (!segment(0,d)) continue;
                bool ok = true;
                for (int l = 1; l < d && ok; ++l)
                    for (int n = d-l+1; n < d && ok; ++n) ok = segment(l,n);
                if (ok) {
                    std::cerr << "Unfunded center " << center << " gaps " << gapMask;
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
                if (gap(i-1) && t) break;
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
            for (gapMask = 0; gapMask < (1 << d); ++gapMask) {
                bool legal = true;
                for (int j = 0; j < d; ++j)
                    if (gap(j) && (U[j] != 0 || gap(prev(j)))) legal = false;
                if (!legal) continue;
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
