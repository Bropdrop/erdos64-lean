#!/usr/bin/env python3
"""Test the incidence criterion by direct enumeration, independently of polynomial sums."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def has_witness(n, rows):
    pairs = [tuple(combinations(row, 2)) for row in rows]
    counts = Counter(edge for options in pairs for edge in options)
    if any(count > 1 for count in counts.values()):
        return "square"
    # Each nonempty row must be a path through a separate middle vertex.
    for edges in product(*[options + ((),) for options in pairs]):
        degree = [0] * n
        for edge in edges:
            for u in edge:
                degree[u] += 1
        if any(degree) and sum(max(3 - d, 0) for d in degree if d) <= 1:
            return "subdivision"
    raise AssertionError((n, rows))


def check_tight(n, rows):
    degree = [sum(u in row for row in rows) for u in range(n)]
    short = [0] * (n + len(rows))
    # Choose which edge is assigned to each row. Other edges go to columns.
    for skip in range(-1, len(rows)):
        for assigned in product(*[(-1,) if i == skip else row for i, row in enumerate(rows)]):
            col = [d - assigned.count(u) for u, d in enumerate(degree)]
            if skip == -1:
                if col.count(1) == 1 and col.count(2) == n - 1:
                    short[col.index(1)] += 1
            elif col.count(2) == n:
                short[n + skip] += 1
    for u, d in enumerate(degree):
        assert (d - 1) * short[u] == sum(short[n + i] for i, row in enumerate(rows) if u in row)
    assert not all(x % 2 for x in short)


def main():
    totals = Counter()
    for n in range(1, 5):
        supports = [row for k in range(4) for row in combinations(range(n), k)]
        for r in range(6):
            for rows in combinations_with_replacement(supports, r):
                gap = sum(map(len, rows)) - (2*n + r - 1)
                if gap >= 0:
                    totals[has_witness(n, rows)] += 1
                    if gap == 0:
                        check_tight(n, rows)
                        totals["tight"] += 1
    # Independently include all distinct two-element rows on five or six columns.
    # The threshold here is r >= 2n-1. Try using all rows first.
    for n in (5, 6):
        pairs = list(combinations(range(n), 2))
        for r in range(2*n - 1, len(pairs) + 1):
            for rows in combinations(pairs, r):
                totals[has_witness(n, rows)] += 1
                if r == 2*n - 1:
                    check_tight(n, rows)
                    totals["tight"] += 1
    print("Qualifying matrices up to permutations of rows", totals["square"] + totals["subdivision"])
    print("Checks", dict(sorted(totals.items())))


if __name__ == "__main__":
    main()
