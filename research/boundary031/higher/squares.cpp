// The included prefix of boundary030/regroup/products.cpp defines Entry,
// Term, and the endpoint matrix operations.
int main() {
    vector<Entry> all, d, neighbors;
    Entry v;
    while (cin >> v.name >> v.x >> v.y >> v.a[0] >> v.a[1] >> v.a[2] >> v.a[3]) {
        all.push_back(v);
        if (v.name == 'D') d.push_back(v);
        if (v.name == 'O' || v.name == 'T' || v.name == 'P') neighbors.push_back(v);
    }
    require(cin.eof() && !d.empty() && !neighbors.empty());
    auto hit = [](V x, V y) { return (complement(x) & y) != 0; };
    set<V> dm, other;
    for (auto &x : all) {
        if (x.name == 'D') dm.insert(x.x);
        if (x.name != 'O' && x.name != 'T' && x.name != 'P') other.insert(x.x);
    }
    for (auto x : dm)
        for (auto y : other) require(hit(x, y));
    vector<Term> third;
    for (auto &x : neighbors) third.push_back({x.a, 2, ""});
    auto reduce = [](const set<M> &rows) {
        vector<Term> terms;
        for (auto &x : rows) terms.push_back({x, 2, ""});
        require(!terms.empty());
        return small(terms);
    };
    for (int z : {0, 1}) {
        set<M> a, b;
        for (auto &x : d)
            for (auto &y : neighbors) {
                if (hit(x.y, y.x) || int(x.x >> 19 & 1) != z) continue;
                a.insert(mul(x.a, y.a));
            }
        auto left = reduce(a);
        prove(left, third);
        for (auto &x : all)
            for (auto &y : neighbors) {
                if (hit(x.y, y.x) || (z && (y.y >> 13 & 1))) continue;
                b.insert(mul(x.a, y.a));
            }
        auto right = reduce(b);
        long long extra = 0;
        for (auto &w : left) {
            M t = target(w.a), detour{};
            for (int i = 0; i < 4; i++)
                for (int j = 40; j < 56; j++)
                    if (w.a[(i >> 1) + ((i & 1) << 1)] >> j & 1)
                        detour[i] |= 1ull << (56 - j);
            for (auto &u : right)
                if (miss(t, u.a)) {
                    extra++;
                    require(!miss(detour, u.a));
                }
        }
        cout << "D squares " << z << " products " << left.size() << " " << right.size()
             << " detours " << extra << endl;
    }
}
