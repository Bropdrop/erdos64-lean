"""Exact controls for subset contractions of isometric trees and paths.

No example here has minimum degree three. The controls distinguish a true
necessary condition from an asserted contradiction. The script uses only
the Python standard library and never assumes graph-census completeness.
"""

from collections import Counter, deque
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib
import json


HERE = Path(__file__).resolve().parent


def adjacency(n, edges):
    graph = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v
        graph[u].add(v)
        graph[v].add(u)
    return graph


def distances(graph, source):
    result = {source: 0}
    queue = deque([source])
    while queue:
        v = queue.popleft()
        for w in graph[v]:
            if w not in result:
                result[w] = result[v] + 1
                queue.append(w)
    return result


def all_cycles(graph):
    """Each simple cycle once, smallest vertex first and one orientation."""
    found = []
    for first in range(len(graph)):
        path = [first]
        used = {first}

        def extend(v):
            for w in sorted(graph[v]):
                if w == first:
                    if len(path) >= 3 and path[1] < path[-1]:
                        found.append(tuple(path))
                elif w > first and w not in used:
                    used.add(w)
                    path.append(w)
                    extend(w)
                    path.pop()
                    used.remove(w)

        extend(first)
    return found


def edge(u, v):
    return tuple(sorted((u, v)))


def edges_of_cycle(cycle):
    return {edge(cycle[i], cycle[(i + 1) % len(cycle)])
            for i in range(len(cycle))}


def dyadic(length):
    return length >= 4 and length & (length - 1) == 0


def row_target(length):
    return length - (1 << (length.bit_length() - 1))


def contraction(graph, tree_edges, mask):
    parent = list(range(len(graph)))

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for index, (u, v) in enumerate(tree_edges):
        if mask >> index & 1:
            parent[root(v)] = root(u)
    roots = [root(v) for v in range(len(graph))]
    names = {r: i for i, r in enumerate(sorted(set(roots)))}
    projection = [names[r] for r in roots]
    quotient_edges = set()
    edge_multiplicities = Counter()
    for v in range(len(graph)):
        for w in graph[v]:
            if v < w and projection[v] != projection[w]:
                e = edge(projection[v], projection[w])
                quotient_edges.add(e)
                edge_multiplicities[e] += 1
    assert max(edge_multiplicities.values(), default=0) <= 1
    quotient = adjacency(len(names), quotient_edges)
    blocks = {}
    for v, image in enumerate(projection):
        blocks.setdefault(image, []).append(v)
    for image, vertices in blocks.items():
        expected = sum(len(graph[v]) for v in vertices) - 2 * (len(vertices) - 1)
        assert len(quotient[image]) == expected
    return quotient, projection


def project_cycle(cycle, projection):
    images = []
    for v in cycle:
        if not images or images[-1] != projection[v]:
            images.append(projection[v])
    if len(images) > 1 and images[0] == images[-1]:
        images.pop()
    simple = len(images) >= 3 and len(set(images)) == len(images)
    return simple, images


def path_signature(cycle, path):
    ce = edges_of_cycle(cycle)
    pos = {v: i for i, v in enumerate(path)}
    used = frozenset(i for i in range(len(path) - 1)
                     if edge(path[i], path[i + 1]) in ce)
    contacts = sorted(pos[v] for v in cycle if v in pos)
    gaps = []
    for left, right in zip(contacts, contacts[1:]):
        if right != left + 1 or left not in used:
            gaps.append(frozenset(range(left, right)))
    assert all(not (used & gap) for gap in gaps)
    assert sum(len(gap) for gap in gaps) == len(set().union(*gaps)) if gaps else True
    return row_target(len(cycle)), used, tuple(gaps), contacts


def compatible(mask, gaps):
    return all(not all(mask >> i & 1 for i in gap) for gap in gaps)


def weighted_count_formula(d, target, used, gaps, numerator, denominator):
    a = len(used)
    if target < 0 or target > a:
        return 0
    result = comb(a, target) * numerator ** target
    result *= (denominator - numerator) ** (a - target)
    gap_total = 0
    for gap in gaps:
        result *= denominator ** len(gap) - numerator ** len(gap)
        gap_total += len(gap)
    result *= denominator ** (d - a - gap_total)
    return result


