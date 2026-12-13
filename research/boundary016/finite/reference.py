#!/usr/bin/env python3
"""Independent one-terminal search through order 14 with no high or twin tests.

A least-order, then least-size failure has two nonadjacent degree-two
vertices and every other degree at least three. Root at just one of
the two, naming its neighbors 1 and 2. Each step chooses one vertex
still needing edges, then adds one edge. A vertex reaching degree two
can instead be declared the second terminal when it is chosen, except
at a neighbor of the root. Every nonterminal, including one already
of high degree, remains a possible target. One fresh label suffices,
since unseen vertices have no assigned names.

Along an embedding in a hypothetical minimum, declare its second
terminal when necessary and otherwise use any as yet missing incident
edge of the minimum. Stop at a candidate as soon as all lower bounds
hold. It could be a proper subgraph of the minimum, which is harmless
for this exclusion. Any cycle of length 4 or 8 is detected at its last
edge by enumeration of paths with distinct vertices. No larger power
of two can fit. Each step adds an edge or declares the unique second
terminal, so the tree is finite.
"""

from collections import Counter


CAP = 14


def forbidden(adj, v):
    bad = set()

    def visit(path):
        if len(path) in (4, 8):
            bad.add(path[-1])
        if len(path) < 8:
            for u in adj[path[-1]]:
                if u not in path:
                    visit(path + (u,))

    visit((v,))
    return bad


def main():
    adj = [{1, 2}, {0}, {0}]
    counts = Counter()

    def search(other):
        n = len(adj)
        counts[n] += 1
        v = next((i for i in range(1, n) if i != other and len(adj[i]) < 3), None)
        if v is None:
            raise ValueError(("unexcluded candidate", other, adj))

        if other is None and len(adj[v]) == 2 and v not in adj[0]:
            search(v)

        banned = forbidden(adj, v)
        for u in range(1, n):
            if u == v or u == other or u in adj[v] or u in banned:
                continue
            adj[u].add(v)
            adj[v].add(u)
            search(other)
            adj[v].remove(u)
            adj[u].remove(v)

        if n < CAP:
            adj.append({v})
            adj[v].add(n)
            search(other)
            adj[v].remove(n)
            adj.pop()

    search(None)
    print("cap", CAP, "nodes", sum(counts.values()), "by order", sorted(counts.items()))


if __name__ == "__main__":
    main()
