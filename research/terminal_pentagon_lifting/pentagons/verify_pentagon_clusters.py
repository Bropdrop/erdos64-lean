#!/usr/bin/env python3
"""Independent finite checks for PENTAGON_CLUSTERS.md; standard library only."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path


def edge(u: int, v: int) -> tuple[int, int]:
    assert u != v
    return (u, v) if u < v else (v, u)


def cycle_edges(cycle: tuple[int, ...]) -> frozenset[tuple[int, int]]:
    return frozenset(edge(cycle[i], cycle[(i + 1) % len(cycle)])
                     for i in range(len(cycle)))


def adjacency(n: int, edges: set[tuple[int, int]]) -> list[set[int]]:
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n
        adj[u].add(v)
        adj[v].add(u)
    return adj


def short_cycles(adj: list[set[int]], cap: int = 8) -> dict[int, list[tuple[int, ...]]]:
    """Every cycle once: start at its least vertex; choose one orientation."""
    found: dict[int, list[tuple[int, ...]]] = {k: [] for k in range(3, cap + 1)}
    for start in range(len(adj)):
        path = [start]
        used = {start}

        def visit(v: int) -> None:
            for w in sorted(adj[v]):
                if w == start:
                    if len(path) >= 3 and path[1] < path[-1]:
                        found[len(path)].append(tuple(path))
                elif w > start and w not in used and len(path) < cap:
                    used.add(w)
                    path.append(w)
                    visit(w)
                    path.pop()
                    used.remove(w)

        visit(start)
    return found


def connected(adj: list[set[int]]) -> bool:
    reached = {0}
    todo = [0]
    while todo:
        for w in adj[todo.pop()]:
            if w not in reached:
                reached.add(w)
                todo.append(w)
    return len(reached) == len(adj)


THETA_EDGES = {
    edge(0, 2), edge(2, 1), edge(0, 3), edge(3, 4),
    edge(4, 1), edge(0, 5), edge(5, 6), edge(6, 1),
}
PORTS = (2, 3, 4, 5, 6)


def placements(old_n: int):
    """All five-cycle overlaps up to renaming only the newly added vertices.

    Choose all shared positions and inject them into the old vertex set.
    New positions receive distinct fresh labels in order. This is surjective
    onto every possible cycle-overlap placement, including disconnected ones.
    """
    for common in range(1, 6):
        for positions in combinations(range(5), common):
            for images in permutations(range(old_n), common):
                mapping = dict(zip(positions, images))
                nxt = old_n
                cyc = []
                for pos in range(5):
                    if pos in mapping:
                        cyc.append(mapping[pos])
                    else:
                        cyc.append(nxt)
                        nxt += 1
                yield tuple(cyc), nxt


def overlap_check(base_n: int, base_edges: set[tuple[int, int]]) -> dict:
    seen = set()
    counts = Counter({'allowed_unions': 0})
    accepted = set()
    for cyc, n in placements(base_n):
        counts['placements'] += 1
        ce = cycle_edges(cyc)
        if ce <= base_edges:
            counts['already_present_cycles'] += 1
            continue
        edges = base_edges | set(ce)
        signature = tuple(sorted(edges))
        if signature in seen:
            continue
        seen.add(signature)
        counts['distinct_unions'] += 1
        adj = adjacency(n, edges)
        if max(map(len, adj)) > 3:
            continue
        counts['subcubic_unions'] += 1
        cycles = short_cycles(adj)
        if any(cycles[k] for k in (3, 4, 8)):
            continue
        accepted.add(signature)
        counts['allowed_unions'] += 1
        if base_n == 5:
            common_edges = base_edges & set(ce)
            common_vertices = set(cyc) & set(range(5))
            assert len(common_edges) == 2 and len(common_vertices) == 3
            degrees = Counter(v for e in common_edges for v in e)
            assert sorted(degrees.values()) == [1, 1, 2]
            assert n == 7 and len(edges) == 8
            assert len(cycles[5]) == 2 and len(cycles[6]) == 1
        else:
            raise AssertionError(('Third pentagon survived', cyc, signature))
    return dict(counts)


def gadget_edges(base: int) -> set[tuple[int, int]]:
    return {edge(base + u, base + v) for u, v in THETA_EDGES}


def cube_example() -> tuple[int, set[tuple[int, int]], dict]:
    edges = set()
    for q in range(32):
        edges.update(gadget_edges(7 * q))
    even_ports = (2, 3, 4, 5, 6)
    odd_ports = (2, 3, 5, 4, 6)
    for q in range(32):
        qp = even_ports if q.bit_count() % 2 == 0 else odd_ports
        for dim in range(5):
            r = q ^ (1 << dim)
            if q < r:
                rp = even_ports if r.bit_count() % 2 == 0 else odd_ports
                edges.add(edge(7 * q + qp[dim], 7 * r + rp[dim]))
    return 224, edges, {'gadgets': 32, 'outside_vertices': 0}


def incidence_example() -> tuple[int, set[tuple[int, int]], dict]:
    lines = {tuple(sorted((x, y, x ^ y)))
             for x in range(1, 16) for y in range(x + 1, 16)}
    s1 = {(1, 2, 3), (4, 8, 12), (5, 10, 15), (6, 11, 13), (7, 9, 14)}
    s2 = {(1, 4, 5), (2, 8, 10), (3, 13, 14), (6, 9, 15), (7, 11, 12)}
    assert len(lines) == 35 and not s1 & s2
    for spread in (s1, s2):
        assert spread <= lines
        assert sorted(x for triple in spread for x in triple) == list(range(1, 16))
    remaining = sorted(lines - s1 - s2)
    assert len(remaining) == 25
    assert all(sum(x in t for t in remaining) == 5 for x in range(1, 16))
    assert all(len(set(t) & set(s)) <= 1 for t, s in combinations(remaining, 2))
    edges = set()
    for p in range(1, 16):
        edges.update(gadget_edges(7 * (p - 1)))
        incident = [i for i, t in enumerate(remaining) if p in t]
        for port, line_index in zip(PORTS, incident):
            edges.add(edge(7 * (p - 1) + port, 105 + line_index))
    return 130, edges, {
        'gadgets': 15, 'outside_vertices': 25,
        'spread1': sorted(s1), 'spread2': sorted(s2), 'remaining_triples': remaining,
    }


def analyze(n: int, edges: set[tuple[int, int]], meta: dict, mode: str) -> tuple[dict, dict]:
    adj = adjacency(n, edges)
    assert connected(adj)
    assert all(len(neighbors) == 3 for neighbors in adj)
    assert 2 * len(edges) == 3 * n
    cycles = short_cycles(adj)
    assert all(not cycles[k] for k in (3, 4, 8))
    pentagons = cycles[5]
    ce = [set(cycle_edges(c)) for c in pentagons]
    parent = list(range(len(pentagons)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, j in combinations(range(len(pentagons)), 2):
        if set(pentagons[i]) & set(pentagons[j]):
            common = ce[i] & ce[j]
            assert len(common) == 2
            deg = Counter(v for e in common for v in e)
            assert sorted(deg.values()) == [1, 1, 2]
            parent[root(i)] = root(j)
    groups = {}
    for i in range(len(pentagons)):
        groups.setdefault(root(i), []).append(i)
    a = b = 0
    for group in groups.values():
        assert len(group) in (1, 2)
        vertices = set().union(*(set(pentagons[i]) for i in group))
        gedges = set().union(*(ce[i] for i in group))
        if len(group) == 1:
            a += 1
            assert len(vertices) == len(gedges) == 5
        else:
            b += 1
            assert len(vertices) == 7 and len(gedges) == 8
    covered_vertices = set().union(*(set(c) for c in pentagons))
    n0 = n - len(covered_vertices)
    p_edges = set().union(*ce)
    f_edges = edges - p_edges
    fadj = adjacency(n, f_edges)
    assert n == 5 * a + 7 * b + n0
    assert 2 * len(f_edges) == 5 * a + 5 * b + 3 * n0
    assert Counter(map(len, fadj)) == Counter({0: 2 * b, 1: 5 * (a + b), 3: n0})
    assert 14 * len(f_edges) >= 5 * n
    if mode == 'edge_density':
        matching = set(f_edges)
        cover = {u for u, _ in matching}
        assert 14 * len(f_edges) == 5 * n
        dyadic_cycle = (0, 2, 1, 4, 3, 17, 14, 16, 15, 18, 75, 70, 73, 59, 60, 5)
    else:
        centers = set(range(105, 130))
        assert all(len(fadj[c]) == 3 for c in centers)
        assert all(len(fadj[v]) == 1 for c in centers for v in fadj[c])
        matching = {edge(c, min(fadj[c])) for c in centers}
        cover = centers
        assert 26 * len(matching) == 5 * n
        dyadic_cycle = (0, 2, 1, 4, 3, 106, 51, 49, 52, 53, 123, 89, 84, 86, 108, 5)
    endpoints = [v for e in matching for v in e]
    assert len(endpoints) == len(set(endpoints))
    assert matching <= f_edges
    assert all(u in cover or v in cover for u, v in f_edges)
    assert len(cover) == len(matching)
    assert 26 * len(matching) >= 5 * n + 10 * a
    assert len(dyadic_cycle) == len(set(dyadic_cycle)) == 16
    assert cycle_edges(dyadic_cycle) <= edges
    summary = {
        'vertices': n, 'edges': len(edges),
        'cycle_counts_through_8': {str(k): len(cycles[k]) for k in range(3, 9)},
        'pentagon_clusters': a, 'theta_clusters': b, 'vertices_outside_pentagons': n0,
        'edges_outside_pentagons': len(f_edges), 'matching_number_F': len(matching),
        'matching_optimality_certificate': 'matching and vertex cover of equal cardinality',
        'edge_density_equality': 14 * len(f_edges) == 5 * n,
        'matching_density_equality': 26 * len(matching) == 5 * n,
        'explicit_simple_16_cycle': dyadic_cycle,
        'erdos_gyarfas_counterexample': False,
    }
    cert = {
        'summary': summary, 'construction': meta, 'edges': sorted(edges),
        'pentagons': pentagons, 'F_edges': sorted(f_edges),
        'maximum_matching_F': sorted(matching), 'minimum_vertex_cover_F': sorted(cover),
    }
    return summary, cert


def main() -> None:
    base_pentagon = set(cycle_edges((0, 1, 2, 3, 4)))
    pair = overlap_check(5, base_pentagon)
    third = overlap_check(7, THETA_EDGES)
    summaries = {}
    certs = {}
    for label, builder, mode in (
        ('cube_224', cube_example, 'edge_density'),
        ('incidence_130', incidence_example, 'matching_density'),
    ):
        summaries[label], certs[label] = analyze(*builder(), mode)
    receipt = {
        'status': 'PASS',
        'scope': 'finite complete cycle-overlap placements and two explicit sharpness controls',
        'proof_status': 'written all-order proof; not Lean-formalized',
        'two_pentagon_overlap': pair, 'third_pentagon_overlap': third,
        'sharp_examples': summaries,
    }
    directory = Path(__file__).resolve().parent
    data = (json.dumps(certs, indent=2, sort_keys=True) + '\n').encode()
    (directory / 'sharp_examples.json').write_bytes(data)
    receipt['sharp_examples_sha256'] = hashlib.sha256(data).hexdigest()
    (directory / 'verification.json').write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
