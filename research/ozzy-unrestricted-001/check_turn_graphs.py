"""Enumerate labeled square-free extensions of 0-1-2-3-4-5-0 through order 8."""
from itertools import combinations


def check(order):
    adj = [set() for _ in range(order)]
    for v in range(6):
        w = (v + 1) % 6
        adj[v].add(w)
        adj[w].add(v)
    optional = [(u, v) for u, v in combinations(range(order), 2) if v not in adj[u]]
    square_free = admissible = sharp = 0

    def octagon(v, seen):
        if len(seen) == 8:
            return 0 in adj[v]
        return any(octagon(w, seen | {w}) for w in adj[v] - seen)

    def enumerate_graphs(start):
        nonlocal square_free, admissible, sharp
        square_free += 1
        if order < 8 or not octagon(0, {0}):
            admissible += 1
            # Each complement 2-a-b-c-0 is simple and avoids vertex 1.
            pairs = {(a, c) for a in adj[2] - {0, 1}
                     for c in adj[0] - {1, 2, a}
                     if (adj[a] & adj[c]) - {0, 1, 2, a, c}}
            left = {a for a, _ in pairs}
            right = {c for _, c in pairs}
            assert left and right
            if min(len(left), len(right)) > 1:
                sharp += 1
            assert any(len(side) <= 2 and all(y in adj[x] for x, y in combinations(side, 2))
                       for side in (left, right)), (adj, pairs)
        for i in range(start, len(optional)):
            u, v = optional[i]
            if any(adj[a] & adj[v] for a in adj[u]):
                # u-a-b-v would close a square. The missing edge uv
                # and absence of loops already make the four vertices distinct.
                continue
            adj[u].add(v)
            adj[v].add(u)
            enumerate_graphs(i + 1)
            adj[u].remove(v)
            adj[v].remove(u)

    enumerate_graphs(0)
    return square_free, admissible, sharp


if __name__ == '__main__':
    expected = {6: (7, 7, 0), 7: (88, 88, 4), 8: (1544, 1382, 112)}
    for n, counts in expected.items():
        observed = check(n)
        assert observed == counts, (n, observed)
        print(n, *observed)
