#define WIDE_TEST
#include "diagonal.cpp"

void identify(int tw, int pos) {
    int u[15][4], path[15][2][9], n = 0;
    vector<pair<int, int>> edges;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j <= p[i].w; j++) {
            u[i][j] = n++;
            if (j)
                edges.push_back({u[i][j - 1], u[i][j]});
        }
    }
    for (int i = 0; i < m; i++)
        for (int k = 0; k < 2; k++) {
            int l = k ? p[i].y : p[i].x;
            int j = (i + 1) % m;
            path[i][k][0] = u[i][p[i].w * (k ^ (!i ? tw : 0))];
            for (int h = 1; h <= l; h++) {
                path[i][k][h] = (h == l ? u[j][p[j].w * k] : n++);
                edges.push_back({path[i][k][h - 1], path[i][k][h]});
            }
        }
    if (n > 110)
        abort();
    using Run = array<int, 4>;
    auto glue = [&](Run old, Run add) {
        int adj[110][3]{}, deg[110]{};
        int image[110];
        for (int i = 0; i < n; i++)
            image[i] = i;
        for (int i = 0; i < 4; i++)
            image[old[i]] = add[i];
        for (auto [x, y] : edges) {
            x = image[x];
            y = image[y];
            if (x == y)
                return;
            bool same = false;
            for (int i = 0; i < deg[x]; i++)
                same |= adj[x][i] == y;
            if (same)
                continue;
            if (deg[x] >= 3 || deg[y] >= 3)
                return;
            adj[x][deg[x]++] = y;
            adj[y][deg[y]++] = x;
        }
        reject_core(n, adj, deg, u);
    };
    for (int r = 1; r + 3 < p[0].y; r++) {
        Run from{}, to{};
        for (int i = 0; i < 4; i++)
            from[i] = path[0][1][r + i];
        auto both = [&]() {
            glue(from, to);
            swap(to[0], to[3]);
            swap(to[1], to[2]);
            glue(from, to);
        };
        // Two neighboring face ends, or one face end and a center.
        int i = pos - 1;
        auto [w, x, y] = p[i];
        for (int k = 0; k < 2; k++) {
            int l = k ? y : x;
            for (int j = 1; j + 3 < l; j++) {
                for (int t = 0; t < 4; t++)
                    to[t] = path[i][k][j + t];
                both();
            }
        }
        if (x >= 2 && y >= 2) {
            to = {path[i][0][x - 1], u[pos][0], u[pos][1], path[i][1][y - 1]};
            both();
        }
    }
}

void inspect(int tw) {
    int pos = 1;
    while (p[pos].w == 3)
        pos++;
    if (pos < 7)
        return;
    ++parents;
    identify(tw, pos);
}

int main() {
    m = 13;
    start = 1;
    p = {{1, 1, 5}};
    f0 = 1;
    search(1, 3, 3, bit(1), 0);
    cout << "ring order 13 initial misses " << parents << " glued " << trial
         << " exterior " << exterior << " survivors 0" << endl;
}
