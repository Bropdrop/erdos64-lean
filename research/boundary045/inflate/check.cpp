// Exhaustive wheel test for a cubic graph with selected vertices
// expanded to triangles. See README.md. All payments are integers
// in units of 1 / 720720. The rule table is part of the certificate.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
#include "rules.h"

namespace {
using std::int64_t;
using std::uint64_t;

void require(bool test) {
    if (!test) throw std::logic_error("invalid certificate");
}

// d is degree, m counts marked triangles incident to a vertex.
// 1400 is a wildcard for all large or boundary neighbors.
struct Label {
    int d, m;
    int code() const { return 100 * d + m; }
    bool wildcard() const { return d == 14; }
    bool small() const { return d <= 6; }
};
constexpr int total = 52, smallCount = 8;
std::vector<Label> labels;
int64_t donation[total][2][2];  // label, face bit, special angle
int64_t edge[smallCount][smallCount][2*total][2*total];
int64_t floorPay[smallCount][smallCount]; // over all possible flanks

bool allowed(int length, int marks) {
    for (int p : {4, 8, 16, 32})
        if (length + marks <= p && p <= length + 2 * marks) return false;
    return true;
}

int indexOf(int id) {
    for (int i = 0; i < total; ++i)
        if (labels[i].code() == id) return i;
    throw std::logic_error("missing label");
}

int flank(int code) {
    require(code % 10 <= 1);
    return 2 * indexOf(code / 10) + code % 10;
}

void install() {
    for (int d = 4; d <= 13; ++d)
        for (int m = 0; m <= d; ++m)
            if (allowed(d, m)) labels.push_back({d, m});
    labels.push_back({14, 0});
    require(labels.size() == total);
    for (int i = 0; i < total; ++i)
        require(labels[i].small() == (i < smallCount));
    for (auto t : terms) {
        Label x = labels[indexOf(t.id)];
        require(!x.wildcard() && !x.small() && t.extra >= 0);
    }
    for (int i = smallCount; i < total; ++i) {
        auto [d, m] = labels[i];
        for (int mark : {0, 1}) for (int special : {0, 1}) {
            int64_t amount = unit * (d - 6);
            for (auto t : terms) if (t.id == labels[i].code()) {
                amount += t.shift * (d * mark - m);
                amount += d * (5 * special - 3) * t.extra;
            }
            require(amount >= 0 && amount % (2 * d) == 0);
            donation[i][mark][special] = amount / d;
        }
    }
    for (auto rule : rules) {
        int i = indexOf(rule.a), j = indexOf(rule.b);
        int l = flank(rule.left), r = flank(rule.right);
        require(i < j && j < smallCount && !edge[i][j][l][r]);
        edge[i][j][l][r] = edge[i][j][r][l] = rule.gain;
        edge[j][i][l][r] = edge[j][i][r][l] = -rule.gain;
        floorPay[i][j] = std::min(floorPay[i][j], int64_t(rule.gain));
        floorPay[j][i] = std::min(floorPay[j][i], -int64_t(rule.gain));
    }
}

struct Wheel {
    // Rim edge i joins i to i+1. U and V are the two incident
    // face bits, with U on the side towards the center.
    int center, d, m;
    std::array<int, 6> U{}, V{}, id{};
    std::vector<int> choices[6];
    int64_t future[7]{};
    uint64_t words = 0, prefixes = 0, solvent = 0;

    explicit Wheel(int root)
        : center(root), d(labels[root].d), m(labels[root].m) {}

    int prev(int i) const { return (i + d - 1) % d; }
    int next(int i) const { return (i + 1) % d; }
    int common(int i) const { return U[prev(i)] + U[i]; }
    Label at(int i) const { return labels[id.at(i)]; }

    // Contribution from this neighbor alone. For an unfinished
    // low-low edge use a lower bound valid for any flank labels.
    int64_t income(int i, int x, int known) const {
        int l = prev(i), r = next(i);
        if (labels[x].small()) {
            if (l >= known || r >= known) return floorPay[center][x];
            return edge[center][x][2*id[l]+U[l]][2*id[r]+U[i]];
        }
        // A large neighbor gives one share on either incident face.
        auto share = [&](int j, int bit) {
            bool bonus = j < known && labels[center].code() == 501 && at(j).code() == 501;
            int div = j < known && !at(j).small() ? 1 : 2;
            return donation[x][bit][bonus] / div;
        };
        return share(l, U[l]) + share(r, U[i]);
    }

