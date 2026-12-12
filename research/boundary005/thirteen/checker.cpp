// Verify one proof tree from stdin. No path search or pruning heuristic.
#include <cstdio>
#include <cstdlib>
#include <vector>

struct Vertex {
    int previous;
    int next;
    int begin, end;
    int mate = -1;
};
std::vector<Vertex> graph;
int minimum = 0;
bool longer = false;
long long nodes = 0, cycles[33] = {};

void require(bool condition) {
    if (!condition) {
        std::fprintf(stderr, "invalid proof at node %lld\n", nodes);
        std::exit(1);
    }
}

int readByte() {
    int b = std::getchar();
    require(b != EOF);
    return b;
}

void checkPath(int start, int target, unsigned word) {
    bool visited[128] = {};
    int before = -1, v = start, length = 0;
    visited[v] = true;
    while (word > 1) {
        int turn = word % 2;
        word /= 2;
        Vertex u = graph[v];
        int chosen = -1;
        for (int a : {u.previous, u.next, u.mate}) {
            if (a == before || a == -1) continue;
            if (turn == 0) {
                chosen = a;
                break;
            }
            --turn;
        }
        require(chosen >= 0 && !visited[chosen]);
        visited[chosen] = true;
        ++length;
        before = v;
        v = chosen;
    }
    require(v == target);
    require(length == 3 || length == 7 || length == 15 || (longer && length == 31));
    ++cycles[length + 1];
}

void checkTree() {
    ++nodes;
    const int x = readByte();
    // This also rejects every attempted completion.
    require(x < int(graph.size()) && graph[x].mate == -1);
    std::vector<int> recurse;
    bool seenSize[129] = {};
    for (int y = (x + 2) % 4; y < int(graph.size()); y += 4) {
        if (graph[y].mate != -1) continue;
        int diff = std::abs(y - x);
        if (diff < minimum || int(graph.size()) - diff < minimum) continue;
        if (longer && graph[y].begin != graph[x].begin) {
            int lo = graph[y].begin, hi = graph[y].end;
            bool empty = true;
            for (int i = lo; i <= hi; ++i)
                if (graph[i].mate >= 0) empty = false;
            if (empty) {
                if (seenSize[hi - lo + 1]) continue;
                seenSize[hi - lo + 1] = true;
            }
        }
        unsigned word = 0;
        for (int j = 0; j < (longer ? 4 : 2); ++j)
            word |= unsigned(readByte()) << (8 * j);
        if (word) checkPath(x, y, word);
        else recurse.push_back(y);
    }
    for (int y : recurse) {
        graph[x].mate = y;
        graph[y].mate = x;
        checkTree();
        graph[x].mate = graph[y].mate = -1;
    }
}

int main(int argc, char **argv) {
    require(argc >= 3);
    for (int k = 2; k < argc; ++k) {
        int part = std::atoi(argv[k]);
        require(part >= 3 && part != 4 && part <= 32);
        int first = int(graph.size()), last = first + 4 * part - 1;
        require(last < 128);
        for (int i = first; i <= last; ++i)
            graph.push_back({i == first ? last : i - 1, i == last ? first : i + 1, first, last});
    }
    longer = graph.size() > 64;
    int y = std::atoi(argv[1]);
    require(y >= 0 && y < int(graph.size()) && y % 4 == 2);
    if (argc == 3) {
        require(2 * y <= int(graph.size()));
        minimum = y;
    }
    graph[0].mate = y;
    graph[y].mate = 0;
    checkTree();
    require(std::getchar() == EOF && !std::ferror(stdin));
    std::printf("%lld %lld %lld %lld %lld\n", nodes, cycles[4], cycles[8], cycles[16], cycles[32]);
}
