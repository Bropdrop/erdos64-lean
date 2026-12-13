#!/usr/bin/env python3
"""Verify the small arithmetic reduction and the two local contact tables."""

from itertools import combinations, product


def check(condition, message):
    if not condition:
        raise ValueError(message)


# The first two rows are pentagon turns. The other four are theta turns.
# Each value is number of vertices visited minus four.
ROWS = ((-2, 1), (-1, 0), (-1, 0, 2, 3), (-2, 1, 2),
        (-1, 1, 2), (0, 1, 3))


def local():
    # 5,6 are the two degree-three poles, 0 is the short middle vertex.
    graph = [set() for _ in range(7)]
    for path in ((5, 0, 6), (5, 1, 2, 6), (5, 3, 4, 6)):
        for v, w in zip(path, path[1:]):
            graph[v].add(w)
            graph[w].add(v)

    def routes(v, w, seen):
        if v == w:
            yield len(seen) - 4
        else:
            for z in graph[v] - seen:
                yield from routes(z, w, seen | {z})

    for i, j in combinations(range(5), 2):
        row = (2 if i == 0 else 3 if (i, j) in ((1, 2), (3, 4))
               else 4 if (i, j) in ((1, 3), (2, 4)) else 5)
        check(set(routes(i, j, {i})) == set(ROWS[row]), (i, j))
    # Two links joining the same two pieces give a cycle of length
    # eight plus the sum of the corresponding two row entries.
    allowed = []
    for i in range(6):
        for j in range(i, 6):
            if not any(8 + x + y in (4, 8) for x in ROWS[i] for y in ROWS[j]):
                allowed.append((i, j))
    check(allowed == [(0, 5), (3, 5)], allowed)
    print("All ten theta turn pairs and 21 two-link tests passed.")


def sums():
    for row in ROWS:
        check(any(sum(t) == 0 for t in product(row, repeat=3)), row)
    failures = []
    tested = 0
    for counts in product(range(6), repeat=6):
        n = sum(counts)
        if n < 4 or n % 3 == 0:
            continue
        tested += 1
        possible = {0}
        for m, row in zip(counts, ROWS):
            for _ in range(m):
                possible = {x + y for x in possible for y in row}
        if 0 not in possible and -2 * n not in possible:
            failures.append(counts)
    check(failures == [(3, 0, 0, 0, 1, 0), (4, 0, 0, 0, 0, 1)], failures)
    print("Reduced multisets checked", tested, "exceptional multisets", failures)


if __name__ == "__main__":
    local()
    sums()
