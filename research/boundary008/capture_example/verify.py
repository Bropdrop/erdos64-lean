#!/usr/bin/env python3
"""Exhaust the simple cycles and all subsets of a fixed four-edge pool."""

from collections import Counter
from itertools import combinations


def require(condition, message):
    if not condition:
        raise ValueError(message)


def edge(x, y):
    return (x, y) if x < y else (y, x)


def graph():
    adj = {x + i: set() for x in "ABuv" for i in "012"}
    pool = []

    def path(u, v, length):
        nodes = [u] + [f"{u}{v}.{i}" for i in range(1, length)] + [v]
        for x, y in zip(nodes, nodes[1:]):
            require(x != y and y not in adj.get(x, set()), "not simple")
            adj.setdefault(x, set()).add(y)
            adj.setdefault(y, set()).add(x)
        return nodes

    for i in range(3):
        s, t = str(i), str((i + 1) % 3)
        path("A" + s, "A" + t, (1, 2, 7)[i])
        bottom = path("B" + s, "B" + t, (2, 4, 8)[i])
        path("A" + s, "u" + s, (2, 1, 1)[i])
        path("B" + s, "v" + s, (3, 1, 2)[i])
        path("u" + s, "v" + s, (9, 6, 5)[i])
        pool.append(edge(*path("u" + s, "v" + s, 1)))
    extra = path(bottom[1], bottom[3], 3)
    pool.append(edge(extra[1], extra[2]))
    return adj, pool


def cycles(adj):
    def visit(p):
        if len(p) >= 3 and p[-1] in adj[p[0]] and p[1] < p[-1]:
            yield p
        for x in sorted(adj[p[-1]]):
            if x > p[0] and x not in p:
                yield from visit(p + [x])

    for x in sorted(adj):
        yield from visit([x])


def check():
    adj, pool = graph()
    require(Counter(map(len, adj.values())) == {2: 39, 3: 14}, "degree sequence")
    print("matching",pool)
    for deleted in adj:
        s = {next(x for x in adj if x != deleted)}
        while True:
            new = set.union(*(adj[x] for x in s)) - s - {deleted}
            if not new:
                break
            s.update(new)
        require(len(s) == len(adj) - 1, "cut vertex")
    require(len(set().union(*pool)) == 8, "not a matching")
    require(all(not (adj[x] & adj[y]) for x, y in pool), "triangle")
    rows = []
    lengths = Counter()
    for p in cycles(adj):
        n = len(p)
        lengths[n] += 1
        gap = n - 2**(n.bit_length() - 1)
        require(gap > 0 and n >= 5, "dyadic or small")
        edges = {edge(x, y) for x, y in zip(p, p[1:] + p[:1])}
        on = frozenset(i for i, e in enumerate(pool) if e in edges)
        both = frozenset(i for i, e in enumerate(pool) if set(e) <= set(p))
        if gap <= len(on):
            rows.append((n, gap, on, both - on))
    require(sum(lengths.values()) == 79, "cycle count")
    signatures = [(n, g, sorted(on), sorted(off)) for n, g, on, off in rows]
    require(sorted(signatures) == [(5, 1, [3], []), (17, 1, [0], [1]),
                                   (17, 1, [1], [2]), (33, 1, [2], [0]),
                                   (34, 2, [2, 3], [0])], "row signatures")
    print("79 cycles, possible witness rows", sorted(signatures))
    samples = [(0,), (0, 1), (1, 2, 3), (0, 1, 2, 3)]
    incidence = Counter()
    I = set(range(4))
    for k in range(1, 5):
        for selection in combinations(range(4), k):
            s = frozenset(selection)
            active = [r for r in rows if len(r[2] & s) == r[1] and not s & r[3]]
            captured = set().union(*(on | off for _, _, on, off in active))
            incidence[k] += len(active)
            if selection == samples[k-1]:
                require(any(g == 1 and on == {k-1} for _, g, on, _ in active),
                        "layer representative")
            require(captured != I, "joint capture")
            require(bool(active) == (s != {0, 1, 2}), "coverage")
    require(incidence == {1: 4, 2: 10, 3: 7, 4: 1}, "layer incidences")
    print("14 of 15 selections covered, all four unit rows realized on distinct layers.")
    print("No joint capture. Unique nonempty escape is {0, 1, 2}.")


if __name__ == "__main__":
    check()
