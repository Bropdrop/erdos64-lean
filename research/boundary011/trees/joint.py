#!/usr/bin/env python3
"""Replay two local parent tests by enumerating every allowed parent map."""
from collections import defaultdict, deque
from itertools import product


def graph(shared):
    adj = defaultdict(set)

    def edge(a, b):
        if a == b or b in adj[a]:
            raise ValueError((a, b))
        adj[a].add(b)
        adj[b].add(a)

    def chain(a, b, n):
        last = a
        for i in range(1, n):
            u = f"{a}-{b}-{i}"
            edge(last, u)
            last = u
        edge(last, b)

    roots = set()
    for i, (d, e) in enumerate(((3, 4), (5, 2))):
        r, a, u, v = (c + str(i) for c in "rauv")
        z = "z" if shared else "z" + str(i)
        chain(r, r, 5)
        roots.update([r] + [f"{r}-{r}-{j}" for j in range(1, 5)])
        edge(r, a)
        chain(r, z, 2)
        chain(z, u, d - 2)
        chain(a, u, d - 1)
        chain(a, v, e - 1)
    edge("u0", "v1")
    edge("u1", "v0")
    return adj, roots


def cycles(adj, allowed):
    """Enumerate each simple cycle from its smallest vertex in both directions."""
    lengths = set()

    def visit(start, v, seen):
        for w in adj[v] & allowed:
            if w == start and len(seen) >= 3:
                lengths.add(len(seen))
            if w > start and w not in seen:
                visit(start, w, seen | {w})

    for v in allowed:
        visit(v, v, {v})
    return sorted(lengths)


def run(shared):
    adj, roots = graph(shared)
    depths = dict.fromkeys(roots, 0)
    pending = deque(roots)
    while pending:
        v = pending.popleft()
        for w in adj[v]:
            if w not in depths:
                depths[w] = depths[v] + 1
                pending.append(w)
    outside = set(adj) - roots
    vertices = sorted(outside)
    options = [sorted(w for w in adj[v] if depths[w] == depths[v] - 1)
               for v in vertices]
    joint = set()
    count = 0
    for values in product(*options):
        count += 1
        parents = dict(zip(vertices, values))

        def route(v):
            path = [v]
            while path[-1] not in roots:
                path.append(parents[path[-1]])
            return path

        distances = []
        for i in "01":
            x, y = route("u" + i), route("v" + i)
            if x[-1] != "r" + i or y[-1] != "r" + i:
                break
            distances.append(len(set(x) ^ set(y)))
        if len(distances) == 2:
            joint.add(tuple(distances))
    expected = {(5, 5), (5, 7), (7, 5)}
    if not shared:
        expected.add((7, 7))
    lengths = cycles(adj, set(adj))
    exterior = cycles(adj, outside)
    if joint != expected or any(n <= 5 for n in exterior):
        raise ValueError((shared, joint, exterior))
    if shared and lengths != [5, 6, 10, 12, 14]:
        raise ValueError(lengths)
    if not shared and 16 not in lengths:
        raise ValueError(lengths)
    print("shared", shared, "order", len(adj), "minimum degree", min(map(len, adj.values())),
          "parent maps", count, "distances", sorted(joint), "cycles", lengths,
          "exterior cycles", exterior)


if __name__ == "__main__":
    run(True)
    run(False)
