// Exhaust the nontrivial bead cases of the 15-site cover test in RINGS.md.
// The argument for disconnected covers applies the result on each orbit.
// All search bounds are exact. Compile with a C++17 compiler with GCC builtins.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Mask = uint64_t;
using Triple = array<int, 3>;
constexpr Mask bit(int i) { return Mask{1} << i; }
int take(Mask &s) {
  int i = __builtin_ctzll(s);
  s &= s - 1;
  return i;
}
// One lifted 7-site piece. At most 49 vertices. The port indices
// 0..n-1 are over site 2 and n..2n-1 are over site 5.
struct Bead {
  int n;
  Mask adj[50]{};
  Mask path[14][14]{};
  void link(int a, int b) {
    adj[a] |= bit(b);
    adj[b] |= bit(a);
  }
  int vertex(int port) const {
    return (port < n ? 2 * n + port : 4 * n + port);
  }
  void walk(int i, int u, int len, Mask fresh, Mask targets) {
    if (targets & bit(u))
      path[i][u % n + (u / n == 5 ? n : 0)] |= bit(len);
    if (len == 30)
      return;
    Mask next = fresh & adj[u];
    while (next) {
      int v = take(next);
      walk(i, v, len + 1, fresh ^ bit(v), targets);
    }
  }
  void routes() {
    Mask targets = 0;
    for (int i = 0; i < 2 * n; i++)
      targets |= bit(vertex(i));
    for (int i = 0; i < 2 * n; i++)
      walk(i, vertex(i), 0, (bit(n * 7) - 1) ^ bit(vertex(i)), targets);
  }
  bool cycle(int v, int len, Mask fresh, Mask end, int cap) const {
    if (len >= 4 && (len & (len - 1)) == 0 && (adj[v] & end))
      return true;
    if (len == cap)
      return false;
    Mask m = fresh & adj[v];
    while (m) {
      int w = take(m);
      if (cycle(w, len + 1, fresh ^ bit(w), end, cap))
        return true;
    }
    return false;
  }
  bool bad(int cap) const {
    Mask fresh = bit(n * 7) - 1;
    for (int u = 0; u < n * 7; u++) {
      fresh ^= bit(u);
      if (__builtin_popcountll(fresh & adj[u]) >= 2 &&
          cycle(u, 1, fresh, bit(u), cap))
        return true;
    }
    return false;
  }
};
int n;
using Perm = vector<int>;
vector<Perm> P, conjugates;
// Make six tree permutations identity. Only three chords remain.
Bead build(Triple t) {
  Bead b{};
  b.n = n;
  for (int k = 0; k < n; k++) {
    b.link(k, n + k);
    b.link(k, 2 * n + k);
    b.link(k, 3 * n + k);
    b.link(3 * n + k, 4 * n + k);
    b.link(3 * n + k, 5 * n + k);
    b.link(n + k, 6 * n + k);
    b.link(n + k, 2 * n + P[t[0]][k]);
    b.link(4 * n + k, 5 * n + P[t[1]][k]);
    b.link(4 * n + k, 6 * n + P[t[2]][k]);
  }
  return b;
}
// Two routes, one in each disjoint bead, plus two distinct joins.
bool conflict(Mask a, Mask b, int extra) {
  while (a) {
    int k = take(a) + extra;
    for (int x = 4; x <= 32; x *= 2)
      if (k < x && (b & bit(x - k)))
        return true;
  }
  return false;
}
vector<Triple> reps;
vector<Bead> beads;
long long nodes = 0, complete = 0, viable = 0;
using Adj = array<vector<int>, 105>;
int witness[105];
bool walk(const Adj &g, int start, int v, int len, int lim, bool used[]) {
  witness[len - 1] = v;
  if (len == lim)
    return find(g[v].begin(), g[v].end(), start) != g[v].end();
  for (int u : g[v])
    if (u > start && !used[u]) {
      used[u] = true;
      if (walk(g, start, u, len + 1, lim, used))
        return true;
      used[u] = false;
    }
  return false;
}
bool hascycle(const Adj &g, int lim) {
  bool used[105] = {};
  for (int i = 0; i <= 15 * n - lim; i++)
    if (walk(g, i, i, 1, lim, used))
      return true;
  return false;
}
long long tested, live32;
void exact(int ai, int bi, int out[]) {
  Adj g;
  auto add = [&](int v, int w) {
    g[v].push_back(w);
    g[w].push_back(v);
  };
  for (int t : {0, 1}) {
    const Bead &b = beads[t ? bi : ai];
    for (int v = 0; v < 7 * n; v++)
      for (auto x = b.adj[v]; x;) {
        int w = take(x);
        if (v < w)
          add(v + 7 * n * t, w + 7 * n * t);
      }
  }
  for (int i = 0; i < 2 * n; i++) {
    int u = beads[ai].vertex(i), v = beads[bi].vertex(out[i]) + 7 * n;
    if (i < n)
      add(u, v);
    else {
      add(u, 13 * n + i);
      add(13 * n + i, v);
    }
  }
  tested++;
  if (!hascycle(g, 32) && !hascycle(g, 16)) {
    live32++;
    {
      cout << "final bead pair " << ai << " " << bi << " matchings";
      for (int i = 0; i < 2 * n; i++)
        cout << " " << out[i];
      cout << endl;
    }
    if (!hascycle(g, 64))
      throw runtime_error("unresolved component");
    cout << "64-cycle";
    for (int k = 0; k < 64; k++)
      cout << " " << witness[k];
    cout << endl;
  }
}

