// Odd returns in the proof in README.md. The Python driver performs the
// single-return and span checks, runs this program and compares the masks.
#include <algorithm>
#include <array>
#include <bitset>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using Mask = std::array<int, 12>;
// At most 23 interior and 5 other blocks, at most 12 vertices per block.
using Bits = std::bitset<337>;

int distance(int a, int b) {
    int d = std::max(a, b) - std::min(a, b);
    return std::min(d, 12 - d);
}

struct Lengths {
    Bits sums{1};
    int parity = 0;
    Lengths with(int d) const {
        Bits more = sums << (1 + d);
        if (d > 0) more |= sums << (13 - d);
        return {more, parity ^ ((1 + d) % 2)};
    }
    bool even_failure() const {
        if (parity) return false;
        for (int p = 4; p <= 336; p *= 2)
            if (sums.test(p)) return false;
        return true;
    }
};

struct Event {
    int x, corner, child, angle;
};

struct Search {
    int t, span;
    int word[25]{}; // positions 0 and span have no prescribed turn
    // [first][last][pivot distance][child count][first angle][last angle]
    bool possible[25][25][12][3][7][7]{};
    std::set<Mask> masks;
    std::set<std::array<int, 6>> excluded;
    long long words = 0, pairs = 0, nodes = 0;

    // Precompute the comparison for each pair of target positions.
    void prepare(int x, int y) {
        Lengths path;
        for (int z = x+1; z < y; ++z) path = path.with(word[z]);
        for (int h = 0; h <= 2; ++h) {
            for (int d = 1; d <= (h ? 6 : 11); ++d) {
                // Indices 7..11 encode the exceptional comparison with
                // two child arcs. All fixed totals are even.
                constexpr int pivot[] = {0,1,2,3,4,5,6,5,6,5,6,6};
                constexpr int fixed[] = {0,0,0,0,0,0,0,4,4,8,6,8};
                auto turn = path.with(pivot[d]);
                turn.sums <<= fixed[d];
                for (int a = 0; a <= 6; ++a) {
                    auto first = turn.with(a);
                    if (x == y)
                        possible[x][y][d][h][a][0] = first.even_failure();
                    else
                        for (int b = 0; b <= 6; ++b)
                            possible[x][y][d][h][a][b] = first.with(b).even_failure();
                }
            }
            path = path.with(t);
        }
    }

    bool compatible(Event a, Event b) const {
        if (a.x > b.x) std::swap(a, b);
        int d = distance(a.corner, b.corner);
        int children = a.child + b.child;
        if (!d) {
            // Siblings use different links out of one child. The pivot
            // and the link to that child cancel.
            if (children != 2) return false;
            d = 2*t;
            children = 0;
        }
        int first = distance(a.angle, word[a.x]);
        int last = distance(b.angle, 0);
        if (a.x == b.x) {
            first = distance(a.angle, b.angle);
            last = 0;
        }
        const auto& table = possible[a.x][b.x];
        if (d >= 5 && children == 2) {
            // Asymmetric case. A longer gap forces a cycle already
            // in an alternate single return.
            if (b.x - a.x <= 12 && (a.x != b.x || first >= 5)) {
                if (t == 1 && table[d+2][0][first][last]) return true;
                if (t == 3 && table[d+4][0][first][last]) return true;
                if (t == 3 && d == 6 && table[11][0][first][last]) return true;
            }
            // Antipodal case, including one repeated exit.
            if (d == 6) {
                if ((a.x != b.x || first == 6) && table[6][0][first][last]) return true;
                if (t == 1 && a.x != b.x && table[4][0][first][last]) return true;
                if (t == 3 && a.x == b.x && first == 0) return true;
            }
        }
        if (a.x == b.x && !children && !(d == 6 && first == 6)) return false;
        return table[d][children][first][last];
    }

    // All candidates already agree with both extremes and every choice
    // in the prefix. Generate subsets in array order.
    void extend(const std::vector<Event>& choices, Mask counts, int weight) {
        ++nodes;
        if (weight > 13) throw std::runtime_error("larger odd weight");
        if (weight >= 12) masks.insert(counts);
        std::vector<Event> next;
        for (size_t k = 0; k < choices.size(); ++k) {
            if (weight + 2*int(choices.size() - k) < 12) break;
            Event e = choices[k];
            int cost = 2 - e.child;
            if (counts[e.corner] + cost > 2) continue;
            next.clear();
            for (size_t j = k+1; j < choices.size(); ++j)
                if (compatible(e, choices[j])) next.push_back(choices[j]);
            counts[e.corner] += cost;
            extend(next, counts, weight + cost);
            counts[e.corner] -= cost;
        }
    }

    void endpoints() {
        ++words;
        // When no extreme pair is possible, permuting the interior
        // turns does not change that fact. Zero span is handled alone.
        std::array<int, 6> histogram{};
        for (int z = 1; z < span; ++z) ++histogram[word[z]];
        if (span && excluded.count(histogram)) return;
        prepare(0, span);
        bool prepared = false;
        // Normalize the two extreme exit corners and their target angles.
        // All additional events retain the 12 possible angles.
        for (int j = 0; j <= 6; ++j)
        for (int h = 0; h < 2; ++h)
        for (int k = 0; k < 2; ++k)
        for (int a = 0; a <= (span ? 6 : 0); ++a)
        for (int b = 0; b <= 6; ++b) {
            Event left{0, 0, h, a}, right{span, j, k, b};
            if (!compatible(left, right)) continue;
            if (!prepared) {
                for (int x = 0; x <= span; ++x)
                    for (int y = x; y <= span; ++y) prepare(x, y);
                prepared = true;
            }
            ++pairs;
            std::vector<Event> choices;
            for (int i = 0; i < 12; ++i)
            for (int x = 0; x <= span; ++x)
            for (int c = 0; c < 2; ++c)
            for (int p = 0; p < 12; ++p) {
                Event e{x, i, c, p};
                if (compatible(left, e) && compatible(right, e))
                    choices.push_back(e);
            }
            Mask counts{};
            counts[0] += 2-h;
            counts[j] += 2-k;
            extend(choices, counts, 4-h-k);
        }
        if (span && !prepared) excluded.insert(histogram);
    }

    void generate(int index, int phase) {
        if (index >= span) {
            endpoints();
            return;
        }
        for (int d = 1; d <= 5; ++d) if (phase % 2 == 0 || phase == d) {
            word[index] = d;
            generate(index + 1, (phase+1) % 4);
        }
        word[index] = 0;
    }

    void run(int turn) {
        t = turn;
        for (span = 0; span <= 12; ++span)
            for (int phase = 0; phase < 4; ++phase) generate(1, phase);
        // Exceptional length-23 interiors have 12 flexible positions,
        // all fives apart from a possible single four.
        span = 24;
        for (int i = 1; i < span; ++i)
            word[i] = i % 2 ? 5 : (i % 4 == 2 ? 3 : 1);
        endpoints();
        for (int i = 1; i < span; i += 2) {
            word[i] = 4;
            endpoints();
            word[i] = 5;
        }
        std::cout << "Totals " << t << " " << words << " " << pairs << " " << nodes << "\n";
        for (const auto& a : masks) {
            std::cout << "Mask " << t << " ";
            for (int v : a) std::cout << v;
            std::cout << "\n";
        }
    }
};

int main() {
    for (int t : {1, 3}) {
        Search search;
        search.run(t);
    }
}
