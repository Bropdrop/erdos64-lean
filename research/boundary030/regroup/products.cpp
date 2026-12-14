#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
// Each entry is a bit set of positive lengths below 64.
using V = uint64_t;
using M = array<V, 4>;
struct Term {
    M a;
    int p;
    string name;
};
V add(V x, V y) {
    V r = 0;
    while (x) {
        r |= y << __builtin_ctzll(x);
        x &= x - 1;
    }
    return r;
}
M mul(const M &a, const M &b) {
    M r;
    for (int i = 0; i < 4; i++) {
        int j = i & 2, k = i & 1;
        r[i] = add(a[j], b[k]) | add(a[j + 1], b[k + 2]);
    }
    return r;
}
int pop(const M &a) {
    int r = 0;
    for (V x : a)
        r += __builtin_popcountll(x);
    return r;
}
// Keep sufficient submatrices for universal tests, with parity 2 unrestricted.
vector<Term> small(vector<Term> &v) {
    vector<Term> r;
    stable_sort(v.begin(), v.end(),
                [](const Term &l, const Term &r) { return pop(l.a) < pop(r.a); });
    for (auto &q : v) {
        auto &x = q.a;
        bool ok = true;
        for (auto &z : r) {
            if (z.p != 2 && z.p != q.p)
                continue;
            auto &y = z.a;
            if (!((y[0] & ~x[0]) | (y[1] & ~x[1]) | (y[2] & ~x[2]) | (y[3] & ~x[3]))) {
                ok = false;
                break;
            }
        }
        if (ok)
            r.push_back(q);
    }
    return r;
}
V complement(V x) {
    V r = 0;
    while (x) {
        int i = __builtin_ctzll(x);
        if (i <= 10)
            r |= (1ull << (11 - i)) - 1;
        if (i < 16)
            r |= 1ull << (16 - i);
        if (i < 32)
            r |= 1ull << (32 - i);
        r |= 1ull << (64 - i);
        x &= x - 1;
    }
    return r;
}
using Single = pair<int, M>;
map<Single, set<M>> avoids;