vector<vector<int>> aut;
long long stage = 0, second = 0, connected = 0;
// Close a single sheet under positive powers of the chord permutations
// (which include inverses in a finite group), and both ways across joins.
bool transitive(int ai, int bi, int out[]) {
  Mask reach = 1, targets = 0, old, oldT;
  do {
    old = reach;
    oldT = targets;
    for (int i = 0; i < n; i++) {
      if (reach & bit(i)) {
        for (int x : reps[ai])
          reach |= bit(P[x][i]);
        targets |= bit(out[i]) | bit(out[n + i] - n);
      }
      if (targets & bit(i))
        for (int x : reps[bi])
          targets |= bit(P[x][i]);
    }
    for (int i = 0; i < n; i++)
      if (targets & (bit(out[i]) | bit(out[n + i] - n)))
        reach |= bit(i);
  } while (reach != old || targets != oldT);
  // Every right sheet is matched to a left sheet.
  return reach == bit(n) - 1;
}
using Sym = pair<int, int>;
void match(const Bead &A, const Bead &B, int i, Mask used, int out[], int ai,
           int bi, const vector<int> &fix, const vector<Sym> &both) {
  vector<Sym> stabilizers;
  // The direct matching M is now fixed. Compute left/right symmetries
  // (a,b) preserving it, so b = M a M^{-1}. Save (inverse(a), b).
  if (i == n) {

    for (int a : aut[ai]) {
      Perm b(n);
      for (int j = 0; j < n; j++)
        b[out[j]] = out[P[a][j]];
      int t = lower_bound(P.begin(), P.end(), b) - P.begin();
      if (binary_search(aut[bi].begin(), aut[bi].end(), t)) {
        Perm inv(n);
        for (int j = 0; j < n; j++)
          inv[P[a][j]] = j;
        stabilizers.emplace_back(
            lower_bound(P.begin(), P.end(), inv) - P.begin(), t);
      } else {
        // Try reducing by left action and right canonicalization.
        // Optional speed-up. Skipping this reduction only leaves duplicates.
        if (aut[bi].size() > 12)
          continue;
        for (int b : aut[bi]) {
          int j = 0;
          while (j < n && P[b][out[P[a][j]]] == out[j])
            j++;
          if (j < n && P[b][out[P[a][j]]] < out[j])
            return;
        }
      }
    }
    stage++;
  }
  // The second matching T is complete. Retain its least image under
  // b T a^{-1} with the direct matching fixed.
  if (i == 2 * n) {
    complete++;
    for (auto [a, b] : both) {
      int j = 0;
      while (j < n && P[b][out[n + P[a][j]] - n] == out[j + n] - n)
        j++;
      if (j < n && P[b][out[n + P[a][j]] - n] < out[j + n] - n)
        return;
    }
    second++;
    if (!transitive(ai, bi, out))
      return;
    connected++;
    exact(ai, bi, out);
    return;
  }
  int offset = i < n ? 0 : n;
  for (int v = offset; v < offset + n; v++)
    if (!(bit(v) & used)) {
      nodes++;
      bool ok = true;
      for (int j = 0; j < i; j++) {
        if (conflict(A.path[i][j], B.path[v][out[j]],
                     2 + (i >= n) + (j >= n))) {
          ok = false;
          break;
        }
      }
      if (!ok)
        continue;
      vector<int> next;
      // Among right relabelings fixing the existing prefix, choose the
      // smallest possible image of this next direct join.
      if (i < n) {
        for (int r : fix) {
          int w = P[r][v];
          if (w < v) {
            ok = false;
            break;
          }
          if (w == v)
            next.push_back(r);
        }
      }
      if (!ok)
        continue;
      out[i] = v;
      match(A, B, i + 1, used | bit(v), out, ai, bi, next,
            i == n ? stabilizers : both);
    }
}
int main(int argc, char **argv) {
  if (argc != 2)
    throw runtime_error("supply sheet count 1..7");
  n = stoi(argv[1]);
  if (n < 1 || n > 7)
    return 1;
  Perm p(n);
  iota(p.begin(), p.end(), 0);
  do
    P.push_back(p);
  while (next_permutation(p.begin(), p.end()));
  int s = P.size();
  map<Perm, int> id;
  for (int i = 0; i < s; i++)
    id[P[i]] = i;
  for (auto &r : P) {
    Perm row;
    for (auto &x : P) {
      for (int k = 0; k < n; k++)
        p[r[k]] = r[x[k]];
      row.push_back(id.at(p));
    }
    conjugates.push_back(row);
  }
  // Take the lexicographic minimum of each simultaneous conjugacy class.
  int can = 0, live = 0;
  for (int a = 0; a < s; a++) {
    vector<int> stab;
    bool ok = true;
    for (int r = 0; r < s; r++) {
      int x = conjugates[r][a];
      if (x < a)
        ok = false;
      if (x == a)
        stab.push_back(r);
    }
    if (!ok)
      continue;
    for (int b = 0; b < s; b++) {
      vector<int> fix;
      ok = true;
      for (int r : stab) {
        int x = conjugates[r][b];
        if (x < b)
          ok = false;
        if (x == b)
          fix.push_back(r);
      }
      if (!ok)
        continue;
      for (int c = 0; c < s; c++) {
        if (any_of(fix.begin(), fix.end(),
                   [&](int r) { return conjugates[r][c] < c; }))
          continue;
        can++;
        Bead B = build({a, b, c});
        if (B.bad(16))
          continue;
        live++;
        if (7 * n >= 32 && B.bad(32))
          continue;
        B.routes();
        beads.push_back(B);
        reps.push_back({a, b, c});
      }
    }
  }
  const int classes[] = {0, 1, 8, 49, 681, 14721, 524137, 25471105};
  if (can != classes[n] || reps.empty() || reps.front() != Triple{0, 0, 0})
    throw runtime_error("bead census");
  cout << "sheets " << n << " triples " << can << " through16 " << live
       << " through32 " << reps.size() << endl;
  for (auto t : reps) {
    vector<int> sub;
    for (int r = 0; r < s; r++)
      if (all_of(t.begin(), t.end(),
                 [&](int x) { return conjugates[r][x] == x; }))
        sub.push_back(r);
    aut.push_back(sub);
  }
  // Interchange the two beads if convenient. Omit only (0,0):
  // the identity triples are precisely the conclusion we seek.
  for (int a = 1; a < int(reps.size()); a++)
    for (int b = 0; b <= a; b++) {
      int out[14];
      auto last = complete;
      int x = a, y = b;
      if (aut[x].size() > aut[y].size())
        swap(x, y);
      match(beads[x], beads[y], 0, 0, out, x, y, aut[y], {});
      if (complete > last)
        viable++;
    }
  cout << "extensions " << nodes << " first matchings " << stage
       << " second matchings " << complete
       << " bead pairs reaching both matchings " << viable << " after symmetry "
       << second << " connected " << tested << " requiring64 " << live32
       << endl;
  if (connected != tested)
    throw runtime_error("incomplete cycle tests");
}
