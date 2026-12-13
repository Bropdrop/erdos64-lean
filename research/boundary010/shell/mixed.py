#!/usr/bin/env python3
"""Exact small sumsets for mixed pentagons and thetas.

The script uses unshifted vertex counts from the local turn table.
"""

from itertools import combinations, combinations_with_replacement

WEIGHTS = ((2, 5), (3, 4), (3, 4, 6, 7), (2, 5, 6), (3, 5, 6), (4, 5, 7))


def sums(rows):
    values = {0}
    for row in rows:
        values = {x + y for x in values for y in WEIGHTS[row]}
    return values


def check_chord():
    graph = [set() for _ in range(7)]
    for path in ((5, 0, 6), (5, 1, 2, 6), (5, 3, 4, 6), (1, 3)):
        for i, j in zip(path, path[1:]):
            graph[i].add(j)
            graph[j].add(i)

    def paths(i, j, visited):
        if i == j:
            yield len(visited)
            return
        for w in graph[i] - visited:
            yield from paths(w, j, visited | {w})

    for i, j in combinations((0, 2, 4), 2):
        lengths = set(paths(i, j, {i}))
        if lengths != set(range(3, 8)) or not set(WEIGHTS[2]) <= lengths:
            raise ValueError((i, j, lengths))
    print("All three U contact pairs checked.")


def main():
    check_chord()
    expected = [
        ("00", 0),
        ("12", 1),
        ("000", 4),
        ("0001", 0),
        ("0002", 0),
        ("01122", 1),
    ]
    checked = 0
    failures = []
    for k in range(2, 11):
        for rows in combinations_with_replacement(range(4), k):
            if rows.count(0) > k - k // 4 or rows.count(1) > (k + 3) // 4:
                continue
            for last in range(6):
                checked += 1
                lengths = sums(rows + (last,))
                if not any(n >= 4 and (n & (n - 1)) == 0 for n in lengths):
                    failures.append(("".join(map(str, rows)), last))

    if failures != expected:
        raise ValueError(failures)
    print("Checked", checked, "multisets with closing row. Exceptions", failures)


if __name__ == "__main__":
    main()
