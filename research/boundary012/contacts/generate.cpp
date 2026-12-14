// Propose a certificate. The verifier uses only the public problem parameters
// and the path witnesses, and does not trust the generator's search order.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>

using Mask = std::uint64_t;
constexpr int CAP = 39;
std::array<Mask, CAP> graph{}, options{};
std::array<int, 14> path{};

Mask bit(int i) { return Mask(1) << i; }
int take(Mask &x) {
    int j = __builtin_ctzll(x);
    x &= x-1;
    return j;
}

int witness(int u, int v, Mask seen, int depth) {
    if ((depth == 2 || depth == 6 || depth == 14) && (graph[u] & bit(v)))
        return depth + 1;
    if (depth == 14) return 0;
    Mask choices = graph[u] & ~seen;
    while (choices) {
        int next = take(choices);
        path[depth] = next;
        int found = witness(next, v, seen | bit(next), depth + 1);
        if (found) return found;
    }
    return 0;
}

void exclude(Mask required) {
    if (!required) {
        // The checker independently tests the terminal path lengths here.
        std::cout.put(char(255));
        return;
    }
    int u = __builtin_ctzll(required);
    std::cout.put(char(u));
    Mask ends = options[u];
    while (ends) {
        int v = take(ends);
        int k = witness(u, v, bit(u) | bit(v), 0);
        std::cout.put(char(k));
        if (k) {
            for (int i = 0; i < k-1; ++i) std::cout.put(char(path[i]));
            continue;
        }
        graph[u] |= bit(v);
        graph[v] |= bit(u);
        exclude(required & ~(bit(u) | bit(v)));
        graph[u] ^= bit(v);
        graph[v] ^= bit(u);
    }
}

int main(int argc, char** argv) {
    if (argc != 3) return 1;
    const int n = std::atoi(argv[1]);
    if (n < 3 || n > CAP) return 1;
    const int span = std::atoi(argv[2]);
    if (span != 8 && span != 9) return 1;
    const bool ring = n < (span == 8 ? 36 : 39);
    Mask required = 0;
    for (int i = 0; i < n; ++i) {
        if (ring || (span <= i && i < n-span)) required |= bit(i);
        for (int j = 0; j < n; ++j) {
            int d = std::abs(i-j);
            if (ring) d = std::min(d, n-d);
            if (d == 1) graph[i] |= bit(j);
            if (2 <= d && d <= span) options[i] |= bit(j);
        }
    }
    exclude(required);
    return std::cout ? 0 : 1;
}
