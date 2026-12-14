// Compile after the endpoint recurrence in boundary030/segments/check.cpp.
#include <algorithm>
#include <cstdint>
using Matrix = array<uint64_t, 4>;

Rows prune(Rows rows) {
    sort(rows.begin(), rows.end(), [](const auto &a, const auto &b) {
        return a.size() != b.size() ? a.size() < b.size() : a < b;
    });
    vector<Matrix> masks;
    Rows out;
    for (const auto &r : rows) {
        Matrix x{};
        for (int code : r) {
            if (code / 4 >= 62) abort();
            for (int h = 0; h < 4; h++)
                x[h] |= uint64_t(1) << (code / 4 + __builtin_popcount((code % 4) ^ h));
        }
        bool dominated = false;
        for (const auto &y : masks) {
            if (!(y[0] & ~x[0]) && !(y[1] & ~x[1]) &&
                !(y[2] & ~x[2]) && !(y[3] & ~x[3])) {
                dominated = true;
                break;
            }
        }
        if (!dominated) {
            out.push_back(r);
            masks.push_back(x);
        }
    }
    cout << "retained " << out.size() << " of " << rows.size() << endl;
    return out;
}
int main() {
    auto ordinary = read_rows();
    auto signed_new = prune(read_rows());
    auto flexible = prune(read_rows());
    ordinary.insert(ordinary.end(), signed_new.begin(), signed_new.end());
    ordinary = prune(ordinary);
    run(signed_new, ordinary, false);
    ordinary.insert(ordinary.end(), flexible.begin(), flexible.end());
    ordinary = prune(ordinary);
    run(flexible, ordinary, true);
    auto last = prune(read_rows());
    ordinary.insert(ordinary.end(), last.begin(), last.end());
    ordinary = prune(ordinary);
    last_group(last, ordinary);
}
