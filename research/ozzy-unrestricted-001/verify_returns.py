"""Test return pairs without enumerating cycle factors or using any certificate."""
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

BASES = Path(__file__).resolve().parents[1] / "boundary004" / "base_certificates.json"


def connected_sets(adj, limit):
    # Grow every connected set by one neighbour. Deleting a leaf of a
    # spanning tree shows that each target is reached in this process.
    layer = {frozenset({x}) for x in range(len(adj))}
    for size in range(1, limit + 1):
        yield from layer
        if size != limit:
            layer = {k | {y} for k in layer for y in set.union(*(adj[x] for x in k)) - k}


def lengths(adj, k, x):
    # All simple K-paths from x. Only lengths 0, 2 and 6 could close to
    # a dyadic return here. Also check directly for C4 and C8 in K.
    found = {x}
    stack = [(x,)]
    while stack:
        p = stack.pop()
        v = p[-1]
        if len(p) in (4, 8):
            assert x not in adj[v]
        if len(p) in (3, 7):
            found.add(v)
        if len(p) < 8:
            stack.extend(p + (w,) for w in (adj[v] & k) if w not in p)
    return found


def verify(base):
    adj = [set() for _ in range(24)]
    for a, b in base["edges"]:
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(row) == 3 for row in adj)
    stats = Counter()
    for k in connected_sets(adj, 9):
        stats["sets"] += 1
        edges = sorted((x, y) for x in k for y in adj[x] - k)
        m = len(edges)
        assert m >= 3
        seen = {x: lengths(adj, k, x) for x in k}
        pairs = []
        for (x, u), (y, v) in combinations(edges, 2):
            if y in seen[x]:
                # If u=v this would close a C4 or C8 in K plus just u.
                assert u != v
                pairs.append(frozenset(((x, u), (y, v))))
        if m >= 5:
            assert any(p.isdisjoint(q) for p, q in combinations(pairs, 2))
            stats["two_pairs"] += 1
        for r in range(3):
            if r + max(0, 3 - (m - r)) > 2:
                continue
            for removed in combinations(edges, r):
                assert any(p.isdisjoint(removed) for p in pairs), (k, removed)
                stats[r] += 1
    return stats


def four_edge_control():
    # K is an edge with two leaves at each end. Erase one leaf edge
    # on each side. The remaining route between outside vertices has
    # length three. The deficit after contraction is 2 + 1 = 3.
    adj = [{1, 2, 3}, {0, 4, 5}, {0}, {0}, {1}, {1}]
    assert 1 not in lengths(adj, frozenset({0, 1}), 0)
    assert 2 + max(0, 3 - (4 - 2)) == 3


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    four_edge_control()
    total = Counter()
    for base in json.loads(BASES.read_text())["bases"]:
        stats = verify(base)
        print(base["index"], stats)
        total.update(stats)
    assert total == {"sets": 37771, "two_pairs": 37408, 0: 37771, 1: 350347, 2: 1497757}
    print("total", total)
