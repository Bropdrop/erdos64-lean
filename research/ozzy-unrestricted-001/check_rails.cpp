// Exhaust all mate words, canonicalized by the order of first occurrence.
// Only ordinary words surviving exclusion of 4,8,16,32,64 are recursed into.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
using namespace std;
struct Search {
  static constexpr int bound = 64;
  int ncolor, height = 0, len[bound]{}, word[bound]{}, allowed[bound]{};
  // level i: primary site 2*i, the selected mate site 2*i+1
  struct Edge {
    int to, length;
  };
  Edge edges[2 * bound][3]{};
  int degree[2 * bound]{};
  bool seen[2 * bound]{};
  uint64_t count[bound]{};
  void push(int a, int b, int length) {
    if (degree[a] >= 3 || degree[b] >= 3)
      throw runtime_error("degree");
    edges[a][degree[a]++] = {b, length};
    edges[b][degree[b]++] = {a, length};
  }
  void pop(int a, int b) {
    --degree[a];
    --degree[b];
    if (edges[a][degree[a]].to != b || edges[b][degree[b]].to != a)
      throw runtime_error("edge order");
  }
  bool bad(int v, int to, int size) {
    if (v == to)
      return size >= 4 && !(size & (size - 1)) && size <= 64;
    if (size + abs((to >> 1) - (v >> 1)) > 64)
      return false;
    seen[v] = true;
    for (int j = 0; j < degree[v]; ++j) {
      auto e = edges[v][j];
      if (!seen[e.to] && bad(e.to, to, size + e.length)) {
        seen[v] = false;
        return true;
      }
    }
    seen[v] = false;
    return false;
  }
  void dfs(int h, int k) {
    if (h >= bound - 1)
      throw runtime_error("unresolved word");
    ++count[h];
    if (h > height) {
      height = h;
      copy(word, word + h, allowed);
    }
    if (h)
      push(2 * h - 2, 2 * h, 1);
    for (int a = 0; a < min(ncolor, k + 1); ++a) {
      int old = len[a] - 1;
      if (old >= 0) {
        int cycle_size = 2 * (h - old + 1);
        if (!(cycle_size & (cycle_size - 1)) && cycle_size <= 64)
          continue;
        if (bad(2 * old + 1, 2 * h, h - old + 1))
          continue;
        push(2 * old + 1, 2 * h + 1, h - old);
      }
      push(2 * h, 2 * h + 1, 1);
      word[h] = a;
      len[a] = h + 1;
      dfs(h + 1, max(k, a + 1));
      len[a] = old + 1;
      pop(2 * h, 2 * h + 1);
      if (old >= 0)
        pop(2 * old + 1, 2 * h + 1);
    }
    if (h)
      pop(2 * h - 2, 2 * h);
  }
  void run() {
    dfs(0, 0);
    uint64_t nodes = 0;
    for (auto c : count)
      nodes += c;
    cout << ncolor << " " << height << " " << nodes << " " << count[height]
         << " ";
    for (int i = 0; i < height; ++i)
      cout << allowed[i];
    cout << endl;
  }
};
int main(int argc, char **argv) {
  int maxcolors = argc > 1 ? stoi(argv[1]) : 8;
  if (maxcolors < 1 || maxcolors > 12)
    throw runtime_error("colors");
  cout << "colors length nodes longest_words first_example" << endl;
  for (int n = 1; n <= maxcolors; ++n) {
    Search search{n};
    search.run();
  }
}
