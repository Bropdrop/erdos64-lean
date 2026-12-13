// Grow the segment Y-D-X-W from a distinguished D with both joins included.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Bits = __uint128_t;
using Word = uint64_t;

// All sums below 128. Every length subsequently added is nonnegative.
Bits add(Bits a, Word b) {
    Bits s = 0;
    for (; b; b &= b-1) s |= a << __builtin_ctzll(b);
    return s;
}

// An outside contribution h works if bit 128-h is set after translation.
bool hits(Bits x, int lo, int hi) {
    Bits good = (x << 112) | (x << 96) | (x << 64) | x;
    Bits wanted = ((Bits(1) << (hi-lo+1))-1) << (128-hi);
    return (good & wanted) == wanted;
}

int main() {
    int n, m, k;
    if (!(cin >> n >> m >> k) || n < 1 || m < 1 || k < 1) abort();
    vector<array<Bits,4>> full(n);
    vector<array<Word,2>> ends(m);
    vector<array<Word,4>> middle(k);
    for (auto &p : full)
        for (auto &t : p) {
            Word a,b;
            if (!(cin >> a >> b)) abort();
            t = (Bits(b) << 64) | a;
        }
    for (auto &p : ends)
        for (Word &v : p) if (!(cin >> v)) abort();
    for (auto &p : middle)
        for (Word &v : p) if (!(cin >> v)) abort();

    long long pairs = 0, triples = 0, four = 0;
    for (const auto &p : full)
        for (const auto &y : ends)
            for (int i = 0; i < 2; ++i) {
                // Row of D is the end bit coming from X, column that from Y.
                ++pairs;
                Bits f = add(p[0], y[i]) | add(p[1], y[1-i]);
                Bits g = add(p[2], y[i]) | add(p[3], y[1-i]);
                if (hits(f,3,71) && hits(g,3,71)) continue;

                for (const auto &x : middle)
                    for (int j = 0; j < 2; ++j) {
                        // The two possible ends presented by W.
                        ++triples;
                        Bits a = add(f, x[j]) | add(g, x[1-j]);
                        Bits b = add(f, x[2+j]) | add(g, x[3-j]);
                        if (hits(a,2,59) && hits(b,2,59)) continue;

                        for (const auto &w : ends)
                            for (int t = 0; t < 2; ++t) {
                                ++four;
                                if (!hits(add(a,w[t]) | add(b,w[1-t]),1,47)) abort();
                            }
                    }
            }
    cout << "pairs " << pairs << " triples " << triples << " quadruples " << four << endl;
}
