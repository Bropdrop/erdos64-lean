#!/usr/bin/env python3
"""Cross-check the graph controls by enumerating cycle spaces after contraction.

Reuse only the two input graphs and the specified four-edge pool. Compute
directly with quotient edges, without gap rows or path enumeration.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import runpy

PACKET = Path(__file__).resolve().parents[2] / "research/boundary008"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def subsets(pool):
    for size in range(len(pool) + 1):
        yield from combinations(pool, size)


def endpoints(edges):
    return {x for e in edges for x in e}


def count_cycles(graph, pairs):
    require(len(endpoints(pairs)) == 2 * len(pairs), "overlapping pairs")
    image = {v: v for v in graph}
    for a, b in pairs:
        require(b in graph[a] and graph[a].isdisjoint(graph[b]), "inadmissible edge")
        image[b] = a
    edges = {tuple(sorted((image[v], image[w]))) for v in graph for w in graph[v]
             if image[v] != image[w]}
    adj = {v: [] for v in image.values()}
    for x, y in sorted(edges):
        adj[x].append(y)
        adj[y].append(x)

    # Strip a spanning tree from the set of freely chosen edges.
    order = [next(iter(adj))]
    parent = {order[0]: None}
    for x in order:
        for y in adj[x]:
            if y not in parent:
                order.append(y)
                parent[y] = x
                edges.remove(tuple(sorted((x, y))))
    require(len(order) == len(adj), "disconnected quotient")
    cycles = powers = 0
    for free in subsets(sorted(edges)):
        # For each subset of non-tree edges there is a unique completion
        # to even degrees. At a vertex other than the root the last edge
        # to decide is the one to its parent. Root parity follows by sum.
        take = list(free)
        count = Counter(x for e in take for x in e)
        for v in reversed(order[1:]):
            if count[v] % 2:
                take.append((v, parent[v]))
                count.update([v, parent[v]])
        if not take or any(n != 2 for n in count.values()):
            continue
        # A nonempty connected 2-regular simple graph is a simple cycle.
        seen = set(take[0])
        while True:
            old = len(seen)
            for x, y in take:
                if x in seen or y in seen:
                    seen.update([x, y])
            if old == len(seen):
                break
        if len(seen) != len(count):
            continue
        cycles += 1
        length = len(take)
        if length >= 4 and length & (length - 1) == 0:
            powers += 1
    return cycles, powers


def main():
    graph, pool = runpy.run_path(str(PACKET / "capture_example/verify.py"))["graph"]()
    require(len(graph) == 53 and len(pool) == 4, "first input")
    require(count_cycles(graph, []) == (79, 0), "53-vertex cycle space")
    holes = [s for s in subsets(range(4))
             if s and count_cycles(graph, [pool[i] for i in s])[1] == 0]
    require(holes == [(0, 1, 2)], "unexpected quotient without a dyadic cycle")
    print("53 vertices, all 15 nonempty choices, unique escape", holes[0])

    graph = runpy.run_path(str(PACKET / "controls/verify.py"))["G"]
    require(len(graph) == 15 and count_cycles(graph, [])[1] == 0, "second input")
    allowed = [(u, v) for u in graph for v in graph[u]
               if u < v and graph[u].isdisjoint(graph[v])]
    matchings = [s for s in subsets(allowed) if s and len(endpoints(s)) == 2 * len(s)]
    require(len(matchings) == 215, "matching count")
    for selection in matchings:
        require(count_cycles(graph, selection)[1] > 0, selection)
    print("15 vertices, all 215 admissible nonempty matchings have dyadic quotient cycles")


if __name__ == "__main__":
    main()
