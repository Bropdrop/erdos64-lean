"""Exhaust the cyclic placements and edge flips of four intersecting faces."""

from collections import Counter
from itertools import combinations, product

FACES = range(4)
EDGES = list(combinations(FACES, 2))
ORDERS = [[j for j, e in enumerate(EDGES) if f in e] for f in FACES]
GAPS = [(a, b, 5 - a - b) for a in range(1, 4) for b in range(1, 5 - a)]
# Negative tag denotes a unit common edge. Other tags index 12 arcs.
COMMON = -1


def core(flips):
    graph = [[] for _ in range(12)]

    def insert(u, v, tag):
        if u == v or any(w == v for w, _ in graph[u]):
            raise ValueError("nonsimple core")
        graph[u].append((v, tag))
        graph[v].append((u, tag))

    def end(f, j, side):
        swap = (flips >> j) & 1 if EDGES[j][1] == f else 0
        return 2 * j + (side ^ swap)

    for j in range(6):
        insert(2 * j, 2 * j + 1, COMMON)
    for f, order in enumerate(ORDERS):
        for k, j in enumerate(order):
            nxt = order[(k + 1) % 3]
            insert(end(f, j, 1), end(f, nxt, 0), 3 * f + k)
    if any(len(row) != 3 for row in graph):
        raise ValueError("noncubic core")
    return graph


def cycles(graph):
    # Start at the least vertex and close in only one orientation.
    def extend(path, tags):
        for v, tag in graph[path[-1]]:
            if v == path[0] and len(path) > 2 and path[1] < path[-1]:
                yield path, tags + (tag,)
            elif v > path[0] and v not in path:
                yield from extend(path + (v,), tags + (tag,))

    for v in range(len(graph)):
        yield from extend((v,), ())


def verify_witness(graph, path, tags, lengths, total):
    if len(set(path)) != len(path) or len(tags) != len(path):
        raise ValueError("repeated core vertex or wrong length")
    size = 0
    for u, v, tag in zip(path, path[1:] + path[:1], tags):
        if (v, tag) not in graph[u]:
            raise ValueError("failed adjacency or closure")
        size += 1 if tag == COMMON else lengths[tag]
    if size != total or size not in (4, 8, 16):
        raise ValueError("wrong expansion length")


def main():
    counts = Counter()
    for flips in range(64):
        graph = core(flips)
        options = [(path, tags, tuple(t for t in tags if t != COMMON))
                   for path, tags in cycles(graph)]
        for gaps in product(GAPS, repeat=4):
            lengths = tuple(2 * d - 1 for triple in gaps for d in triple)
            for path, tags, used in options:
                total = len(path) + sum(lengths[t] - 1 for t in used)
                if total in (4, 8, 16):
                    verify_witness(graph, path, tags, lengths, total)
                    counts[total] += 1
                    break
            else:
                raise ValueError((flips, gaps))
    if sum(counts.values()) != 82944:
        raise ValueError("incomplete inventory")
    print("four pairwise intersecting faces", sum(counts.values()),
          "first witnesses", sorted(counts.items()))


if __name__ == "__main__":
    main()
