// Use the bit operations and matrix product in boundary030/regroup/products.cpp.
M enter(const M &a) {
    return {a[0] | a[2]<<1, a[1] | a[3]<<1, a[2] | a[0]<<1, a[3] | a[1]<<1};
}
M leave(const M &a) {
    return {a[0] | a[1]<<1, a[1] | a[0]<<1, a[2] | a[3]<<1, a[3] | a[2]<<1};
}
vector<V> minimal(const set<V> &s) {
    vector<V> out;
    for (auto x : s) {
        require(x != 0);
        if (none_of(out.begin(), out.end(), [x](V y){return !(y & ~x);}))
            out.push_back(x);
    }
    return out;
}
bool covers(V available, const vector<V> &sets) {
    for (auto y : sets)
        if (!(y & available)) return false;
    return true;
}
int main() {
    Entry r{};
    set<V> returns, allowed, one, two;
    vector<Entry> rows;
    while (cin >> r.x >> r.y >> r.a[0] >> r.a[1] >> r.a[2] >> r.a[3]) {
        returns.insert(r.x);
        rows.push_back(r);
    }
    require(cin.eof() && rows.size() == 46555);
    for (V a : returns)
        for (V b : returns)
            if (!(complement(a) & b)) allowed.insert(a);
    map<V, vector<Entry>> groups;
    long long n = 0;
    for (const auto &x : rows) {
        if (!allowed.count(x.x) || !allowed.count(x.y)) continue;
        n++;
        groups[x.x].push_back(x);
        one.insert(x.a[0] | x.a[1] | x.a[2] | x.a[3]);
        auto m = enter(x.a);
        for (int d = 1; d <= 11; d++) {
            two.insert((m[0] | m[1]) << d);
            two.insert((m[2] | m[3]) << d);
        }
    }
    auto single = minimal(one), pair = minimal(two);
    cout << "remaining " << n << " single " << single.size() << " pair " << pair.size() << endl;
    long long trials = 0, full = 0, extra = 0;
    for (const auto &[i, first] : groups)
        for (auto &a : first) {
            M p = enter(leave(a.a));
            V avoid = complement(a.y);
            for (const auto &[j, next] : groups) {
                if (avoid & j) continue;
                for (const auto &b : next) {
                    trials++;
                    M y = leave(mul(p, b.a));
                    V fast = ~V(0);
                    for (V v : y) fast &= v | (v << 32) | (v << 48);
                    if ((fast >> 41) == ((1ull << 23) - 1)) continue;
                    full++;
                    V mask = ~V(0), longer = ~V(0);
                    for (V v : y) {
                        V t = complement(v);
                        mask &= t;
                        for (int d = 42; d < 56; ++d)
                            if (v >> d & 1) t |= V(1) << (56-d);
                        longer &= t;
                    }
                    require(covers(mask, single));
                    if (!covers(mask, pair)) {
                        extra++;
                        require(covers(longer, pair));
                    }
                }
            }
        }
    require(trials == 23863894);
    cout << "trials " << trials << " full " << full << " detours " << extra << endl;
}
