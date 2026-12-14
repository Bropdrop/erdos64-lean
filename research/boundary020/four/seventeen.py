"""Build the 17-link control and list every simple cycle directly in the host."""

from collections import Counter


def build():
    # Center 0--1--2--3--4--0, leaves at 0 and 2.
    rings = [(0, 1, 2, 3, 4), (0, 5, 6, 7, 8, 9), (2, 10, 11, 12, 13, 14)]
    adj = [set() for _ in range(15*5 + 17)]

    def edge(u, v):
        if u == v or v in adj[u]:
            raise ValueError((u, v))
        adj[u].add(v)
        adj[v].add(u)

    def pos(u, j):
        return 5*u + j - 1

    for u in range(15):
        for j in range(1, 6):
            edge(pos(u, j), pos(u, j % 5 + 1))
    h = 75
    for i, ring in enumerate(rings):
        def contacts(u):
            if u in {0, 2}:
                return (1, 4) if i == 0 else (2, 3)
            return (1, 2)
        for u, v in zip(ring, ring[1:] + ring[:1]):
            edge(pos(u, contacts(u)[1]), h)
            edge(h, pos(v, contacts(v)[0]))
            h += 1
    return adj


def check():
    adj = build()
    cycles = Counter()
    used = set()

    def extend(u):
        used.add(u)
        for v in adj[u]:
            if v == start and u > first:
                cycles[len(used)] += 1
            if v > start and v not in used:
                extend(v)
        used.remove(u)

    for start, neighbors in enumerate(adj):
        used.add(start)
        for first in neighbors:
            if first > start:
                extend(first)
        used.remove(start)
    degrees = Counter(map(len, adj))
    if degrees != {2: 58, 3: 34} or not cycles or any(m & (m-1) == 0 for m in cycles):
        raise ValueError((degrees, cycles))
    print("control vertices", len(adj), "degrees", sorted(degrees.items()))
    print("simple cycle counts by length", sorted(cycles.items()))


if __name__ == "__main__":
    check()
