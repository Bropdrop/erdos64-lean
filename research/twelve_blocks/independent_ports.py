"""Independent port spectra, marked isomorphism orbits and metric audit.

Imports only the independently authored checker, not any primary classifier,
transfer enumerator, path DFS, automorphism finder or metric minimizer.
"""
from bisect import bisect_left
from collections import Counter
from itertools import combinations
import json
from math import factorial
from pathlib import Path

from independent_check import adjacency, edge_list, bits, connected, PERMS6


def port_paths(adj):
    """Simple paths are connected edge subsets with exactly two degree-1 ends."""
    n = len(adj)
    edges = edge_list(adj)
    ports = [v for v, a in enumerate(adj) if a.bit_count() == 2]
    out = {pair: Counter() for pair in combinations(ports, 2)}
    for mask in range(1, 1 << len(edges)):
        deg = [0] * n
        sub = [0] * n
        active = 0
        for i in bits(mask):
            u, v = edges[i]
            deg[u] += 1
            deg[v] += 1
            if deg[u] > 2 or deg[v] > 2:
                break
            sub[u] |= 1 << v
            sub[v] |= 1 << u
            active |= (1 << u) | (1 << v)
        else:
            ends = tuple(v for v, d in enumerate(deg) if d == 1)
            if ends in out and connected(sub, active):
                out[ends][mask.bit_count()] += 1
    return out


def branch_paths(adj):
    branches = [v for v, a in enumerate(adj) if a.bit_count() == 3]
    indices = {v: i for i, v in enumerate(branches)}
    seen = set()
    paths = []
    for start in branches:
        for neighbor in bits(adj[start]):
            if frozenset((start, neighbor)) in seen:
                continue
            path = [start, neighbor]
            seen.add(frozenset(path))
            while path[-1] not in indices:
                nxt = adj[path[-1]] & ~(1 << path[-2])
                assert nxt.bit_count() == 1
                path.append(nxt.bit_length() - 1)
                seen.add(frozenset(path[-2:]))
            assert path[-1] != start
            paths.append((indices[start], indices[path[-1]], tuple(path)))
    assert len(branches) == 6 and len(paths) == 9
    return paths


def marked_code(paths, selected):
    records = [(u, v, len(path) - 1,
                tuple(i for i, x in enumerate(path) if x in selected))
               for u, v, path in paths]
    best = None
    for p in PERMS6:
        image = []
        for u, v, length, marks in records:
            a, b = p[u], p[v]
            if a > b:
                a, b = b, a
                marks = tuple(sorted(length - x for x in marks))
            image.append((a, b, length, marks))
        code = tuple(sorted(image))
        if best is None or code < best:
            best = code
    return best


def automorphism_order(paths):
    edges = tuple(sorted((min(u, v), max(u, v), len(path) - 1)
                         for u, v, path in paths))
    branch_maps = 0
    for p in PERMS6:
        image = tuple(sorted((min(p[u], p[v]), max(p[u], p[v]), length)
                             for u, v, length in edges))
        branch_maps += int(image == edges)
    parallel_factor = 1
    for multiplicity in Counter(edges).values():
        parallel_factor *= factorial(multiplicity)
    return branch_maps * parallel_factor


def minima(forbidden):
    """Scan two coordinates, find the smallest allowed third coordinate.

    Every forbidden length is <=13, so (14,14,14) is feasible with sum42.
    Any better positive metric has each coordinate <=40.  The bound loses
    no minimum, including even-sum and all-even metrics.
    """
    assert all(max(f, default=0) <= 13 for f in forbidden)
    allowed = [[d for d in range(1, 41) if d not in f] for f in forbidden]
    graph_sum = tree_sum = same_color_sum = 42
    diameter = 14
    for x in allowed[0]:
        for y in allowed[1]:
            lo, hi = max(1, abs(x - y)), x + y
            index = bisect_left(allowed[2], lo)
            if index == len(allowed[2]):
                continue
            z = allowed[2][index]
            if z <= hi:
                graph_sum = min(graph_sum, x + y + z)
                diameter = min(diameter, max(x, y, z))
            for z in allowed[2][index:]:
                if z > hi:
                    break
                if (x + y + z) % 2 == 0:
                    tree_sum = min(tree_sum, x + y + z)
                    break
            if x % 2 == y % 2 == 0:
                for z in allowed[2][index:]:
                    if z > hi:
                        break
                    if z % 2 == 0:
                        same_color_sum = min(same_color_sum, x + y + z)
                        break
    return graph_sum, tree_sum, diameter, same_color_sum


def main():
    directory = Path(__file__).resolve().parent
    data = json.loads((directory / 'classification.json').read_text())
    family = json.loads((directory / 'family_analysis.json').read_text())
    expected = {row['shape']: row for row in family['shapes']}
    path_receipt = {}
    shape_receipt = []
    all_profiles = set()
    profile_names = {}
    total_orbits = total_interfaces = 0
    for rep in data['representatives']:
        label = rep['id']
        adj = adjacency(12, rep['edges'])
        counts = port_paths(adj)
        path_receipt[label] = {str(pair): dict(sorted(counter.items()))
                               for pair, counter in counts.items()}
        paths = branch_paths(adj)
        group_order = automorphism_order(paths)
        assert group_order == expected[label]['automorphism_order']
        ports = [v for v, a in enumerate(adj) if a.bit_count() == 2]
        groups = {}
        for selected in combinations(ports, 3):
            groups.setdefault(marked_code(paths, set(selected)), []).append(selected)
        orbits = {chosen: min(group) for group in groups.values() for chosen in group}
        assert len(groups) == expected[label]['oriented_port_subset_orbits']
        seen = set()
        for interface in expected[label]['interfaces']:
            terminals = tuple(interface['terminals'])
            assert terminals not in seen
            seen.add(terminals)
            assert orbits[terminals] == tuple(interface['automorphism_orbit'])
            spectra = [tuple(sorted(counts[pair])) for pair in combinations(terminals, 2)]
            assert spectra == list(map(tuple, interface['internal_path_spectra']))
            forbidden = [{power - 2 - length for power in (4, 8, 16)
                          for length in spectrum if power - 2 - length > 0}
                         for spectrum in spectra]
            assert forbidden == list(map(set, interface['forbidden_lengths']))
            assert minima(forbidden) == (interface['minimum_graph_distance_sum'],
                                          interface['minimum_tree_pair_sum'],
                                          interface['minimum_terminal_diameter'],
                                          interface['same_bipartition_order_bound'])
            profile = tuple(sorted(spectra))
            assert profile_names.setdefault(interface['profile'], profile) == profile
            all_profiles.add(profile)
            total_interfaces += 1
        assert seen == set(combinations(ports, 3))
        total_orbits += len(groups)
        shape_receipt.append(dict(shape=label, automorphism_order=group_order,
                                  port_subset_orbits=len(groups)))
    assert len(all_profiles) == len(profile_names) == family['distinct_path_profiles']
    assert total_orbits == family['marked_port_subset_classes']
    result = dict(status='PASS', unique_port_pairs=150, interfaces=total_interfaces,
                  port_subset_classes=total_orbits, path_profiles=len(all_profiles),
                  shapes=shape_receipt,
                  methods={'paths': 'connected degree-1/2 edge subsets',
                           'automorphisms': 'weighted branch permutations times parallel-path factorials',
                           'marked_orbits': 'weighted chains with exact marked internal positions',
                           'metrics': 'two coordinates plus smallest allowed third coordinate'})
    (directory / 'independent_port_paths.json').write_text(json.dumps(path_receipt, indent=2) + '\n')
    (directory / 'independent_port_report.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