def path_checks(graph, path, quotient_enumeration=True):
    d = len(path) - 1
    qedges = [edge(path[i], path[i + 1]) for i in range(d)]
    for i, v in enumerate(path):
        ds = distances(graph, v)
        for j, w in enumerate(path):
            assert ds[w] == abs(i - j)
    path_set = set(path)
    for v in range(len(graph)):
        if v not in path_set:
            assert len(graph[v] & path_set) <= 1
    cycles = all_cycles(graph)
    assert not any(dyadic(len(c)) for c in cycles)
    signatures = [path_signature(c, path) for c in cycles]
    for c, (_, used, _, contacts) in zip(cycles, signatures):
        assert 2 * len(used) <= len(c)
        if contacts:
            assert 2 * (contacts[-1] - contacts[0]) <= len(c)
    covered = set()
    raw_covered = set()
    comparisons = 0
    valid_signature_keys = set()
    for mask in range(1, 1 << d):
        quotient, projection = contraction(graph, qedges, mask)
        projected_lengths = set()
        for cycle, (target, used, gaps, _) in zip(cycles, signatures):
            simple, image = project_cycle(cycle, projection)
            expected_simple = compatible(mask, gaps)
            # A projected cycle can have fewer than three vertices only if
            # a C3/C4 was present, impossible for these source controls.
            assert simple == expected_simple
            h = sum(mask >> i & 1 for i in used)
            assert len(image) == len(cycle) - h
            if simple:
                projected_lengths.add(len(image))
            raw = len(cycle) >= 5 and target > 0 and h == target
            exact = raw and compatible(mask, gaps)
            assert exact == (simple and dyadic(len(image)))
            if raw:
                raw_covered.add(mask)
            if exact:
                covered.add(mask)
                valid_signature_keys.add((target, tuple(sorted(used)),
                                          tuple(tuple(sorted(g)) for g in gaps)))
            comparisons += 1
        if quotient_enumeration:
            actual_lengths = {len(c) for c in all_cycles(quotient)}
            assert projected_lengths == actual_lengths
    for target, used, gaps, _ in signatures:
        for numerator, denominator in ((1, 2), (1, 3), (2, 3)):
            direct = 0
            for mask in range(1 << d):
                if sum(mask >> i & 1 for i in used) == target and compatible(mask, gaps):
                    k = mask.bit_count()
                    direct += numerator ** k * (denominator - numerator) ** (d - k)
            assert direct == weighted_count_formula(d, target, used, gaps,
                                                    numerator, denominator)
    return {
        'path': path, 'path_edges': d, 'cycle_count': len(cycles),
        'cycle_lengths': sorted({len(c) for c in cycles}),
        'nonempty_subsets': (1 << d) - 1,
        'exact_covered_subsets': len(covered),
        'raw_covered_subsets': len(raw_covered),
        'exact_missing_subsets': [m for m in range(1, 1 << d) if m not in covered],
        'valid_signature_count': len(valid_signature_keys),
        'cycle_subset_comparisons': comparisons,
        'quotient_cycle_enumeration': quotient_enumeration,
        'weighted_signature_checks': 3 * len(signatures),
    }


def c5_chain(d, scale_multiple=4):
    assert d >= 2
    power = 4
    while power < scale_multiple * d:
        power *= 2
    q = list(range(d + 1))
    edges = {edge(i, i + 1) for i in range(d)}
    next_vertex = d + 1
    gadgets = []
    for _ in range(d - 1):
        a, b, short, long1, long2 = range(next_vertex, next_vertex + 5)
        next_vertex += 5
        gadgets.append((a, b, short, long1, long2))
        edges.update({edge(a, short), edge(short, b), edge(a, long1),
                      edge(long1, long2), edge(long2, b)})
    for left, right in zip(gadgets, gadgets[1:]):
        edges.add(edge(left[1], right[0]))
    front_length = power + 4 - 4 * d
    front_path = [q[0]] + list(range(next_vertex, next_vertex + front_length - 1)) + [gadgets[0][0]]
    next_vertex += front_length - 1
    edges.update(edge(u, v) for u, v in zip(front_path, front_path[1:]))
    edges.add(edge(gadgets[-1][1], q[-1]))
    net_path = []
    for a, b, short, _, _ in gadgets:
        net_path.extend((a, short, b))
    graph = adjacency(next_vertex, edges)
    assert next_vertex == power + 2 * d - 1
    assert len(edges) == power + 3 * d - 2
    assert set(map(len, graph)) == {2, 3}
    assert sum(3 - len(ns) for ns in graph) == power + 1
    for removed in range(next_vertex):
        start = next(v for v in range(next_vertex) if v != removed)
        seen = {start}
        stack = [start]
        while stack:
            v = stack.pop()
            for w in graph[v]:
                if w != removed and w not in seen:
                    seen.add(w)
                    stack.append(w)
        assert len(seen) == next_vertex - 1
    return graph, sorted(edges), q, net_path, power


