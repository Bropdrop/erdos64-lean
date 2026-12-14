// C++17. Enumerate the reverse peeling orders of peel.md.
// A row is represented by the bit mask of its current columns.
#include <iostream>
#include <vector>

using namespace std;
using Rows = vector<int>;
long long visits[11], low[11], cubic[11], triple[11];

bool legal(const Rows& old, int a, int b) {
    if (!a || !b) return true;
    if (a & b) return false; // Four-cycle.
    for (int r : old) if (r != a && r != b && (a & r))
        for (int s : old) if (s != r && s != a && s != b && (s & b))
            if (r & s & ~(a | b)) return false; // Eight-cycle.
    return true;
}

void generate(int n, int cost, const Rows& old) {
    ++visits[n];
    int high = 0;
    for (int i = 0; i < n; ++i) {
        int degree = 0;
        for (int row : old) if (row >> i & 1) ++degree;
        if (degree > 3) ++high;
    }
    if (high <= 1) ++low[n];
    if (high == 0) ++cubic[n];
    bool allThree = true;
    for (int row : old) if (__builtin_popcount(row) != 3) allThree = false;
    if (allThree) ++triple[n];
    if (n == 10) return;

    Rows choices = {0};
    for (int i = 0; i < n; ++i) choices.push_back(1 << i);
    for (int row : old) if (__builtin_popcount(row) == 2) choices.push_back(row);
    for (int a : choices) for (int b : choices) {
        if (a > b || (a && a == b)) continue;
        int next = cost + (a == 0) + (b == 0);
        if (next > 4 || !legal(old, a, b)) continue;
        Rows fresh;
        for (int r : old) if (r != a && r != b) fresh.push_back(r);
        if (a) fresh.push_back(a | (1 << n));
        if (b) fresh.push_back(b | (1 << n));
        generate(n+1, next, fresh);
    }
}

int main() {
    generate(0, 0, {});
    cout << "columns visits at_most_one_high no_high all_rows_three\n";
    for (int i = 0; i <= 10; ++i)
        cout << i << ' ' << visits[i] << ' ' << low[i] << ' ' << cubic[i] << ' ' << triple[i] << '\n';
    if (visits[10] || low[9] || cubic[8]) return 1;
    for (int i = 4; i <= 9; ++i) if (triple[i]) return 1;
}
