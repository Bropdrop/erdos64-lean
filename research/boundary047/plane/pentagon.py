"""Enumerate the three pentagons of PENTAGON.md and one exterior link."""

from collections import Counter
from itertools import product


def edge(u, v):
    return tuple(sorted((u, v)))


def cycles(edges):
    neighbors = {}
    for x, y in edges:
        neighbors.setdefault(x, set()).add(y)
        neighbors.setdefault(y, set()).add(x)

    def grow(path):
        for x in neighbors[path[-1]]:
            if x == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            if x > path[0] and x not in path:
                yield from grow(path + [x])

    for x in neighbors:
        yield from grow([x])


def eliminated(edges, triangles, marks):
    for path in cycles(edges):
        t = len(triangles.intersection(path))
        k = sum(edge(x, y) in marks
                for x, y in zip(path, path[1:] + path[:1]))
        if any(len(path) + t - k <= power <= len(path) + t
               for power in (4, 8, 16)):
            return True
    return False


def links(a, b, left, right, marks):
    for u, opposite in ((a, right), (b, left)):
        if any(u in pair for pair in marks):
            continue
        for v in opposite:
            if v not in (a, b):
                yield 'visited', {edge(u, v)}
    if not any(a in pair or b in pair for pair in marks):
        yield 'suppressed', {edge(a, b)}
        yield 'outside', {edge(a, 11), edge(11, b)}


def check():
    counts = Counter()
    for j in range(4, 8):
        shared = {edge(0, 4), edge(j, (j+4) % 11)}
        rim = {edge(i, (i+1) % 11) for i in range(11)}
        left = range(1, 4)
        right = range(j+1, j+4)
        middle = set(range(11)).difference(left, right, *shared)
        for a, c, b in product(left, middle, right):
            triangles = {a, c, b}
            options = [set()] + [{pair} for pair in rim
                                 if triangles.intersection(pair)]
            for marks in options:
                for name, extra in links(a, b, left, right, marks):
                    if not eliminated(rim | shared | extra, triangles,
                                      marks | extra):
                        raise ValueError((j, triangles, marks, extra))
                    counts[len(marks), name] += 1
    for key, count in sorted(counts.items()):
        print(*key, count)


if __name__ == "__main__":
    check()