    bool funded(int known) const {
        int64_t balance = unit * (d - 6) + future[known];
        for (int i = 0; i < known; ++i) balance += income(i, id[i], known);
        return balance >= 0;
    }

    // Test a rim path, then the same vertices with the center.
    // For the entire rim test only the full wheel.
    bool segment(int first, int n) const {
        int degrees = 0, marks = 0, spokes = 0;
        for (int k = 0; k < n; ++k) {
            int j = (first + k) % d;
            if (at(j).wildcard()) return true;
            degrees += at(j).d;
            marks += at(j).m;
            spokes += common(j);
            if (k != 0 || n == d) marks -= U[prev(j)] + V[prev(j)];
        }
        if (n < d && !allowed(degrees - 2*(n-1), marks)) return false;
        int edges = n == d ? 2*d : 2*n-1;
        return allowed(d + degrees - 2*edges, m + marks - spokes);
    }

    // At i the first i rim labels and first i-1 exterior
    // bits have been chosen. Complete all remaining choices.
    void visit(int i) {
        ++prefixes;
        if (funded(i)) {
            ++solvent;
            return;
        }
        if (d < 4 || d > 6) throw std::logic_error("invalid wheel order");
        if (i == d) {
            for (int bit : {0, 1}) {
                V.at(d-1) = bit;
                if (!possible(0, 2) || !possible(d-1, 2)) continue;
                if (!segment(0, d)) continue;
                bool ok = true;
                for (int l = 1; l < d && ok; ++l)
                    for (int n = d-l+1; n < d && ok; ++n) ok = segment(l, n);
                if (ok) {
                    std::cerr << "Unfunded center " << labels[center].code();
                    for (int j = 0; j < d; ++j)
                        std::cerr << " " << at(j).code() << "/" << U[j] << "/" << V[j];
                    std::cerr << "\n";
                    throw std::logic_error("unfunded legal wheel");
                }
            }
            return;
        }

        for (int x : choices[i]) {
            id[i] = x;
            // Paths through center with nonconsecutive ends.
            bool ok = true;
            for (int j = 0; j < i-1; ++j) {
                if (j == 0 && i == d-1) continue;
                if (at(i).wildcard() || at(j).wildcard()) continue;
                if (!allowed(d + at(j).d + at(i).d - 4,
                             m + at(j).m + at(i).m - common(j) - common(i))) ok = false;
            }
            if (!ok) continue;
            if (i == 0) {
                visit(1);
                continue;
            }
            for (int bit : {0, 1}) {
                V[i-1] = bit;
                if (!possible(i, 1) || !possible(i-1, i == 1 ? 1 : 2)) continue;
                bool pass = true;
                for (int n = 2; n <= i+1 && n < d && pass; ++n)
                    pass = segment(i+1-n, n);
                if (pass) visit(i+1);
            }
        }
    }

    // Include the two spokes' face bits and one or both
    // exterior bits already fixed at rim position j.
    bool possible(int j, int count) const {
        if (at(j).wildcard()) return true;
        int used = common(j);
        if (count == 2) used += V[prev(j)] + V[j];
        else used += j == 0 ? V[0] : V[prev(j)];
        return used <= at(j).m && at(j).m <= used + at(j).d - 2 - count;
    }

    void check() {
        for (int mask = 0; mask < (1<<d); ++mask) {
            int ones = 0, rotation = mask;
            bool canonical = true;
            for (int i = 0; i < d; ++i) {
                U[i] = (mask>>i)&1;
                ones += U[i];
                rotation = (rotation>>1) | ((rotation&1)<<(d-1));
                if (rotation < mask) canonical = false;
            }
            if (!canonical || ones != m) continue;
            ++words;
            for (int i = d-1; i >= 0; --i) {
                choices[i].clear();
                int64_t least = 0;
                for (int x = 0; x < total; ++x) {
                    auto [q, t] = labels[x];
                    if (!labels[x].wildcard() && (t < common(i) || t > common(i)+q-2 ||
                        !allowed(d+q-2, m+t-common(i)))) continue;
                    choices[i].push_back(x);
                    least = std::min(least, income(i, x, 0));
                }
                future[i] = least + future[i+1];
            }
            visit(0);
        }
        std::cout << labels[center].code() << " masks " << words
                  << " prefixes " << prefixes << " funded " << solvent << '\n';
    }
};
} // namespace

int main() {
    install();
    for (int i = 0; i < smallCount; ++i) Wheel(i).check();
}
