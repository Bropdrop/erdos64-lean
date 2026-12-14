// Included inside solve(g) in boundary029/lifts/check.cpp.
// The path test on the core alone is independent of partial extensions.
Graph core{};
core.n = g.n;
for (int i = 0; i < g.n; ++i)
    for (int j = 0; j < g.deg[i]; ++j)
        if (i < g.g[i][j])
            core.add(i, g.g[i][j]);
signed char cache[80][80][6]{};
auto allowed = [&](int a, int c, int r) {
    if (r <= 0 || r > 5)
        abort();
    if (!cache[a][c][r]) {
        bool ten = true;
        cache[a][c][r] = cache[c][a][r] = paths(core, a, c, r, pow2(a), ten) ? 1 : -1;
    }
    return cache[a][c][r] > 0;
};
auto longer = [&](int i) {
    auto extend = [&](auto &&self, int v, int left, int owners, int n) -> bool {
        if (n >= 3 && allowed(v, sites[i].x, left)) {
            bool ten = false;
            if (paths(g, v, sites[i].x, left, pow2(v), ten))
                return true;
        }
        for (int j : required) {
            const auto &s = sites[j];
            if (owners & s.mask)
                continue;
            for (int x : {s.x, s.y}) {
                // Always reserve the closing gap, and at the first step
                // also a third site preceded by a further positive gap.
                for (int r = 1; r + s.r + (n == 1 ? 2 : 0) < left; ++r) {
                    if (!allowed(v, x, r))
                        continue;
                    bool ten = true;
                    if (n > 1 && !paths(g, v, x, r, pow2(v), ten))
                        continue;
                    int old = g.n;
                    int a = v;
                    for (int z = 1; z < r; ++z) {
                        if (g.n >= 80)
                            abort();
                        g.deg[g.n] = 0;
                        g.add(a, g.n);
                        a = g.n++;
                    }
                    g.add(a, x);
                    bool ok = self(self, s.x ^ s.y ^ x, left - r - s.r, owners | s.mask, n + 1);
                    g.n = old;
                    --g.deg[v];
                    --g.deg[x];
                    if (ok)
                        return true;
                }
            }
        }
        return false;
    };
    return extend(extend, sites[i].y, 10 - sites[i].r, sites[i].mask, 1);
};
