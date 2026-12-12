#!/usr/bin/env python3
"""Independent checker for the 34-vertex example. No generator imports."""

import json
from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parent
V = set(range(34))
CHORDS = [(0, 23), (1, 27), (2, 25), (3, 18), (4, 32), (5, 10), (6, 12),
          (7, 30), (8, 21), (9, 14), (11, 31), (13, 26), (15, 19), (16, 22),
          (17, 33), (20, 29), (24, 28)]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def pair(u, v):
    return (min(u, v), max(u, v))


def graph():
    edges = sorted(set(CHORDS) | {pair(i, (i + 1) % 34) for i in V})
    adj = [set() for _ in V]
    for u, v in edges:
        require(0 <= u < v < 34, "bad edge")
        adj[u].add(v)
        adj[v].add(u)
    require(all(len(s) == 3 for s in adj), "not cubic")
    require([sorted(s) for s in adj] == json.loads((ROOT / "g34.json").read_text()),
            "graph mismatch")
    return edges, adj


def cyclic_edges(c):
    return {pair(c[i - 1], c[i]) for i in range(len(c))}


def check_cycles(edges, adj):
    c16 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 14, 13, 26, 25, 24, 23]
    require(len(set(c16)) == 16 and cyclic_edges(c16) <= set(edges), "bad C16")
    centers = set()
    cut = set()

    def visit(path):
        if path[-1] in adj[path[0]]:
            length = len(path)
            require(length not in (3, 4, 8), "short cycle")
            if length == 5 and not cut:
                cut.update(e for e in edges if len(set(e) & set(path)) == 1)
            if length in (6, 10):
                centers.update(v for v in path if len(adj[v] & set(path)) == 2)
        if len(path) < 10:
            for v in adj[path[-1]] - set(path):
                visit(path + [v])

    for v in V:
        visit([v])
    require(centers == V, "missing neighborhood witness")
    require(len(cut) == 5 and len(set().union(*cut)) == 10, "missing matching cut")


def check_nodes(edges):
    nodes = {}
    for line in (ROOT / "matching.txt").read_text().splitlines():
        bit_string, *vertices = line.split()
        bits = int(bit_string, 16)
        require(0 < bits < 2**len(edges), "bad edge index")
        marked = frozenset(e for i, e in enumerate(edges) if bits >> i & 1)
        require(marked not in nodes, "duplicate row")
        nodes[marked] = list(map(int, vertices))

    seen = set()

    def visit(marked):
        if marked in seen:
            return
        require(marked in nodes, "missing child")
        seen.add(marked)
        ends = set().union(*marked)
        require(len(ends) == 2 * len(marked), "not a matching")
        cycle = nodes[marked]
        support = set(cycle)
        require(len(cycle) == len(support) and support <= V, "repetition or bad vertex")
        on = cyclic_edges(cycle)
        require(on <= set(edges), "nonedge")
        used = len(on & marked)
        require(used > 0 and len(cycle) - used in (4, 8) and used < len(cycle) - used,
                "bad gap")
        require(all(e in on or not set(e) <= support for e in marked), "marked chord")
        for edge in combinations(sorted(support - ends), 2):
            if edge in edges:
                visit(marked | {edge})

    for edge in edges:
        visit(frozenset([edge]))
    require(seen == nodes.keys(), "unreachable row")
    return len(seen)


if __name__ == "__main__":
    edges, adj = graph()
    check_cycles(edges, adj)
    count = check_nodes(edges)
    print(f"Cubic Hamiltonian graph, girth 5, no C8, explicit C16, matching cut, "
          f"all neighborhood witnesses and {count} matching nodes verified.")
