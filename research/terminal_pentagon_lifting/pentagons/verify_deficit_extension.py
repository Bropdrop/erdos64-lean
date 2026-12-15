#!/usr/bin/env python3
"""Independent exhaustive small-graph check of the deficit extension.

No imports from the cluster verifier or repository checkers. Standard library.
Graphs are labeled; disconnected graphs and isolated vertices are included.
"""
from __future__ import annotations

import json
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path


def graphs(n):
    adj = [set() for _ in range(n)]

    def rows(v):
        if v == n:
            yield tuple(frozenset(a) for a in adj)
            return
        candidates = [j for j in range(v + 1, n)
                      if len(adj[j]) < 3 and not adj[v] & adj[j]]
        for k in range(min(3 - len(adj[v]), len(candidates)) + 1):
            for chosen in combinations(candidates, k):
                for w in chosen:
                    adj[v].add(w)
                    adj[w].add(v)
                yield from rows(v + 1)
                for w in chosen:
                    adj[v].remove(w)
                    adj[w].remove(v)

    yield from rows(0)


def matching_number(adj):
    masks = [sum(1 << w for w in neighbors) for neighbors in adj]

    @lru_cache(None)
    def optimum(mask):
        if not mask:
            return 0
        bit = mask & -mask
        v = bit.bit_length() - 1
        rest = mask ^ bit
        best = optimum(rest)
        choices = masks[v] & rest
        while choices:
            partner = choices & -choices
            choices ^= partner
            best = max(best, 1 + optimum(rest ^ partner))
        return best

    return optimum((1 << len(adj)) - 1)


def pentagons(adj):
    found = []
    for start in range(len(adj)):
        def visit(path, used):
            if len(path) == 5:
                if start in adj[path[-1]] and path[1] < path[-1]:
                    found.append(tuple(path))
                return
            for w in adj[path[-1]]:
                if w > start and w not in used:
                    visit(path + [w], used | {w})
        visit([start], {start})
    return found


def deficit_test(adj, degree_counts):
    n = len(adj)
    cs = pentagons(adj)
    remaining = set(range(len(cs)))
    clusters = []
    while remaining:
        first = remaining.pop()
        group = {first}
        vertices = set(cs[first])
        changed = True
        while changed:
            changed = False
            for i in list(remaining):
                if vertices & set(cs[i]):
                    remaining.remove(i)
                    group.add(i)
                    vertices.update(cs[i])
                    changed = True
        clusters.append((group, vertices))
    assert all(len(group) in (1, 2) for group, _ in clusters)
    a = sum(len(group) == 1 for group, _ in clusters)
    b = sum(len(group) == 2 for group, _ in clusters)
    covered = set().union(*(vertices for _, vertices in clusters))
    pentagon_edges = set()
    for c in cs:
        for i in range(5):
            pentagon_edges.add(tuple(sorted((c[i], c[(i + 1) % 5]))))
    fedges = {(v, w) for v, neighbors in enumerate(adj) for w in neighbors
              if v < w and (v, w) not in pentagon_edges}
    fadj = [set() for _ in adj]
    for v, w in fedges:
        fadj[v].add(w)
        fadj[w].add(v)
    fd = Counter(map(len, fadj))
    outside = Counter(len(adj[v]) for v in range(n) if v not in covered)
    nout = n - len(covered)
    d = sum(3 - len(neighbors) for neighbors in adj)
    dcl = sum(3 - len(adj[v]) for v in covered)
    u = 7 * fd[1] + 6 * fd[2] + 5 * fd[3]
    base = 5 * n + 10 * a - 7 * d
    surplus = 16 * outside[0] + 16 * outside[1] + 8 * outside[2]
    nu = matching_number(fadj)
    assert n == 5 * a + 7 * b + nout
    assert len(pentagon_edges) == 5 * a + 8 * b
    assert fd[1] == 5 * (a + b) - dcl + outside[1]
    assert fd[2] == outside[2] and fd[3] == outside[3]
    assert u == base + surplus
    assert 14 * len(fedges) == 5 * n + 10 * a + 16 * nout - 7 * d
    assert 26 * nu >= u >= base
    assert 14 * len(fedges) >= 5 * n - 7 * d
    return {
        'with_pentagons': bool(cs),
        'with_theta_cluster': bool(b),
        'with_isolates': bool(degree_counts[0]),
        'generalized_matching_equality': 26 * nu == base,
        'generalized_edge_equality': 14 * len(fedges) == 5 * n - 7 * d,
    }


def main():
    results = []
    for n in range(8):
        counts = Counter()
        for adj in graphs(n):
            counts['triangle_free_subcubic_labeled_graphs'] += 1
            degrees = Counter(map(len, adj))
            assert max(map(len, adj), default=0) <= 3
            assert all(not adj[v] & adj[w] for v, neighbors in enumerate(adj) for w in neighbors)
            nu = matching_number(adj)
            weighted = 7 * degrees[1] + 6 * degrees[2] + 5 * degrees[3]
            assert 26 * nu >= weighted
            counts['weighted_matching_equality'] += 26 * nu == weighted
            if any(len(adj[v] & adj[w]) >= 2 for v in range(n) for w in range(v + 1, n)):
                continue
            counts['C3_C4_C8_free_graphs'] += 1
            for name, value in deficit_test(adj, degrees).items():
                counts[name] += value
        results.append({'vertices': n, **dict(counts)})
    receipt = {
        'status': 'PASS',
        'scope': 'All labeled triangle-free simple subcubic graphs through seven vertices, including isolates',
        'matching_method': 'Exact vertex-subset recurrence, independently implemented',
        'cycle_scope': 'All C4-free cases also tested for exact pentagon/deficit identities; C8 absent by order',
        'by_order': results,
        'total_weighted_matching_checks': sum(r['triangle_free_subcubic_labeled_graphs'] for r in results),
        'total_deficit_extension_checks': sum(r['C3_C4_C8_free_graphs'] for r in results),
    }
    Path(__file__).with_name('deficit_extension_checks.json').write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + '\n')
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
