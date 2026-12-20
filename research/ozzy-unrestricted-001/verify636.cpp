// Reconstruct the cover from Packet 042's width-three insertion list.
#include <algorithm>
#include <array>
#include <ctime>
#include <fstream>
#include <iostream>
#include <string>
#include <queue>
#include <stdexcept>
using namespace std;
constexpr int n = 636;
bool edges[106][106], visited[n];
int adj[n][3], degree[n], dist_to_root[n], seq[n], root;
long long cycles[33], calls;
void require(bool b) {
  if (!b)
    throw runtime_error("invalid graph or input");
}
void edge(int a, int b) {
  require(a != b && degree[a] < 3 && degree[b] < 3);
  for (int i = 0; i < degree[a]; ++i)
    require(adj[a][i] != b);
  adj[a][degree[a]++] = b;
  adj[b][degree[b]++] = a;
}
void build(const char *file, bool control) {
  ifstream f(file);
  for (int i = 3; i < 106; ++i) {
    int v, b[3], mask;
    require((f >> v >> b[0] >> b[1] >> b[2] >> mask) && v == i && mask >= 0 &&
            mask < 8);
    for (int j = 0; j < 3; ++j)
      if ((mask >> j) & 1) {
        int a = b[j];
        require(a >= 0 && a < v && !edges[a][v]);
        edges[a][v] = true;
      }
  }
  string tail;
  require(!(f >> tail) && !edges[0][24]);
  edges[0][24] = true;
  int voltage[106][106]{};
  auto set = [&](int a, int b, int r) {
    if (a > b) {
      swap(a, b);
      r = 6 - r;
    }
    require(edges[a][b]);
    voltage[a][b] = r;
  };
  set(22, 58, control ? 0 : 3);
  set(19, 78, 1);
  set(20, 64, 5);
  set(86, 3, 2);
  set(93, 3, 4);
  for (int a = 0; a < 106; ++a)
    for (int b = a + 1; b < 106; ++b)
      if (edges[a][b])
        for (int s = 0; s < 6; ++s)
          edge(a + 106 * s, b + 106 * ((s + voltage[a][b]) % 6));
  for (int v = 0; v < n; ++v)
    require(degree[v] == 3);
}
void bfs(int s) {
  fill_n(dist_to_root, n, n);
  queue<int> q;
  dist_to_root[s] = 0;
  q.push(s);
  while (!q.empty()) {
    int v = q.front();
    q.pop();
    for (int w : adj[v])
      if (w > s && dist_to_root[w] == n) {
        dist_to_root[w] = dist_to_root[v] + 1;
        q.push(w);
      }
  }
}
void traverse(int v, int size) {
  ++calls;
  visited[v] = true;
  seq[size - 1] = v;
  for (int w : adj[v]) {
    if (w == root && size >= 3 && seq[1] < v) {
      if (++cycles[size] == 1 && (size & (size - 1)) == 0) {
        cout << "witness " << size;
        for (int i = 0; i < size; i++)
          cout << " " << seq[i];
        cout << endl;
      }
    }
    if (w > root && !visited[w] && size + dist_to_root[w] <= 32)
      traverse(w, size + 1);
  }
  visited[v] = false;
}
int main(int argc, char **argv) {
  bool control = argc == 3 && string(argv[2]) == "--negative";
  require(argc == 2 || control);
  build(argv[1], control);
  bfs(0);
  require(*max_element(dist_to_root, dist_to_root + n) < n);
  cout << "connected cubic 636 vertices 954 edges" << endl;
  clock_t start = clock();
  for (root = 0; root < n; ++root) {
    bfs(root);
    traverse(root, 1);
  }
  for (int i = 3; i <= 32; ++i)
    cout << i << " " << cycles[i] << "\n";
  cout << "paths " << calls << " CPU "
       << double(clock() - start) / CLOCKS_PER_SEC << endl;
  require(!cycles[4] && !cycles[8] && !cycles[16]);
  require(cycles[32] == (control ? 258198 : 0));
}
