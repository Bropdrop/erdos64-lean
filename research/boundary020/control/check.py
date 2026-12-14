"""Exact cycle lengths for the two rings of paired pentagons."""

from collections import Counter


def check(condition, item):
    if not condition:
        raise ValueError(item)


def pair(private):
    # A is 0..4, B is 5..9, the remaining vertices are hubs.
    graph = [set() for _ in range(10)]

    def edge(u, v):
        check(u != v and v not in graph[u], (u, v))
        graph[u].add(v)
        graph[v].add(u)

    for base in (0, 5):
        for x in range(5):
            edge(base + x, base + (x + 1) % 5)
    for u, v in [(2, 8), (3, 7)] + ([(0, 1), (5, 6)] if private else []):
        z = len(graph)
        graph.append(set())
        edge(u, z)
        edge(v, z)
    return graph


def local_lengths(graph):
    cycles, paths = set(), set()

    def visit(start, v, seen):
        if start == 4 and v == 9:
            paths.add(len(seen) - 1)
        for w in graph[v]:
            if w == start and len(seen) >= 3:
                cycles.add(len(seen))
            elif w not in seen:
                visit(start, w, seen | {w})

    for start in range(len(graph)):
        visit(start, start, {start})
    return cycles, paths


def verify(private, copies):
    local = pair(private)
    size = len(local)
    graph = [{u + size*i for u in neighbors}
             for i in range(copies) for neighbors in local]
    for i in range(copies):
        u, v = 9 + i*size, 4 + ((i+1) % copies)*size
        z = len(graph)
        graph.append({u, v})
        graph[u].add(z)
        graph[v].add(z)
    positions = {i*size + j for i in range(copies) for j in range(10)}
    for v, neighbors in enumerate(graph):
        check(v not in neighbors and all(v in graph[w] for w in neighbors), v)
        if v in positions:
            missing = not private and v % size in (0, 1, 5, 6)
            check(len(neighbors & positions) == 2, v)
            check(len(neighbors - positions) == int(not missing), v)
        else:
            check(neighbors <= positions and len(neighbors) == 2, v)

    cycles, paths = local_lengths(local)
    costs = {n + 2 for n in paths}
    check(costs == (set(range(7, 14)) if private else {7, 8, 10, 11}), costs)
    check(cycles == ({3, 5, 6, 9, 10, 12, 13, 14} if private else {5, 6, 9, 12}), cycles)
    crossing = {0}
    for _ in range(copies):
        crossing = {a + b for a in crossing for b in costs}
    possible = cycles | crossing
    check(max(possible) <= len(graph), possible)
    for i in range(2, len(graph).bit_length()):
        check(2**i not in possible, i)
    print("private", private, "pairs", copies, "vertices", len(graph),
          "degree counts", sorted(Counter(map(len, graph)).items()))
    print("local cycles", sorted(cycles), "pair costs", sorted(costs),
          "crossing min/max", min(crossing), max(crossing))


if __name__ == "__main__":
    verify(True, 19)
    verify(False, 5)
