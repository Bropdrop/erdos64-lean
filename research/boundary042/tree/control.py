"""Width-three example with deficit two requiring length 32."""
from collections import Counter
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("checks require assertions")


def graph():
    adj = [set() for _ in range(3)]
    triangles = {frozenset(range(3))}
    for line in Path(__file__).with_name("control.txt").read_text().splitlines():
        v, a, b, c, mask = map(int, line.split())
        bag = (a, b, c)
        assert v == len(adj) and 0 <= mask < 8
        assert frozenset(bag) in triangles
        adj.append(set())
        for x, y in combinations(bag, 2):
            triangles.add(frozenset((v, x, y)))
        for i, u in enumerate(bag):
            if mask & (1 << i):
                assert u < v and u not in adj[v]
                adj[u].add(v)
                adj[v].add(u)
    return adj


adj = graph()
degrees = Counter(map(len, adj))
print("degrees", sorted(degrees.items()))
assert sum(max(0, 3-len(ns)) for ns in adj) == 2


def witness(limit, target):
    def visit(path):
        v = path[-1]
        if len(path) in target and path[0] in adj[v]:
            return path
        if len(path) < limit:
            for w in sorted(adj[v]):
                if w > path[0] and w not in path:
                    result = visit(path + [w])
                    if result is not None:
                        return result
        return None

    for start in range(len(adj)):
        result = visit([start])
        if result is not None:
            return result
    return None


assert witness(16, {4, 8, 16}) is None
cycle = witness(32, {32})
assert len(cycle) == len(set(cycle)) == 32
assert all(v in adj[cycle[i-1]] for i, v in enumerate(cycle))
print("no 4, 8 or 16")
print("32-cycle", *cycle)

# Complete to a cubic graph. The short-cycle and 3-connectivity tests
# below work on the completed graph.
assert len(adj) == 106
assert [i for i, ns in enumerate(adj) if len(ns) == 2] == [0, 24]
assert 24 not in adj[0]
adj[0].add(24)
adj[24].add(0)
assert all(len(ns)==3 for ns in adj)
assert witness(16, {4, 8, 16}) is None
for k in range(3):
    for deleted in combinations(range(len(adj)), k):
        unseen = set(range(len(adj))) - set(deleted)
        queue = [unseen.pop()]
        for v in queue:
            for u in adj[v]:
                if u in unseen:
                    unseen.remove(u)
                    queue.append(u)
        assert not unseen
print("completion cubic, 3-connected, no 4, 8 or 16")
