// Recover balanced four-unit words that miss all targets when arc zero is prescribed.
// The wide test glues three edges, including both laterals of a mixed join.
#define WIDE_TEST
#include "../short/diagonal.cpp"

bool clean;
void identify(int tw, int pos, bool A, bool B) {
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
        // Other end on the opposite X stretch, strictly inside an arc.
        if (count(pos) == 2)
            for (int k = 0; k < 2; k++) {
                if (k ? A : B)
                    continue;
                int l = k ? p[pos].y : p[pos].x;
                for (int j = 1; j + 3 < l; j++) {
                    for (int i = 0; i < 4; i++)
                        to[i] = path[pos][k][j + i];
                    both();
                }
            }
        // Other end on the first or last mixed contact of that stretch.
        if (p[pos].w != 1)
            continue;
        int i = count(pos) == 2 ? pos : pos - 1;
        auto [w, x, y] = p[i];
        if (x < 2 || y < 2)
            continue;
        if (i == pos)
            to = {path[i][0][1], u[pos][0], u[pos][1], path[i][1][1]};
        else
            to = {path[i][0][x - 1], u[pos][0], u[pos][1], path[i][1][y - 1]};
        both();
    }
}

void inspect(int tw) {
    ++parents;
    // Second initial choice. Compute suffix and prefix costs.
    V R[15][2];
    R[m][0] = bit(tw ? 0 : start);
    R[m][1] = bit(tw ? start : 0);
    for (int j = m - 1; j >= 1; j--) {
        auto [a, x, y] = p[j];
        V X = R[j + 1][0] << x, Y = R[j + 1][1] << y;
        R[j][0] = X | Y << a;
        R[j][1] = Y | X << a;
    }
    V u = 0, v = bit(p[0].y);
    if (clean) {
        if (!hit(v, R[1][1]))
            abort();
        return;
    }
    for (int i = 1; i < m; i++) {
        auto [a, x, y] = p[i];
        V X = (u | v << a) << x, Y = (v | u << a) << y;
        if (count(i) == 2 || count(i) == 3) {
            bool A = hit(X, R[i + 1][0]), B = hit(Y, R[i + 1][1]);
            if (a == 1 || (count(i) == 2 && ((x >= 5 && !B) || (y >= 5 && !A))))
                identify(tw, i, A, B);
        }
        u = X;
        v = Y;
    }
}

int main() {
    start = 1;
    for (bool mode : {true, false}) {
        clean = mode;
        for (m = 7; m <= 13; m++) {
            parents = trial = exterior = 0;
            for (int b : {1, 3}) {
                if (clean && b != 3)
                    continue;
                for (int i = 1; i <= (clean ? 3 : 4 - b); i++) {
                    p = {{1, i, 9 - b - i}};
                    f0 = i % 2;
                    search(1, 3, b, bit(i), 0);
                }
            }
            cout << (clean ? "clean" : "wide") << " order " << m << " initial misses "
                 << parents << " glued " << trial << " exterior " << exterior
                 << " survivors 0" << endl;
        }
    }
}
