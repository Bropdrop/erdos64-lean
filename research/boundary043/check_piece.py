#!/usr/bin/env python3
"""Sanity check for the fixed piece of CONTROL.md, independent of the asymptotic proof."""
from collections import defaultdict


def require(condition, message):
    if not condition:
        raise ValueError(message)


hub = 9
centers = {0, 3, 6}
edges = [(i, (i + 1) % 9) for i in range(9)] + [(hub, i) for i in range(9)]
graph = defaultdict(dict)
for x, y in edges:
    graph[x][y] = graph[y][x] = 1 if centers.intersection({x, y}) else 48
size = len(graph) + sum(graph[x][y] - 1 for x, y in edges)
require(size == 433, "subdivision size")


def length(path):
    return sum(graph[x][y] for x, y in zip(path, path[1:]))


def paths(path):
    yield path
    for vertex in graph[path[-1]]:
        if vertex not in path:
            yield from paths(path + (vertex,))


# Every expanded cycle projects to a simple cycle on the wheel because
# subdivision interiors have degree two. Start at the least vertex and
# retain one orientation. The same projection applies to hub-to-1 paths.
cycles = []
for first in sorted(graph):
    for path in paths((first,)):
        if (len(path) >= 3 and path[-1] in graph[first] and
                first == min(path) and path[1] < path[-1]):
            cycles.append(length(path + (first,)))
require(len(cycles) == 1 + 9 * 8, "rim or one of two arcs for each spoke pair")
require(all(c & (c - 1) for c in cycles), "power of two in the piece")
costs = {length(path) for path in paths((hub,)) if path[-1] == 1}
require({2, 48, 96}.issubset(costs), "two-copy choices")
require(2 + 96 == 48 + 48 + 2 and 4 + 2 * max(costs) <= 868, "top costs")
print(f"order {size}, {len(cycles)} cycles, no power of two")
print(f"hub-to-1 costs {sorted(costs)}")
