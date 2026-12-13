#!/usr/bin/env python3
"""Small crossing sumsets and contact tables for the exceptional vertex."""

from itertools import combinations_with_replacement
import sys

sys.dont_write_bytecode = True
from mixed import WEIGHTS, sums


def check(condition, case):
    if not condition:
        raise ValueError(case)


def chains():
    for m in (2, 3):
        # h = 0. Spokes h,x_i,a_i have labels 0,i+1,i+m+2.
        graph = [set() for _ in range(2 * m + 3)]
        paths = [(0, i + 1, i + m + 2) for i in range(m + 1)]
        paths.append(range(m + 2, 2 * m + 3))
        for path in paths:
            for x, y in zip(path, path[1:]):
                graph[x].add(y)
                graph[y].add(x)

        def lengths(x, y, seen):
            if x == y:
                yield len(seen)
            else:
                for z in graph[x] - seen:
                    yield from lengths(z, y, seen | {z})

        start = m + 2
        rows = [3, 2, 5, 4] if m == 2 else [3, 2, 5, 5, 5]
        for j, end in enumerate(list(range(1, m + 2)) + [2 * m + 2]):
            values = set(lengths(start, end, {start}))
            check(set(WEIGHTS[rows[j]]) <= values, (m, j, values))
            check(6 in values or j == 2, (m, j, values))
        check({3, 4, 5} <= set(lengths(start, 0, {start})), m)
        print("Checked chain with", m, "outer edges")


def small():
    tests = 0
    failures = []
    for k in range(2, 14):
        for rows in combinations_with_replacement(range(4), k):
            if rows.count(0) > k - k // 4 or rows.count(1) > (k + 3) // 4:
                continue
            lengths = sums(rows)
            for menu in ((5, 6, 7), (6, 7, 8, 9, 10)):
                tests += 1
                if not any((x + y) & (x + y - 1) == 0 for x in lengths for y in menu):
                    failures.append(("".join(map(str, rows)), menu))
    check(failures == [("00011", (5, 6, 7)), ("00113", (5, 6, 7))], failures)
    print("Crossing sums checked", tests, "exceptions", failures)


if __name__ == "__main__":
    chains()
    small()