Single prod(const Single &a, const Single &b) {
    return {(a.first == 2 || b.first == 2) ? 2 : a.first ^ b.first, mul(a.second, b.second)};
}
M target(const M &m) {
    M r;
    for (int i = 0; i < 4; i++)
        r[i] = complement(m[(i >> 1) + ((i & 1) << 1)]);
    return r;
}
bool miss(const M &t, const M &u) {
    return !((t[0] & u[0]) | (t[1] & u[1]) | (t[2] & u[2]) | (t[3] & u[3]));
}
void require(bool ok) {
    if (!ok)
        throw logic_error("unresolved profile");
}
void prove(const vector<Term> &first, const vector<Term> &second) {
    for (const auto &a : first) {
        M t = target(a.a);
        for (const auto &b : second)
            if (a.p == b.p || a.p == 2 || b.p == 2)
                require(!miss(t, b.a));
    }
}
vector<Term> products(const set<Single> &a, const vector<Term> &b) {
    set<Single> pairset;
    for (const auto &x : a)
        for (const auto &y : b)
            pairset.insert(prod(x, {y.p, y.a}));
    vector<Term> out;
    for (const auto &x : pairset)
        out.push_back({x.second, x.first, ""});
    return small(out);
}
struct Entry {
    char name;
    V x, y;
    M a;
};
void flexible() {
    vector<Entry> all, d, ot;
    Entry v;
    while (cin >> v.name >> v.x >> v.y >> v.a[0] >> v.a[1] >> v.a[2] >> v.a[3]) {
        all.push_back(v);
        if (v.name == 'D')
            d.push_back(v);
        if (v.name == 'O' || v.name == 'T')
            ot.push_back(v);
    }
    require(!d.empty() && !ot.empty());
    auto hit = [](V x, V y) { return (complement(x) & y) != 0; };
    set<V> dm, nonot;
    for (auto &x : all) {
        if (x.name == 'D')
            dm.insert(x.x);
        if (x.name != 'O' && x.name != 'T')
            nonot.insert(x.x);
    }
    for (auto x : dm)
        for (auto y : nonot)
            require(hit(x, y));
    vector<Term> third;
    for (auto &x : ot)
        third.push_back({x.a, 2, ""});
    for (int z : {0, 1}) {
        set<M> a;
        for (auto &x : d)
            for (auto &y : ot) {
                if (hit(x.y, y.x))
                    continue;
                if (int(x.x >> 19 & 1) != z)
                    continue;
                a.insert(mul(x.a, y.a));
            }
        vector<Term> left;
        for (auto &x : a)
            left.push_back({x, 2, ""});
        left = small(left);
        prove(left, third);
        // At a square the last block must also be O or T. Distinguish
        // the opposite position by whether it has at most five spare marks.
        for (int short_opposite : {0, 1}) {
            set<M> b;
            for (auto &x : all)
                for (auto &y : ot) {
                    if ((x.name == 'O' || x.name == 'T') != bool(short_opposite))
                        continue;
                    if (hit(x.y, y.x))
                        continue;
                    if (z && (y.y >> 13 & 1))
                        continue;
                    b.insert(mul(x.a, y.a));
                }
            vector<Term> right;
            for (auto &x : b)
                right.push_back({x, 2, ""});
            right = small(right);
            cout << "D square " << z << " " << short_opposite << " products " << left.size() << " "
                 << right.size() << endl;
            for (auto &v : left) {
                M t = target(v.a);
                if (short_opposite)
                    for (int i = 0; i < 4; i++)
                        for (int j = 44; j < 56; j++)
                            if ((v.a[(i >> 1) + ((i & 1) << 1)] >> j) & 1)
                                t[i] |= 1ull << (56 - j);
                for (auto &u : right)
                    require(!miss(t, u.a));
            }
        }
    }
    cout << "D triangles and squares passed" << endl;
}
int main(int argc, char **argv) {
    if (argc == 2 && string(argv[1]) == "D") {
        flexible();
        return 0;
    }
    require(argc == 1);
    Term z;
    M y;
    vector<Term> all, avoid;
    set<Single> large, extended, unique, neigh;
    int neighbor;
    while (cin >> z.name >> z.p >> z.a[0] >> z.a[1] >> z.a[2] >> z.a[3] >> y[0] >> y[1] >> y[2] >>
           y[3] >> neighbor) {
        Single a = {z.p, z.a};
        if (neighbor)
            neigh.insert(a);
        if (unique.insert(a).second)
            all.push_back(z);
        if (string("RSVWXQ").find(z.name) != string::npos)
            extended.insert(a);
        if (z.p == 2)
            continue;
        if (string("RSVWX").find(z.name) != string::npos)
            large.insert(a);
        avoids[a].insert(y);
        avoid.push_back({y, z.p, z.name});
    }
    all = small(all);
    avoid = small(avoid);
    require(!all.empty() && !large.empty() && !avoid.empty());
    vector<Term> ext;
    for (const auto &x : extended)
        ext.push_back({x.second, x.first, ""});
    ext = small(ext);
    extended.clear();
    unique.clear();
    for (const auto &x : ext)
        extended.insert({x.p, x.a});
    for (const auto &x : all)
        unique.insert({x.p, x.a});
    auto left = products(extended, all);
    auto right = products(unique, all);
    cout << "single matrices " << all.size() << " large " << ext.size() << " products "
         << left.size() << " " << right.size() << endl;
    prove(left, all);
    prove(left, right);
    cout << "triangles and chordless squares passed" << endl;
    // Reduce possible restricted third terms. Keeping the union of all
    // large products here only enlarges the set requiring the final test.
    set<Single> hard;
    for (auto &v : left) {
        M t = target(v.a);
        for (auto &c : avoid)
            if ((v.p == 2 || c.p == v.p) && miss(t, c.a))
                hard.insert({c.p, c.a});
    }
    cout << hard.size() << " hard" << endl;
    vector<pair<Single, M>> Ys;
    for (auto &u : avoids)
        for (auto &x : u.second) {
            for (auto &h : hard) {
                if (h.first != u.first.first)
                    continue;
                auto &y = h.second;
                if (!((y[0] & ~x[0]) | (y[1] & ~x[1]) | (y[2] & ~x[2]) | (y[3] & ~x[3]))) {
                    Ys.push_back({u.first, x});
                    break;
                }
            }
        }
    cout << Ys.size() << " second" << endl;
    long long count = 0;
    for (auto &a : large)
        for (auto &b : all) {
            auto x = prod(a, {b.p, b.a});
            M t = target(x.second);
            for (auto &y : Ys) {
                if (x.first != 2 && y.first.first != x.first)
                    continue;
                if (!miss(t, y.second))
                    continue;
                ++count;
                M r = target(mul(b.a, y.first.second));
                for (auto &w : avoids[a])
                    require(!miss(r, w));
            }
        }
    cout << count << " simultaneous avoidance trials passed" << endl;
    // Squares with at least one chord. Test all four choices of
    // adjacent positions at which the connector marks are avoided.
    set<Single> cut;
    for (auto &a : avoid)
        cut.insert({a.p, a.a});
    auto pairs = products(cut, avoid);
    cout << "pairs " << pairs.size() << endl;
    long long trials = 0;
    auto testable = [&](const Single &a, const Single &b) {
        auto x = prod(a, b);
        M t = target(x.second);
        for (auto &z : pairs)
            if (z.p == x.first && miss(t, z.a))
                return true;
        return false;
    };
    long long total = 0, sets = 0, cart = 0;

    for (auto &a : large) {
        vector<Single> rhs, lhs;
        for (auto &b : neigh)
            if (testable(a, b))
                rhs.push_back(b);
        if (rhs.empty())
            continue;
        for (auto &d : neigh)
            if (testable(d, a))
                lhs.push_back(d);
        if (lhs.empty())
            continue;
        for (auto &b : rhs)
            for (auto &d : lhs) {
                M X = target(mul(a.second, b.second));
                M Y = target(mul(d.second, a.second));
                for (auto &g : avoids) {
                    auto &c = g.first;
                    if (a.first ^ b.first ^ c.first ^ d.first)
                        continue;
                    auto works = [&]() {
                        for (auto &z : g.second) {
                            bool x = false;
                            for (auto &w : avoids[d])
                                if (miss(X, mul(z, w))) {
                                    x = true;
                                    break;
                                }
                            if (!x)
                                continue;
                            for (auto &w : avoids[b])
                                if (miss(Y, mul(w, z)))
                                    return true;
                        }
                        return false;
                    };
                    if (!works())
                        continue;
                    ++trials;
                    M U = target(mul(c.second, d.second)), V = target(mul(b.second, c.second));
                    auto works2 = [&]() {
                        for (auto &z : avoids[a]) {
                            bool x = false;
                            for (auto &w : avoids[b])
                                if (miss(U, mul(z, w))) {
                                    x = true;
                                    break;
                                }
                            if (!x)
                                continue;
                            for (auto &w : avoids[d])
                                if (miss(V, mul(w, z)))
                                    return true;
                        }
                        return false;
                    };
                    auto short_hit = [&]() {
                        M j = mul(a.second, b.second), k = mul(c.second, d.second);
                        for (auto &x : j)
                            x &= 65535;
                        for (auto &x : k)
                            x &= 65535;
                        return !miss(target(j), k);
                    };
                    require(!works2() || short_hit());
                }
            }
        sets++;
        total += rhs.size();
        cart += rhs.size() * lhs.size();
    }
    cout << "chorded square tests " << sets << " " << total << " " << cart << " " << trials
         << " passed" << endl;
}
