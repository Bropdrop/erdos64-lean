// Verify both inductive tables, concatenated on standard input.
// C++20. Read the table on standard input. No reliance on assertions.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

using Bits = std::uint64_t;
Bits SHORT = (1u << 16) - 1; // lengths strictly below 16
Bits BAD = (1u << 4) | (1u << 8) | (1u << 16);

Bits sums(Bits x, Bits y) {
    Bits out = 0;
    for (; x; x &= x - 1)
        out |= y << std::countr_zero(x);
    return out;
}

struct Entry {
    int degree = 0;
    Bits avoid = 0, visit = 0;
    auto operator<=>(const Entry&) const = default;
};
using State = std::array<Entry, 3>;
std::vector<State> table, exceptional;
bool second=false;
std::map<State, int> order_bound{{State{}, 0}};

void require(bool b) {
    if (!b) throw std::runtime_error("certificate failure");
}

void load() {
    State s;
    for (int r = 0; r < 18; ++r) {
        int n = 0;
        require(bool(std::cin >> n) && 1 <= n && n <= 15);
        for (auto& [d,p,q] : s) {
            require(bool(std::cin >> d >> p >> q));
            require(1 <= d && d <= 2);
            require(((p | q) & ~SHORT) == 0 && p != 0);
        }
        std::sort(s.begin(), s.end());
        do {
            table.push_back(s);
            order_bound[s]=n;
        } while (std::next_permutation(s.begin(), s.end()));
    }
    for (int r = 0; r < 422; ++r) {
        for (auto& [d,p,q] : s) {
            require(bool(std::cin >> d >> p >> q));
            require(0 <= d && d <= 3);
            require((p|q)<(Bits(1)<<32));
        }
        std::sort(s.begin(), s.end());
        do exceptional.push_back(s); while (std::next_permutation(s.begin(), s.end()));
    }
    std::sort(exceptional.begin(), exceptional.end());
    require(exceptional.size() == 2155);
    require(std::adjacent_find(exceptional.begin(), exceptional.end()) == exceptional.end());
    std::cin >> std::ws;
    require(std::cin.eof());
    std::sort(table.begin(), table.end());
    require(table.size() == 60);
    require(std::adjacent_find(table.begin(), table.end()) == table.end());
}

void covered(const State& s, int interior) {
    // Degrees in a covering state are upper bounds, masks are lower bounds.
    for (const auto& t : (second ? exceptional : table)) {
        bool ok = second || order_bound.at(t) >= interior;
        for (int i=0; i<3; ++i) {
            if (std::min(3,s[i].degree) > t[i].degree || (t[i].avoid & ~s[i].avoid)
                || (t[i].visit & ~s[i].visit)) {
                ok = false;
                break;
            }
        }
        if (ok) return;
    }
    throw std::runtime_error("uncovered transition");
}

bool join(const State& x, const State& y) {
    State z;
    for (int i=0; i<3; ++i) {
        int j=(i+1)%3, k=(i+2)%3;
        Bits cycles = sums(x[i].avoid, y[i].avoid | y[i].visit)
                    | sums(x[i].visit, y[i].avoid);
        if (cycles & BAD) return false;
        z[i].degree = x[i].degree + y[i].degree;
        z[i].avoid = x[i].avoid | y[i].avoid;
        z[i].visit = (x[i].visit | y[i].visit | sums(x[j].avoid, y[k].avoid)
                                                | sums(x[k].avoid, y[j].avoid)) & SHORT;
    }
    covered(z, second ? 0 : order_bound.at(x) + order_bound.at(y));
    return true;
}

// For a parent triangle 0,1,2 and a newly interior vertex 3.
struct Arc {
    int source, end, inside;
    Bits lengths;
};
struct Bag {
    std::array<int,4> degree{};
    std::vector<Arc> arcs[4];
    State result{};
    int interior = 1;

    void add(int color, int u, int v, int interior, Bits lengths) {
        if (lengths) {
            arcs[u].push_back({color,v,interior,lengths});
            arcs[v].push_back({color,u,interior,lengths});
        }
    }

