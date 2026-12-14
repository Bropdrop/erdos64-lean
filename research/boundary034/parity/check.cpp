// C++17. See unique.md for the reduction, search space and rejection tests.
#include <array>
#include <iostream>
#include <vector>

using namespace std;
using Triple = array<int, 3>;

int d, n, kind[3], axes[3], offset;
long long shapes, eligible, calls;
vector<int> color[3];
vector<Triple> triples;
vector<int> chosen;

// At most 9 special rows and 10 in each color.
int label[40], deg[40], leftCount[40], linkId[40][40];

bool legal(int index) {
    // linkId is zero for no common column, -1 for the special column,
    // or the index plus one for an ordinary column.
    for (int u : triples[index]) if (deg[u] == 3) return false;
    for (int a = 0; a < 3; ++a) {
        int u = triples[index][a], v = triples[index][(a+1)%3];
        if (linkId[u][v]) return false;
        for (int x = 0; x < n; ++x) if (linkId[u][x])
            for (int y = 0; y < n; ++y) {
                int i = linkId[u][x], j = linkId[x][y], k = linkId[y][v];
                if (j && k && i != j && i != k && j != k && x != v && y != u)
                    return false;
            }
    }
    return true;
}

void modify(int index, int sign) {
    for (int u : triples[index]) {
        deg[u] += sign;
        for (int v : triples[index]) if (u != v)
            linkId[u][v] = sign == 1 ? index + 1 : 0;
    }
}

bool search(int k, int need) {
    ++calls;
    if (int(triples.size()) - k < need) return false;
    for (int i = 0; i < n; ++i)
        if (deg[i] + leftCount[i] < 2 || (need == 0 && deg[i] < 2)) return false;
    if (need == 0) return true;

    for (int x : triples[k]) --leftCount[x];
    if (legal(k)) {
        chosen.push_back(k);
        modify(k, 1);
        if (search(k+1, need-1)) return true;
        modify(k, -1);
        chosen.pop_back();
    }
    if (search(k+1, need)) return true;
    for (int x : triples[k]) ++leftCount[x];
    return false;
}

bool test() {
    n = d;
    for (int c = 0; c < 3; ++c) {
        color[c].clear();
        auto add = [c](int x) {
            color[c].push_back(n);
            label[n++] = x;
        };
        if (kind[c] != 1) add(0);
        for (int bits = axes[c]; bits; bits &= bits-1) {
            int bit = bits & -bits;
            add(kind[c] == 3 ? (axes[c] ^ bit) : bit);
        }
        if (kind[c] == 2) add(axes[c]);
    }
    int need = n - d - 2;
    if (need < d + 4) return false;
    ++shapes;
    triples.clear();
    for (const auto& C : color)
        for (int i : C) for (int j : C) if (i < j) {
            unsigned diff = label[i] ^ label[j];
            if (__builtin_popcount(diff) == 1)
                triples.push_back({__builtin_ctz(diff), i, j});
        }
    for (int i : color[0]) for (int j : color[1]) for (int k : color[2])
        if ((label[i] ^ label[j] ^ label[k]) == offset) triples.push_back({i,j,k});

    if (int(triples.size()) < need) return false;
    for (int i = 0; i < n; ++i) {
        deg[i] = int(i < d);
        leftCount[i] = 0;
        for (int j = 0; j < n; ++j) linkId[i][j] = i < d && j < d && i != j ? -1 : 0;
    }
    for (const auto& t : triples) for (int i : t) ++leftCount[i];
    for (int i = 0; i < n; ++i) if (deg[i] + leftCount[i] < 2) return false;
    ++eligible;
    return search(0, need);
}

bool generate(int axis, int lo) {
    for (int c = 0; c < 3; ++c) if (kind[c] >= 2) {
        int need = kind[c] - __builtin_popcount(axes[c]);
        if (need < 0 || need > d - axis) return false;
    }
    if (axis == d) return test();

    for (int mask = lo; mask < 16; ++mask) {
        bool covered = false;
        for (int c = 0; c < 3; ++c)
            if ((kind[c] == 0 || kind[c] == 2) && (mask >> c & 1)) covered = true;
        if (!covered) continue;
        for (int c = 0; c < 3; ++c) axes[c] |= (mask >> c & 1) << axis;
        offset |= (mask >> 3) << axis;
        if (generate(axis+1, mask)) return true;
        for (int c = 0; c < 3; ++c) axes[c] &= ~(1 << axis);
        offset &= ~(1 << axis);
    }
    return false;
}

int main() {
    cout << "d shapes eligible search_calls survivors\n";
    for (d = 3; d <= 9; ++d) {
        shapes = eligible = calls = 0;
        for (kind[0] = 0; kind[0] < 4; ++kind[0])
        for (kind[1] = kind[0]; kind[1] < 4; ++kind[1])
        for (kind[2] = kind[1]; kind[2] < 4; ++kind[2])
            if (generate(0, 0)) {
                cerr << "Surviving incidence graph, special column on rows 0 through " << d-1 << '\n';
                for (int i : chosen)
                    cerr << triples[i][0] << ' ' << triples[i][1] << ' ' << triples[i][2] << '\n';
                return 1;
            }
        cout << d << ' ' << shapes << ' ' << eligible << ' ' << calls << " 0\n";
    }
}
