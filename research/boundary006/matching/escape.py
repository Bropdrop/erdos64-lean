#!/usr/bin/env python3
"""Verify one simultaneous escape and a lower bound on its matching cut size."""

from itertools import combinations
from verify import check_cycles, check_nodes, graph, pair, require, cyclic_edges


def cycles(adj):
    """List each undirected simple cycle once by minimum start and direction."""
    def extend(path):
        if len(path) >= 3 and path[0] in adj[path[-1]] and path[1] < path[-1]:
            yield tuple(path)
        for w in sorted(adj[path[-1]]):
            if w > path[0] and w not in path:
                yield from extend(path + [w])
    for v in range(len(adj)):
        yield from extend([v])


def matching(marked):
    return len({x for e in marked for x in e}) == 2*len(marked)


def cut(adj, marked):
    """Try to recover a binary labeling of the connected core."""
    side = {0: 0}
    todo = [0]
    while todo:
        a = todo.pop()
        for b in adj[a]:
            bit = side[a] ^ int(pair(a, b) in marked)
            if b not in side:
                side[b] = bit
                todo.append(b)
            elif side[b] != bit:
                return False
    require(len(side) == len(adj), 'disconnected')
    return True


def witness(c, marked):
    edges = cyclic_edges(c)
    power = 1 << (len(c).bit_length() - 1)
    gap = len(c) - power
    return (power >= 4 and 0 < gap == len(marked & edges)
            and not any(a in c and b in c for a, b in marked - edges))


def main():
    # Verify every nonempty matching in each identical attached block.
    edges, adj = graph()
    check_cycles(edges, adj)
    require(check_nodes(edges) == 2891, "wrong block certificate")

    core = cyclic_edges(list(range(18))) | {(0, 18), (3, 18), (9, 19), (12, 19)}
    links = [set() for _ in range(20)]
    for u, v in core:
        links[u].add(v)
        links[v].add(u)
    lengths = list(cycles(links))
    require(sorted(map(len, lengths)) == [5, 5, 16, 17, 17, 18], "wrong cycles")
    full = set(core)
    n = 20
    for x in range(20):
        if len(links[x]) == 2:
            image = [x] + list(range(n, n+33))
            n += 33
            full.update(pair(image[a], image[b]) for a, b in edges)
    degrees = [0]*n
    for a, b in full:
        require(0 <= a < b < n, "bad endpoints")
        degrees[a] += 1
        degrees[b] += 1
    require(n == 548 and min(degrees) == 3 and max(degrees) == 5, "wrong degrees")
    # Each smaller matching cut avoiding all attached blocks lives entirely in the core.
    checked = {1: 0, 2: 0, 3: 0}
    for k in checked:
        for comb in combinations(sorted(core), k):
            M = set(comb)
            if not matching(M) or (k > 1 and not cut(links, M)):
                continue
            require(any(witness(c, M) for c in lengths), "unexpected small escape")
            checked[k] += 1

    A, B = {(0, 1), (2, 3)}, {(9, 10), (11, 12)}
    for M in [A, B]:
        require(cut(links, M) and any(witness(c, M) for c in lengths), "unblocked cut")
    M = A | B
    require(matching(M) and M <= core and cut(links, M), "wrong union")
    require(not any(witness(c, M) for c in lengths), "blocked union")
    print("548 vertices, degrees 3 and 5. Checked core singletons and smaller cuts:", checked)
    print("One escaping cut:", sorted(M))
    print("Core (length, selected count) pairs:",
          sorted((len(c), len(cyclic_edges(c) & M)) for c in lengths))


if __name__ == "__main__":
    main()