    // Replace terminal i by vertex 3 in the i-th child triangle.
    void child(int i, const State& s) {
        if (!second) interior += order_bound.at(s);
        int f[3]={0,1,2};
        f[i]=3;
        for (int a=0; a<3; ++a) {
            int u=f[(a+1)%3], v=f[(a+2)%3];
            degree[f[a]] += s[a].degree;
            add(i,u,v,0,s[a].avoid);
            add(i,u,v,1<<f[a],s[a].visit);
        }
    }

    // Enumerate simple sequences of differently sourced arcs.
    // Return false on a forbidden cycle. Keep all paths between parent terminals.
    bool extend(int start, int here, int used, int colors, Bits lengths) {
        for (const Arc& e : arcs[here]) {
            int color=1<<e.source;
            if ((colors & color) || (used & e.inside)) continue;
            if (e.end == start) {
                if (sums(lengths, e.lengths) & BAD) return false;
                continue;
            }
            if (used & (1<<e.end)) continue;
            Bits z = sums(lengths, e.lengths) & SHORT;
            if (!z) continue;
            int next = used | e.inside | (1<<e.end);
            if (e.end < 3) {
                int i=3-start-e.end;
                if (next & (1<<i)) result[i].visit |= z;
                else result[i].avoid |= z;
            }
            if (!extend(start, e.end, next, colors | color, z)) return false;
        }
        return true;
    }

    bool verify(int mask, int required) {
        for (int i=0; i<3; ++i) if (mask & (1<<i)) {
            ++degree[i];
            ++degree[3];
            add(3+i,3,i,0,1u<<1);
        }
        if (degree[3] < required) return false;
        for (int i=0; i<3; ++i) {
            result[i].degree = degree[i];
            if (!extend(i,i,1<<i,0,1)) return false;
        }
        covered(result, interior);
        return true;
    }
};

// Children in distinct slots i,j share exactly the two terminals
// opposite j in child i and opposite i in child j.
bool clash(const State& x, int i, const State& y, int j) {
    return (sums(x[j].avoid | x[j].visit, y[i].avoid | y[i].visit) & BAD) != 0;
}

void replay() {
    const auto& tested = second ? exceptional : table;
    unsigned joins=0, forgotten=0, closed=0;
    for (const State& x : tested)
        for (const State& y : table) joins += join(x,y);

    auto allowed = table;
    allowed.push_back(State{}); // an empty ordinary child is allowed in each slot
    auto insert = [&](const State& x, const State& y, const State& z, int required) {
        if (clash(x,0,y,1) || clash(x,0,z,2) || clash(y,1,z,2)) return;
        Bag b;
        b.child(0,x); b.child(1,y); b.child(2,z);
        for (int mask=0; mask<8; ++mask) forgotten += Bag(b).verify(mask,required);
    };
    for (const State& x : allowed)
      for (const State& y : allowed)
        for (const State& z : allowed) insert(x,y,z,second ? 2 : 3);

    if (second) {
        for (const State& x : exceptional)
          for (const State& y : allowed)
            for (const State& z : allowed) {
                insert(x,y,z,3);
                insert(y,x,z,3);
                insert(y,z,x,3);
            }
    }

    unsigned least=9;
    for (const State& x : tested)
      for (unsigned edges=0; edges<8; ++edges) {
        // Bit i is the root edge opposite i.
        unsigned deficit=0;
        bool safe=true;
        for (int i=0; i<3; ++i) {
            int opposite=(edges>>i)&1;
            int incident=std::popcount(edges)-opposite;
            if (opposite && (((x[i].avoid | x[i].visit)<<1) & BAD)) safe=false;
            if (incident==2 && ((x[i].avoid<<2) & BAD)) safe=false;
            deficit += std::max(0,3-x[i].degree-incident);
        }
        if (safe) {
            ++closed;
            least=std::min(least,deficit);
        }
      }
    require(least==(second ? 2u : 3u));
    auto a=allowed.size(), t=tested.size();
    std::cout << (second ? "one interior exception" : "ordinary") << "\n"
              << "states " << t << "\n"
              << "joins " << joins << "/" << t*table.size() << "\n"
              << "forget " << forgotten << "/" << 8*a*a*(a+(second ? 3*t : 0)) << "\n"
              << "closures " << closed << "/" << t*8 << "\n"
              << "minimum root deficit " << least << "\n";
}

int main() {
    load();
    replay();
    second=true;
    SHORT=(Bits(1)<<32)-1;
    BAD|=Bits(1)<<32;
    replay();
}
