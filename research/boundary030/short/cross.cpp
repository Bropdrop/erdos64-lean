// Test two short balanced circuits sharing a piece, at least one square.
// The input lists and the square exterior restriction are proved by check.cpp.
#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Mask = __uint128_t;
Mask bit(int i) { return Mask(1) << i; }
void require(bool b) {
    if (!b)
        throw logic_error("bad placement");
}
struct Link {
    int i, j, a, b, t;
};
struct Config {
    string kind;
    vector<Link> links;
    void add(int i, int j, int a, int b, int t) { links.push_back({i, j, a, b, t}); }
};
int mark(int k, int a, int t) { return k ? (a ? 2 + 2 * a + t : 2 - t) : 2 * a + t; }
int rail(int k, int a) {
    if (!k)
        return 1;
    return a ? 1 + (a >= 4) : 3;
}
Config square(int u) {
    Config a{"OOOT", {}};
    a.add(0, 1, 1, 0, 0);
    a.add(1, 2, 2, 0, 0);
    a.add(2, 3, 1, 1, 0);
    a.add(3, 0, 6, 0, 0);
    a.add(0, 2, u, u - 1, 1);
    return a;
}
vector<Config> triangles() {
    vector<Config> out;
    for (auto word : vector<vector<int>>{
             {3, 3, 3}, {3, 7, 9}, {3, 9, 7}, {7, 9, 10}, {7, 10, 9}, {10, 10, 10}}) {
        for (int b : {0, 3, 5, 6}) {
            Config a{"TTT", {}};
            auto left = [](int q) { return q == 3 ? 0 : q == 10 ? 2 : 1; };
            auto right = [](int q) { return q == 3 ? 2 : q == 10 ? 0 : q == 7 ? 4 : 6; };
            for (int i = 0; i < 3; i++) {
                int j = (i + 1) % 3;
                a.add(i, j, right(word[i]), left(word[j]), b >> i & 1);
            }
            out.push_back(a);
        }
    }
    return out;
}
struct Graph {
    int adj[128][3]{}, deg[128]{};
    void add(int x, int y) {
        for (int i = 0; i < deg[x]; i++)
            if (adj[x][i] == y)
                return;
        require(x != y && deg[x] < 3 && deg[y] < 3);
        adj[x][deg[x]++] = y;
        adj[y][deg[y]++] = x;
    }
    Mask hit = 0;
    // Retain one 32-cycle. Shorter obstructions survive further identifications.
    bool search(int s, int v, int d, Mask seen) {
        for (int i = 0; i < deg[v]; i++) {
            int w = adj[v][i];
            if (w == s && d >= 3) {
                if (d < 10 || d == 16)
                    return false;
                if (d == 32)
                    hit = seen;
            }
            if (w > s && !(seen & bit(w)) && d < 32 && !search(s, w, d + 1, seen | bit(w)))
                return false;
        }
        return true;
    }
};
int cases[4], ok[4], nodes[4];
int mode;
int K(const Config &c, int i) { return c.kind[i] == 'T'; }
int slots(int k) { return k ? 7 : 5; }
void visit(Config c, int left, int right) {
    ++nodes[mode];
    Graph g;
    int n = c.kind.size();
    int id[8][16], used[8]{};
    int masks[8][2]{};
    bool linked[8][8]{};
    for (int i = 0; i < n; i++)
        for (int j = 0; j < 16; j++)
            id[i][j] = 16 * i + j;
    for (auto [i, j, a, b, t] : c.links) {
        if (i >= 4 && j < 4) {
            int r = rail(K(c, i), a);
            if (masks[i][0] & r)
                return;
            masks[i][0] |= r;
        }
        if (j >= 4 && i < 4) {
            int r = rail(K(c, j), b);
            if (masks[j][0] & r)
                return;
            masks[j][0] |= r;
        }
        if ((left >> i & 1) && (right >> j & 1)) {
            int r = rail(K(c, i), a);
            if (masks[i][1] & r)
                return;
            masks[i][1] |= r;
        }
        if ((left >> j & 1) && (right >> i & 1)) {
            int r = rail(K(c, j), b);
            if (masks[j][1] & r)
                return;
            masks[j][1] |= r;
        }
        if (linked[i][j] || used[i] >> a & 1 || used[j] >> b & 1)
            return;
        if (!a && !b && K(c, i) && K(c, j))
            return;
        linked[i][j] = linked[j][i] = true;
        used[i] |= 1 << a;
        used[j] |= 1 << b;
        for (int e : {0, 1})
            id[j][mark(K(c, j), b, e)] = id[i][mark(K(c, i), a, e ^ t)];
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < 10; j++)
            g.add(id[i][j], id[i][(j + 1) % 10]);
        if (K(c, i)) {
            g.add(id[i][3], id[i][10]);
            for (int j = 10; j < 15; j++)
                g.add(id[i][j], id[i][j + 1]);
            g.add(id[i][15], id[i][0]);
        }
    }
    for (int s = 0; s < 16 * n; s++)
        if (!g.search(s, s, 1, bit(s)))
            return;
    if (!g.hit) {
        int t = ++ok[mode];
        if (t < 4) {
            cout << mode << ' ' << c.kind << ' ';
            for (auto [i, j, a, b, h] : c.links)
                cout << i << j << a << b << h << " ";
            cout << endl;
        }
        return;
    }
    // The chosen 32-cycle must use both marks of a further link.
    // Try these links first, since the order of gluing marks is immaterial.
    for (int i = 0; i < 4; i++)
        if (left >> i & 1)
            for (int j = 4; j < n; j++)
                if (!linked[i][j]) {
                    for (int x = 0; x < slots(K(c, i)); x++)
                        if (!(used[i] >> x & 1) && (g.hit & bit(id[i][mark(K(c, i), x, 0)]))) {
                            for (int y = 0; y < slots(K(c, j)); y++)
                                if (!(used[j] >> y & 1) &&
                                    (g.hit & bit(id[j][mark(K(c, j), y, 0)]))) {
                                    for (int t : {0, 1}) {
                                        c.add(i, j, x, y, t);
                                        visit(c, left, right);
                                        c.links.pop_back();
                                    }
                                }
                        }
                }
}
void merge(Config c, Config d, vector<int> target) {
    // left denotes pieces unique to the first square. right is the entire
    // second square, or zero if the second circuit is a triangle.
    int left = 15, right = 0;
    vector<int> transforms;
    for (int i = 0; i < int(target.size()); i++) {
        if (target[i] != -1) {
            left ^= 1 << target[i];
            transforms.push_back(i);
        } else {
            target[i] = c.kind.size();
            c.kind += d.kind[i];
        }
    }
    if (d.kind.size() == 4)
        for (int i : target)
            right |= 1 << i;
    int code[4] = {};
    auto go = [&](auto &&self, int pos) -> void {
        if (pos < int(transforms.size())) {
            int x = transforms[pos];
            for (code[x] = 0; code[x] < (K(d, x) ? 4 : 10); code[x]++)
                self(self, pos + 1);
            return;
        }
        auto f = [&](int i, int a) {
            int r = code[i] & 1, s = code[i] >> 1;
            if (!K(d, i))
                return (5 + s + (r ? -a : a)) % 5;
            if (!a)
                return 0;
            int p = (a - 1) % 3;
            return 1 + 3 * (((a - 1) / 3) ^ s) + (r ? 2 - p : p);
        };
        Config z = c;
        for (auto [i, j, a, b, t] : d.links) {
            a = f(i, a);
            b = f(j, b);
            t ^= (code[i] ^ code[j]) & 1;
            i = target[i];
            j = target[j];
            if (i < 4 && j < 4) {
                bool found = false;
                for (auto [u, v, x, y, e] : c.links) {
                    if (t != e)
                        continue;
                    if ((i == u && j == v && a == x && b == y) ||
                        (i == v && j == u && a == y && b == x))
                        found = true;
                }
                if (!found)
                    return;
            } else
                z.add(i, j, a, b, t);
        }
        ++cases[mode];
        visit(z, left, right);
    };
    go(go, 0);
}
int main() {
    for (int u : {3, 4}) {
        Config c = square(u);
        for (int v : {3, 4}) {
            Config d = square(v);
            mode = 0;
            for (int i = 0; i < 3; i++)
                for (int j = 0; j < 3; j++) {
                    vector<int> alias(4, -1);
                    alias[i] = j;
                    merge(c, d, alias);
                }
            mode = 1;
            merge(c, d, {-1, -1, -1, 3});
            mode = 2;
            vector<int> perm = {0, 1, 2, -1};
            do {
                merge(c, d, perm);
            } while (next_permutation(perm.begin(), perm.begin() + 3));
        }
        mode = 3;
        for (auto d : triangles())
            for (int i = 0; i < 3; i++) {
                vector<int> alias(3, -1);
                alias[i] = 3;
                merge(c, d, alias);
            }
    }
    const int expected[] = {360, 16, 8, 576};
    for (int i = 0; i < 4; i++) {
        cout << i << " cases " << cases[i] << " calls " << nodes[i] << " open " << ok[i] << endl;
        require(cases[i] == expected[i] && !ok[i]);
    }
}