def theta_control():
    # u=0,v=1; branches [u,v], [u,a,b,c,v], [u,d,e,f,g,v].
    branches = [[0, 1], [0, 2, 3, 4, 1], [0, 5, 6, 7, 8, 1]]
    edges = {edge(u, v) for path in branches for u, v in zip(path, path[1:])}
    graph = adjacency(9, edges)
    report = path_checks(graph, [2, 0, 1])
    assert report['cycle_lengths'] == [5, 6, 9]
    assert report['raw_covered_subsets'] == 3
    assert report['exact_covered_subsets'] == 2
    assert report['exact_missing_subsets'] == [3]
    quotient, _ = contraction(graph, [(2, 0), (0, 1)], 3)
    assert sorted(len(c) for c in all_cycles(quotient)) == [3, 5]
    report.update({'edges': sorted(edges), 'degree_counts': dict(Counter(map(len, graph))),
                   'full_contraction_cycle_lengths': [3, 5]})

    # Independently check all contractions of the isometric star at u.
    tree_edges = [(0, v) for v in sorted(graph[0])]
    tree_vertices = {u for e in tree_edges for u in e}
    star_cycles = all_cycles(graph)
    for mask in range(1, 1 << len(tree_edges)):
        quotient, projection = contraction(graph, tree_edges, mask)
        projected = set()
        for cycle in star_cycles:
            ce = edges_of_cycle(cycle)
            assert 2 * len(ce & set(map(lambda e: edge(*e), tree_edges))) <= len(cycle)
            simple, image = project_cycle(cycle, projection)
            if simple:
                projected.add(len(image))
        assert projected == {len(c) for c in all_cycles(quotient)}
    report['branched_isometric_star_subsets_checked'] = 7
    return report


def main():
    controls = []
    for d in range(2, 9):
        graph, edges, q, _, power = c5_chain(d)
        result = path_checks(graph, q)
        assert result['cycle_lengths'] == [5] + list(range(power + 1, power + d + 1))
        assert result['cycle_count'] == d - 1 + 2 ** (d - 1)
        assert result['exact_covered_subsets'] == 2 ** d - 1
        assert result['valid_signature_count'] == d
        result.update({'order': len(graph), 'size': len(edges), 'power': power,
                       'deficit': power + 1, 'two_connected': True, 'edges': edges})
        controls.append(result)
    gap_controls = []
    for d in range(2, 5):
        graph, _, _, net, power = c5_chain(d, scale_multiple=8)
        result = path_checks(graph, net)
        result.update({'source_chain_d': d, 'power': power})
        gap_controls.append(result)
    theta = theta_control()
    output = {
        'status': 'PASS',
        'scope': 'Exact finite controls and theorem-mechanism checks; no minimum-degree-three counterexample and no unrestricted proof.',
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'sharp_c5_chain_controls': controls,
        'nontrivial_path_gap_controls': gap_controls,
        'theta_compatibility_control': theta,
        'summary': {
            'sharp_chain_examples': len(controls),
            'sharp_chain_nonempty_subsets': sum(x['nonempty_subsets'] for x in controls),
            'additional_gap_subsets': sum(x['nonempty_subsets'] for x in gap_controls),
            'theta_subsets': theta['nonempty_subsets'],
            'branched_star_subsets': theta['branched_isometric_star_subsets_checked'],
            'cycle_subset_comparisons': sum(x['cycle_subset_comparisons'] for x in controls + gap_controls) + theta['cycle_subset_comparisons'],
            'weighted_signature_checks': sum(x['weighted_signature_checks'] for x in controls + gap_controls) + theta['weighted_signature_checks'],
        },
    }
    (HERE / 'geodesic_subset_checks.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'status': output['status'], 'summary': output['summary']}, indent=2))


if __name__ == '__main__':
    main()
