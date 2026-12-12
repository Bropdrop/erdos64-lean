#!/usr/bin/env python3
"""Independently replay the finite refinement using only Python's standard library."""
from collections import Counter
import gzip
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "certificate"
BUDGET = 9


def require(condition):
    if not condition:
        raise ValueError("invalid insertion certificate")


def read_rep(n, adj):
    require(len(adj) == n)
    edges = set()
    for i, ns in enumerate(adj):
        for j in ns:
            require(type(j) is int and 0 <= j < n and i != j and i in adj[j])
            edges.add(tuple(sorted((i, j))))
    return edges


def bounds(n, edges):
    d = Counter(i for e in edges for i in e)
    ext = sum(max(0, v - 4) for v in d.values())
    deficit = 2 * n - len(edges)
    return deficit + ext, deficit


def check_pairs(n, graphs):
    with gzip.open(ROOT / f"pairs-{n}.json.gz") as stream:
        records = json.load(stream)
    require(len(graphs) == len(records))
    totals = Counter()
    for g, proofs in zip(graphs, records):
        require(bounds(n, g)[1] == 8)
        degree = Counter(i for e in g for i in e)
        forbidden = set()
        for a, b, path in proofs:
            require(len(path) in (3, 7) and len(path) == len(set(path)))
            require(path[0] in a and path[-1] in b)
            a, b = tuple(a), tuple(b)
            for i, j in zip(path, path[1:]):
                e = tuple(sorted((i, j)))
                require(e in g and e != a and e != b)
            forbidden.update(((a, b), (b, a)))
            totals["paths"] += 1

        for special in range(-1, n):
            extra = [4 + (special == i) - degree[i] for i in range(n)]
            if min(extra) < 0:
                continue
            singles = [(i,) for i, count in enumerate(extra) for _ in range(count)]
            low = list(g) + singles
            options = Counter()
            centered = Counter()
            for i, j in combinations(range(len(low)), 2):
                a, b = low[i], low[j]
                if set(a) & set(b) or (a, b) in forbidden:
                    continue
                options[i] += 1
                options[j] += 1
                if len(a) == len(b) == 2:
                    centered.update(a + b)
            bound = sum(min(options[i], 3-len(a)) for i, a in enumerate(low))
            if bound < 2 * len(singles):
                totals["capacity"] += 1
            else:
                forced = Counter(a[0] for i, a in enumerate(low)
                                 if len(a) == 1 and options[i] == 0)
                require(any(centered[c] < count for c, count in forced.items()))
                totals["isolated"] += 1
    print("pair test", n, dict(totals))


def replay():
    graphs = [set()]
    counts = Counter()
    n = 0
    print("order reps min_budget min_deficit cycle_rejections extensions")
    while graphs:
        n += 1
        source = ROOT / f"b{BUDGET}-{n:02}.json.gz"
        with gzip.open(source) as stream:
            budget, size, reps, rows = json.load(stream)
        require((budget, size) == (BUDGET, n))
        new = [read_rep(n, g) for g in reps]
        reached = set()
        rejected = 0
        evidence = iter(rows)
        for old in graphs:
            for d in range(3):
                for ns in combinations(range(n - 1), d):
                    edges = old | {(u, n - 1) for u in ns}
                    cost, deficit = bounds(n, edges)
                    if cost > BUDGET or deficit > BUDGET - BUDGET % 2:
                        continue
                    row = next(evidence)
                    require(all(type(x) is int for x in row))
                    idx, witness = row[0], row[1:]
                    if idx == -1:
                        k = len(witness)
                        require(k in (4, 8, 16) and len(set(witness)) == k)
                        for t in range(k):
                            require(tuple(sorted((witness[t-1], witness[t]))) in edges)
                        counts[k] += 1
                        rejected += 1
                    else:
                        require(0 <= idx < len(new))
                        require(sorted(witness) == list(range(n)))
                        image = {tuple(sorted((witness[i], witness[j]))) for i, j in edges}
                        require(image == new[idx])
                        reached.add(idx)
        require(list(evidence) == [] and reached == set(range(len(new))))
        graphs = new
        costs = [bounds(n, g) for g in new]
        lowest = [min((a[i] for a in costs), default="-") for i in range(2)]
        print(n, len(new), *lowest, rejected, len(rows)-rejected)
        if n >= 11:
            require(all(deficit >= 7 for _, deficit in costs))
        if n in (14, 15):
            check_pairs(n, graphs)
        counts["extensions"] += len(rows)-rejected

    require(n == 16)
    require(len(list(ROOT.glob("*.json.gz"))) == n + 2)
    print("PASS", dict(counts))


if __name__ == "__main__":
    replay()
