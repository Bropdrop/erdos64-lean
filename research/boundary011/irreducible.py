#!/usr/bin/env python3
"""All branch sets, all single-edge deletions implicit by cubicity, all short cycles."""
from collections import Counter

N = 20
MATE = [14, 8, 12, 16, 10, 19, 13, 17, 1, 15, 4, 18, 2, 6, 0, 9, 3, 7, 11, 5]
A = [{(i - 1) % N, (i + 1) % N, MATE[i]} for i in range(N)]


def require(condition, subject):
    if not condition:
        raise ValueError(subject)


def check_graph():
    for i in range(N):
        require(i not in A[i] and len(A[i]) == 3, i)
        require(all(0 <= j < N and i in A[j] for j in A[i]), i)
    for vertices in ([7, 17, 16, 15, 9, 8], [11, 12, 13, 14, 15, 16, 17, 18]):
        require(len(set(vertices)) == len(vertices), vertices)
        require(all(u in A[v] for u, v in zip(vertices, vertices[1:] + vertices[:1])), vertices)
    short = Counter()

    def visit(path):
        if len(path) >= 3 and path[0] in A[path[-1]] and path[1] < path[-1]:
            short[len(path)] += 1
        if len(path) < 8:
            for v in A[path[-1]]:
                if v > path[0] and v not in path:
                    visit(path + [v])

    for i in range(N):
        visit([i])
    require(min(short) == 6 and short[8] > 0, short)
    print("Order", N, "degrees", sorted(set(map(len, A))), "cycles through 8", sorted(short.items()))


def branch_sets():
    """Generate exactly the independent sets, pruning only neighbors of previous choices."""
    hist = Counter()
    rows = [sum(1 << j for j in A[i]) for i in range(N)]

    def visit(i, forbidden, support, syndrome):
        if i == N:
            if support:
                counts = [len(A[v] & support) for v in range(N)]
                require(syndrome.bit_count() == sum(c % 2 for c in counts), support)
                hist[syndrome.bit_count()] += 1
                require(sum(c == 2 or c == 3 for c in counts) * 2 ==
                        3 * len(support) - syndrome.bit_count(), support)
            return
        visit(i + 1, forbidden, support, syndrome)
        if not (forbidden >> i) & 1:
            visit(i + 1, forbidden | rows[i], support | {i}, syndrome ^ rows[i])

    visit(0, 0, set(), 0)
    require(min(hist) >= 2, hist)
    print("Nonempty independent sets", sum(hist.values()), "odd neighbor counts", sorted(hist.items()))


def elementary_bounds():
    # A nonempty simple graph of total deficit at most one has order >= 4.
    for v in range(1, 4):
        require(v * (3 - (v - 1)) > 1, v)
    for v in range(4, N + 1):
        min_edges = (3 * v) // 2  # ceil((3v - 1) / 2)
        require(v + 3 * min_edges > N, v)
    print("Common lengths >= 4 excluded by order. Common length 1 excluded by the spanning cycle.")


if __name__ == "__main__":
    check_graph()
    branch_sets()
    elementary_bounds()
