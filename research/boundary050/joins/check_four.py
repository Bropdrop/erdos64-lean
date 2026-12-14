"""Exhaust the simple cycles of the explicit 40-site control, without contraction."""

from collections import Counter


def control():
    adj = [set() for _ in range(40)]
    rings = [list(range(12)), list(range(12, 24))]
    rings.extend(list(range(i, i + 4)) for i in range(24, 40, 4))

    def link(u, v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)

    for ring in rings:
        for u, v in zip(ring, ring[1:] + ring[:1]):
            link(u, v)
    first = "01BBBB23PPPP"
    second = "02CCCC13DDDD"
    for number in "0123":
        link(first.index(number), 12 + second.index(number))
    for name, ring in zip("BPCD", rings[2:]):
        start = (first + second).index(name)
        for j, u in enumerate(ring):
            link(start + j, u)
    assert all(len(row) == 3 for row in adj)
    return adj, rings


def check():
    adj, rings = control()
    group = {x: i for i, ring in enumerate(rings) for x in ring}
    assert len(group) == len(adj) == 40
    visits = Counter()
    lengths = Counter()
    for root in range(len(adj)):
        path = [root]
        used = {root}

        def extend():
            for v in adj[path[-1]]:
                if v == root and len(path) >= 3 and path[1] < path[-1]:
                    hits = {group[u] for u in path}
                    visits[len(hits)] += 1
                    lengths[len(path)] += 1
                    assert len(hits) < 6, path
                if v > root and v not in used:
                    used.add(v)
                    path.append(v)
                    extend()
                    path.pop()
                    used.remove(v)

        extend()
    assert lengths[4] > 0 and max(visits) == 5
    print("40 vertices, 60 edges, six rings")
    print("simple cycles", sum(visits.values()))
    print("counts meeting 1 through 6 rings", *(visits[i] for i in range(1, 7)))
    print("squares", lengths[4])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without optimization")
    check()
