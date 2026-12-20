// Exhaust the two hub projections of HUBS.md, using only lengths 4, 8, 16
// and 32.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
namespace {
constexpr int N = 9;
using List = std::array<int, N *(N - 1) / 2>;
int short_edge[N]{}, long_edge[N]{};
int leaves[37]{}, best[37]{}, max_edges = 0;
long long visits = 0;

int bit(int i) { return 1 << i; }
int pop(int &s) {
  int i = __builtin_ctz(s);
  s &= s - 1;
  return i;
}

void toggle(int *adj, int a, int b) {
  adj[a] ^= bit(b);
  adj[b] ^= bit(a);
}

// One unit in the projection means two original edges.
// Would a new two-unit edge complete a forbidden simple cycle?
bool blocked(int i, int target, int weight, int used) {
  if (i == target)
    return weight == 2 || weight == 6 || weight == 14;
  if (weight >= 14)
    return false;
  if (weight > 6 && weight + 2 * (N - __builtin_popcount(used)) < 14)
    return false;
  int next = short_edge[i] & ~used;
  while (next) {
    int j = pop(next);
    if (blocked(j, target, weight + 1, used | bit(j)))
      return true;
  }
  next = long_edge[i] & ~used;
  while (next) {
    int j = pop(next);
    if (blocked(j, target, weight + 2, used | bit(j)))
      return true;
  }
  return false;
}

// Maximize number of additional two-unit edges, given e one-unit edges.
// A path blocking a pair persists on adding further edges.
void extend(int e, int added, const List &candidates, int count) {
  ++visits;
  best[e] = std::max(best[e], added);
  if (added + count <= best[e])
    return;
  List good;
  int k = 0;
  for (int i = 0; i < count; ++i) {
    int a = candidates[i] / N, b = candidates[i] % N;
    if (!blocked(a, b, 0, bit(a)))
      good[k++] = candidates[i];
  }
  while (added + k > best[e]) {
    int code = good[--k], a = code / N, b = code % N;
    toggle(long_edge, a, b);
    extend(e, added + 1, good, k);
    toggle(long_edge, a, b);
  }
}

void assess(int e) {
  ++leaves[e];
  max_edges = std::max(max_edges, e);
  // Ignore isolates. This covers all smaller supports by padding.
  int deficit = 0;
  for (int adj : short_edge)
    if (adj)
      deficit += std::max(0, 3 - __builtin_popcount(adj));
  if (e && deficit < 3)
    throw std::runtime_error("small deficit");
  if (e < 8)
    return;
  List pairs;
  int k = 0;
  for (int i = 0; i < N; ++i)
    for (int j = i + 1; j < N; ++j)
      pairs[k++] = N * i + j;
  extend(e, 0, pairs, k);
}

bool path(int a, int b, int length, int used) {
  if (!length)
    return a == b;
  if (a == b)
    return false;
  int next = short_edge[a] & ~used;
  while (next) {
    int j = pop(next);
    if (path(j, b, length - 1, used | bit(j)))
      return true;
  }
  return false;
}

// Put a maximum-degree vertex first. Within each class having the same
// earlier neighbors, order neighbors of the current row before nonneighbors.
void generate(int a, int b, int cap, int e) {
  if (a == N) {
    assess(e);
    return;
  }
  int degree = __builtin_popcount(short_edge[a]);
  if (degree > cap)
    return;
  if (b == N || degree == cap) {
    generate(a + 1, a + 2, a == 0 ? degree : cap, e);
    return;
  }
  generate(a, b + 1, cap, e);
  int prefix = bit(a) - 1;
  if (b > a + 1 && (short_edge[b - 1] & prefix) == (short_edge[b] & prefix) &&
      !(short_edge[b - 1] & bit(a)))
    return;
  if (path(a, b, 3, bit(a)) || path(a, b, 7, bit(a)))
    return;
  toggle(short_edge, a, b);
  generate(a, b + 1, cap, e + 1);
  toggle(short_edge, a, b);
}
} // namespace
int main() {
  generate(0, 1, N, 0);
  int total = 0;
  for (int x : leaves)
    total += x;
  std::cout << "short projections " << total << ", maximum edges " << max_edges
            << ", no nonempty support with deficit below three\n";
  if (max_edges != 12)
    throw std::runtime_error("edge bound");
  for (int e = 8; e <= 12; ++e) {
    std::cout << "e=" << e << ", projections " << leaves[e] << ", max long "
              << best[e] << "\n";
    if (!leaves[e] || 2 * e + (7 * best[e] + 60) / 3 > 55)
      throw std::runtime_error("mixed bound");
  }
  std::cout << "mixed search visits " << visits << "\n";
}
