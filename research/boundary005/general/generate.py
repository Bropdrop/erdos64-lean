#!/usr/bin/env python3
"""Generate independently checkable insertion certificates, resuming per level."""
import argparse
from collections import defaultdict
import gzip
from itertools import combinations
import json
from pathlib import Path


def path(graph, a, b):
    """Find a 2-, 6- or 14-edge simple path, returning its vertex sequence."""
    common = graph[a] & graph[b]
    if common:
        return [a, min(common), b]

    def dfs(p, length):
        if len(p) == length:
            if b in graph[p[-1]]:
                return p + [b]
            return
        for v in sorted(graph[p[-1]]):
            if v != b and v not in p:
                result = dfs(p + [v], length)
                if result:
                    return result

    for size in [6, 14]:
        if size < len(graph):
            result = dfs([a], size)
            if result:
                return result


def partition(graph):
    # A small fingerprint to avoid most unnecessary isomorphism tests.
    colors = list(map(len, graph))
    colors = [(colors[i], tuple(sorted(colors[j] for j in adj)))
              for i, adj in enumerate(graph)]
    return colors


def mapping(g, h, colors, target):
    options = [[u for u, c in enumerate(target) if c == t] for t in colors]
    order = sorted(range(len(g)), key=lambda v: len(options[v]))
    p = [-1] * len(g)

    def assign(i):
        if i == len(order):
            return p
        v = order[i]
        for u in options[v]:
            if u in p or any(p[w] >= 0 and p[w] not in h[u] for w in g[v]):
                continue
            p[v] = u
            if assign(i + 1):
                return p
            p[v] = -1

    return assign(0)


def advance(previous, size, budget):
    graphs, decisions = [], []
    buckets = defaultdict(list)
    old_n = size - 1
    for graph in previous:
        deficit = 2 * old_n - sum(map(len, graph)) // 2
        cost = (deficit
                + sum(max(0, len(ns) - 4) for ns in graph))
        for d in range(3):
            if deficit + 2 - d > budget - budget % 2:
                continue
            for ns in combinations(range(old_n), d):
                if cost + 2 - d + sum(len(graph[i]) >= 4 for i in ns) > budget:
                    continue
                if d == 2:
                    witness = path(graph, *ns)
                    if witness:
                        decisions.append([-1, *witness, old_n])
                        continue
                candidate = graph.copy()
                for i in ns:
                    candidate[i] = graph[i] | {old_n}
                candidate.append(set(ns))
                colors = partition(candidate)
                group = buckets[tuple(sorted(colors))]
                for idx, target in group:
                    perm = mapping(candidate, graphs[idx], colors, target)
                    if perm:
                        break
                else:
                    idx = len(graphs)
                    graphs.append(candidate)
                    group.append((idx, colors))
                    perm = list(range(size))
                decisions.append([idx, *perm])
    return graphs, decisions


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("budget", type=int)
    ap.add_argument("directory", type=Path)
    args = ap.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    previous, size = [[]], 0
    while previous:
        size += 1
        dest = args.directory / f"b{args.budget}-{size:02}.json.gz"
        if dest.exists():
            _, _, reps, decisions = json.loads(gzip.decompress(dest.read_bytes()))
            previous = [[set(adj) for adj in g] for g in reps]
        else:
            previous, decisions = advance(previous, size, args.budget)
            reps = [[sorted(adj) for adj in g] for g in previous]
            body = json.dumps([args.budget, size, reps, decisions], separators=(",", ":"))
            temp = dest.with_suffix(".tmp")
            temp.write_bytes(gzip.compress(body.encode(), mtime=0))
            temp.replace(dest)
        print(size, len(previous), len(decisions), flush=True)


if __name__ == "__main__":
    main()
