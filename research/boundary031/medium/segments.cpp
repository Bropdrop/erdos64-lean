// Grow the segment Y-D-X-W from a distinguished D with both joins included.
#include <algorithm>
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


// Project onto the two adjacent endpoint presentations, adding
// the inner join if it is not already included. The rows returned
// retain their original convention, so joins are never paid twice.
template<class WordT,size_t N>
vector<array<WordT,N>> prune(vector<array<WordT,N>> rows, bool final_join) {
    using Row=array<WordT,N>;
    vector<pair<int,pair<Row,Row>>> ranked;
    for(Row row:rows) {
        Row p=row;
        if(final_join) for(size_t i=0;i<N;i++) p[i]|=row[i^1]<<1;
        int count=0;
        for(Bits v:p)count+=__builtin_popcountll(Word(v))+__builtin_popcountll(Word(v>>64));
        ranked.push_back({count,{p,row}});
    }
    sort(ranked.begin(),ranked.end());
    vector<Row> stay, seen;
    for(auto &item:ranked){
        auto &p=item.second.first;
        bool skip=false;
        for(auto &q:seen){
            bool ok=true;
            for(size_t i=0;i<N;i++) if((p[i]&q[i])!=q[i]){ok=false;break;}
            if(ok){skip=true;break;}
        }
        if(skip) continue;
        stay.push_back(item.second.second);
        for(size_t j=0;j<N;j++){
            Row q;
            for(size_t i=0;i<N;i++) q[i]=p[i^j];
            seen.push_back(q);
        }
    }
    return stay;
}

vector<Bits> costs;
void insert(Bits x) {
    for (auto y:costs) if ((x&y)==y) return;
    costs.erase(remove_if(costs.begin(),costs.end(),[&](Bits v){return (x&v)==x;}),costs.end());
    costs.push_back(x);
}
void collect(const vector<array<Word,2>>& ends){
    for (auto e:ends) for(int i=0;i<2;i++) insert(e[i]|(Bits(e[1-i])<<1));
    cout<<"innermost cases "<<costs.size()<<endl;
    for(auto p:ends)for(auto q:ends)for(int t=0;t<2;t++){
        Bits z = add(p[0]|(p[1]<<1),q[t]) | add(p[1]|(p[0]<<1),q[1-t]);
        insert(z);
    }
    cout<<"all inners "<<costs.size()<<endl;
}
bool inside(Bits e){
    // The two fixed outside paths contribute 2 through 22. All
    // intervening positions, including both joins, are in p.
    for (auto p:costs) {
        Bits z=add(e,Word(p)) | (add(e,Word(p>>64))<<64);
        if (!hits(z,2,22)) return false;
    }
    return true;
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

    int de,dm;
    if(!(cin>>de>>dm)) abort();
    vector<array<Word,2>> ys(de);
    vector<array<Word,4>> xs(dm);
    for(auto &y:ys)for(auto &a:y)if(!(cin>>a))abort();
    for(auto &x:xs)for(auto &a:x)if(!(cin>>a))abort();
    int no;
    if (!(cin >> no) || no <= 0) abort();
    vector<Word> outside(no);
    for (auto &q : outside) if (!(cin >> q) || !(q & 4095)) abort();
    ends = prune(ends,true);
    middle = prune(middle,true);
    full = prune(full,false);
    ys = prune(ys,true);
    xs = prune(xs,true);
    cout << "retained " << full.size() << " " << ends.size() << " " << middle.size()
         << " " << ys.size() << " " << xs.size() << endl;
    collect(ends);
    for (int maximum : {5,8}) {
        bool detour = maximum == 8;
        long long pairs = 0, triples = 0, four = 0, interior = 0;
        for (const auto &p : full)
            for (const auto &y : (detour ? ys : ends))
                for (int i = 0; i < 2; ++i) {
                    ++pairs;
                    Bits f = add(p[0], y[i]) | add(p[1], y[1-i]);
                    Bits g = add(p[2], y[i]) | add(p[3], y[1-i]);
                    int hi = 12*(maximum-2)-1;
                    if (hits(f,3,hi) && hits(g,3,hi)) continue;

                    for (const auto &x : (detour ? xs : middle))
                        for (int j = 0; j < 2; ++j) {
                            ++triples;
                            Bits a = add(f, x[j]) | add(g, x[1-j]);
                            Bits b = add(f, x[2+j]) | add(g, x[3-j]);
                            if (hits(a,2,hi-12) && hits(b,2,hi-12)) continue;

                            for (const auto &w : ends)
                                for (int t = 0; t < 2; ++t) {
                                    ++four;
                                    Bits z = add(a,w[t]) | add(b,w[1-t]);
                                    if (hits(z,1,hi-24)) continue;
                                    ++interior;
                                    if (!detour) {
                                        // One outside position. Its ends stay fixed.
                                        for (auto q : outside) {
                                            bool hit = false;
                                            for (Word u=q; u; u &= u-1) {
                                                int h=__builtin_ctzll(u);
                                                if (hits(z,h,h)) hit = true;
                                            }
                                            if (!hit) abort();
                                        }
                                    } else if (!hits(z,2,23) || !inside(z)) abort();
                                }
                        }
                }
        cout << "orders " << (detour ? "6-8" : "5") << " pairs " << pairs
             << " triples " << triples << " quadruples " << four
             << " interior tests " << interior << endl;
    }
}
