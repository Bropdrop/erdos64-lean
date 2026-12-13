// The driver extracts the exterior-face checker from packet 030 unchanged.
#include "exterior.h"

int main() {
    int n;
    require(bool(cin >> n) && n > 0);
    int total[2]{}, valid[2]{}, passed[2]{};
    for (int i = 0; i < n; i++) {
        int square, vertices, faces, edges, marks;
        require(bool(cin >> square >> vertices >> faces >> edges >> marks));
        require((square == 0 || square == 1) && vertices > 0 && vertices <= 80);
        total[square]++;
        Graph g;
        for (int j = 0; j < edges; j++) {
            int u, v;
            require(bool(cin >> u >> v) && u >= 0 && u < v && v < vertices);
            g.append(u, v);
        }
        require(marks > 0 && marks < 31);
        free_marks.resize(marks);
        for (auto &s : free_marks)
            require(bool(cin >> s.id >> s.x >> s.y >> s.center));
        if (g.valid(faces)) {
            valid[square]++;
            require(vertices <= 64);
            if (cover(g))
                passed[square]++;
        }
    }
    for (int i : {0, 1}) {
        cout << "order " << i + 3 << " cores " << total[i] << " valid " << valid[i]
             << " passing " << passed[i] << endl;
        require(total[i] > 0 && !passed[i]);
    }
}
