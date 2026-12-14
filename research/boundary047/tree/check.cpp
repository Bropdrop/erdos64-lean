// Inductive closure under attaching connected pieces at one bag.
// C++20. No graph order limit. See README.md for the representation proof.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>

using namespace std;
using Mask = uint64_t;
constexpr Mask lengthBit(unsigned i) { return Mask{1} << i; }
constexpr unsigned bit(unsigned i) { return 1u << i; }
constexpr unsigned edge(unsigned u, unsigned v) {
    return bit(max(u,v) * (max(u,v)-1) / 2 + min(u,v));
}
Mask sums(Mask a, Mask b) {
    Mask r = 0;
    for (; a; a &= a-1) r |= b << countr_zero(a);
    return r;
}
void require(bool b) {
    if (!b) throw logic_error("closure check failed");
}

template<int W, int N, Mask forbidden> class Check {
    // Positions 0,...,W-1 are persistent. W is forgotten at the end.
    static constexpr int K = W+1, E = W*K/2;
    static constexpr Mask cap = lengthBit(32)-1;
    using Slots = array<int,K>;
    struct Form { unsigned edges, inside, ends; };
    struct Row {
        Slots degree{};
        array<Mask,N> paths{};
        int order = 0;
        auto operator<=>(const Row&) const = default;
    };
    struct Permutation {
        Slots p{};
        array<int,N> dest{};
        Row apply(const Row& a) const {
            Row r;
            r.order = a.order;
            for (int i=0; i<K; ++i) r.degree[p[i]] = a.degree[i];
            for (int i=0; i<N; ++i) r.paths[dest[i]] = a.paths[i];
            return r;
        }
    };
    vector<Form> forms;
    map<pair<unsigned,unsigned>,int> index;
    // -1 means unusable, -2 means a single cycle
    vector<array<int,N>> composition;
    array<int,N> forget{}, single{};
    array<int,E> plain{};
    vector<int> permanent;
    vector<Permutation> fixed, moves;
    vector<Row> table, children, output;
    array<Row,W> direct;
    array<array<vector<Mask>,32>,E> conflicts;
    int deepest = 0;

    unsigned endpoints(unsigned e) const {
        unsigned s = 0;
        for (int i=0; i<K; ++i) for (int j=0; j<i; ++j)
            if (edge(i,j)&e) s |= bit(i)|bit(j);
        return s;
    }

    int combine(Form a, Form b) const {
        if ((a.inside & (b.ends | b.inside)) || (b.inside & a.ends)) return -1;
        unsigned loose = a.ends ^ b.ends, remaining = a.ends | b.ends;
        unsigned inside = a.inside | b.inside | (a.ends & b.ends);
        unsigned pairs = 0;
        int cycles = 0;
        while (remaining) {
            unsigned found = bit(countr_zero(remaining));
            for (int step=0; step<K; ++step)
                for (int i=0; i<K; ++i) for (int j=0; j<i; ++j)
                    if (((a.edges | b.edges) & edge(i,j)) && (found & (bit(i)|bit(j))))
                        found |= bit(i)|bit(j);
            unsigned ends = found & loose;
            if (!ends) ++cycles;
            else {
                require(popcount(ends) == 2);
                pairs |= edge(countr_zero(ends), countr_zero(ends & (ends-1)));
            }
            remaining &= ~found;
        }
        if (cycles) return cycles == 1 && !pairs ? -2 : -1;
        return index.at({pairs,inside});
    }

    void initialize() {
        for (unsigned e=1; e<bit(E); ++e) {
            unsigned used = endpoints(e);
            if (popcount(used) != 2*popcount(e)) continue;
            for (unsigned x=0; x<bit(K); ++x) if (!(used & x)) {
                index.emplace(pair{e,x}, int(forms.size()));
                forms.push_back({e,x,used});
            }
        }
        require(forms.size() == N);
        composition.resize(N);
        for (int i=0; i<N; ++i) {
            auto [edges,x,ends] = forms[i];
            single[i] = popcount(edges) == 1 ? countr_zero(edges) : -1;
            if (single[i] >= 0 && !x) plain[single[i]] = i;
            if (!((ends|x)&bit(W))) permanent.push_back(i);
            forget[i] = ends & bit(W) ? -1 : index.at({edges,x & ~bit(W)});
            for (int j=0; j<N; ++j) composition[i][j] = combine(forms[i],forms[j]);
        }
        Permutation q;
        auto& p = q.p;
        iota(p.begin(),p.end(),0);
        do {
            for (int i=0; i<N; ++i) {
                auto [e,x,ends] = forms[i];
                unsigned f=0, y=0;
                for (int u=0; u<K; ++u) {
                    if (x & bit(u)) y |= bit(p[u]);
                    for (int v=0; v<u; ++v) if (e & edge(u,v)) f |= edge(p[u],p[v]);
                }
                q.dest[i] = index.at({f,y});
            }
            (p[W] == W ? fixed : moves).push_back(q);
        } while (next_permutation(p.begin(),p.end()));
        for (int i=0; i<W; ++i) {
            direct[i].degree[i] = direct[i].degree[W] = 1;
            direct[i].paths[index.at({edge(i,W),0})] = lengthBit(1);
        }
    }

    bool join(const Row& a, const Row& b, Row& r) const {
        array<int,N> left, right;
        int l=0, h=0;
        for (int i=0; i<N; ++i) {
            if (a.paths[i]) left[l++] = i;
            if (b.paths[i]) right[h++] = i;
            r.paths[i] = a.paths[i] | b.paths[i];
        }
        for (int x=0; x<l; ++x) for (int y=0; y<h; ++y) {
            int i = left[x], j = right[y], k = composition[i][j];
            if (k == -1) continue;
            Mask totals = sums(a.paths[i], b.paths[j]);
            if (k == -2) {
                if (totals & forbidden) return false;
            } else r.paths[k] |= totals & cap;
        }
        for (int i=0; i<K; ++i) r.degree[i] = min(3, a.degree[i]+b.degree[i]);
        r.order = a.order+b.order;
        return true;
    }

    Row canonical(const Row& a) const {
        Row best = a;
        for (const auto& q : fixed) {
            Slots d;
            for (int i=0; i<K; ++i) d[q.p[i]] = a.degree[i];
            if (d <= best.degree) best = min(best, q.apply(a));
        }
        return best;
    }

    bool covers(const Row& a, const Row& b) const {
        if (a.order < b.order) return false;
        for (const auto& q : fixed) {
            bool ok = true;
            for (int j=0; j<W; ++j) {
                int x=a.degree[j], y=b.degree[q.p[j]];
                if (x<y || (!x != !y)) { ok=false; break; }
            }
            if (!ok) continue;
            for (int j : permanent)
                if (a.paths[j] & ~b.paths[q.dest[j]]) { ok=false; break; }
            if (ok) return true;
        }
        return false;
    }

    // Add arbitrary subsets of direct edges, then forget W if possible.
    void finish(const Row& a, int first=0) {
        if (a.degree[W] == 3) {
            Row r;
            r.degree = a.degree;
            r.degree[W] = 0;
            r.order = a.order+1;
            for (int j=0; j<N; ++j)
                if (forget[j]>=0) r.paths[forget[j]] |= a.paths[j];
            output.push_back(canonical(r));
        }
        for (int i=first; i<W; ++i) {
            Row r;
            if (join(a,direct[i],r)) finish(r,i+1);
        }
    }

    // Discard a child immediately if a plain path in the prefix and a
    // single path in the child would close a forbidden cycle on two slots.
    void makeIndex() {
        for (auto& byLength : conflicts)
            for (auto& v : byLength) v.assign((children.size()+63)/64,0);
        for (int i=0; i<int(children.size()); ++i) {
            array<Mask,E> paths{};
            for (int j=0; j<N; ++j) if (single[j]>=0)
                paths[single[j]] |= children[i].paths[j];
            for (int e=0; e<E; ++e) for (int k=1; k<32; ++k)
                if ((paths[e]<<k) & forbidden) conflicts[e][k][i/64] |= lengthBit(i%64);
        }
    }

    void grow(const Row& a, int last, int depth) {
        require(depth <= 15);  // A longer surviving prefix FAILS the certificate.
        deepest = max(deepest, depth);
        finish(a);
        vector<Mask> possible(last/64+1,~Mask{0});
        possible.back() >>= 63-(last%64);
        for (int e=0; e<E; ++e)
            for (Mask m=a.paths[plain[e]]; m; m&=m-1) {
                const auto& deny = conflicts[e][countr_zero(m)];
                for (size_t i=0; i<possible.size(); ++i) possible[i] &= ~deny[i];
            }
        for (int i=0; i<int(possible.size()); ++i)
            for (Mask m=possible[i]; m; m&=m-1) {
                int j = 64*i+countr_zero(m);
                Row r;
                if (join(a,children[j],r)) grow(r,j,depth+1); // repetition allowed
            }
    }

    bool step(int round) {
        children.clear();
        output.clear();
        deepest = 0;
        set<Row> groups;
        for (const auto& a : table) for (const auto& q : moves) {
            int v = find(q.p.begin(),q.p.end(),W) - q.p.begin();
            if (a.degree[v]) groups.insert(canonical(q.apply(a)));
        }
        vector<pair<int,int>> ranges;
        for (const auto& a : groups) {
            set<Row> orbit;
            for (const auto& q : fixed) orbit.insert(q.apply(a));
            int start = int(children.size());
            children.insert(children.end(),orbit.begin(),orbit.end());
            ranges.emplace_back(start,int(children.size())-1);
        }
        makeIndex();
        finish(Row{});
        for (auto [first,last] : ranges) grow(children[first],last,1);
        sort(output.begin(),output.end());
        output.erase(unique(output.begin(),output.end()),output.end());
        vector<Row> next;
        for (const auto& a : output) {
            if (any_of(next.begin(),next.end(),[&](const Row& b){return covers(b,a);})) continue;
            erase_if(next,[&](const Row& b){return covers(a,b);});
            next.push_back(a);
        }
        // Directly check the coverage property on the proposed fixed point.
        bool stable = table == next;
        if (stable) for (const auto& a : output)
            require(any_of(table.begin(),table.end(),[&](const Row& b){return covers(b,a);}));
        cout << "round " << round << " input " << table.size() << " placements " << children.size()
             << " max_children " << deepest << " outputs " << output.size()
             << " retained " << next.size() << '\n';
        table.swap(next);
        return stable;
    }

public:
    void verify(int maxOrder) {
        initialize();
        cout << "width " << W << " forbidden";
        for (Mask b=forbidden; b; b&=b-1) cout << " " << countr_zero(b);
        cout << " forms " << N << " persistent " << permanent.size() << '\n';
        int round = 0;
        while (!step(++round)) require(round<40);
        map<Slots,int> largest;
        int best = 0;
        for (const auto& r : table) {
            require(r.degree[W]==0);
            require(count(r.degree.begin(),r.degree.end(),0) <= K-3);
            for (int j=0; j<N; ++j)
                if ((forms[j].ends | forms[j].inside) & bit(W)) require(!r.paths[j]);
            largest[r.degree] = max(largest[r.degree],r.order);
            best = max(best,r.order);
        }
        require(best == maxOrder);
        for (auto [deg,n] : largest) {
            cout << "contacts ";
            for (int j=0; j<W; ++j) cout << deg[j];
            cout << " order_at_most " << n << '\n';
        }
    }
};

int main() {
    constexpr Mask targets = lengthBit(4)|lengthBit(8)|lengthBit(16);
    Check<4,110,targets|lengthBit(32)>().verify(30);
    Check<5,435,targets|lengthBit(3)>().verify(9);
}
