#!/usr/bin/env python3
"""An A8-monodromy cubic cover passing all simple base power-cycle tests."""
from pathlib import Path
from collections import deque
import json

P = (1, 2, 0, 4, 5, 6, 7, 3)
Q = (2, 0, 3, 5, 7, 1, 4, 6)
I = tuple(range(8))


def compose(p, q):
    return tuple(p[q[i]] for i in range(8))


def inverse(p):
    return tuple(p.index(i) for i in range(8))


def cycle_type(p):
    seen, lengths = set(), []
    for i in range(8):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = p[j]
        assert j == i
        lengths.append(length)
    return sorted(lengths)


def find_cycle(adj, length):
    for start in sorted(adj):
        def visit(path, used):
            u = path[-1]
            if len(path) == length:
                return path if start in adj[u] else None
            for v in sorted(adj[u]):
                if v > start and v not in used:
                    answer = visit(path + [v], used | {v})
                    if answer is not None:
                        return answer
            return None
        ans = visit([start], {start})
        if ans is not None:
            return ans
    return None


def main():
    permutations = {(0, 1): I, (0, 2): I, (0, 3): I,
                    (1, 2): I, (1, 3): P, (2, 3): Q}
    def edge_perm(u, v):
        return permutations[u, v] if u < v else inverse(permutations[v, u])
    group, queue = {I}, deque([I])
    while queue:
        g = queue.popleft()
        for h in (P, Q):
            gh = compose(g, h)
            if gh not in group:
                group.add(gh)
                queue.append(gh)
    assert len(group) == 20160
    assert all(sum(p[i] > p[j] for i in range(8) for j in range(i+1, 8)) % 2 == 0 for p in group)
    # 20160=8!/2 and all elements are even, so this is precisely A8.
    adj = {(u, s): set() for u in range(4) for s in range(8)}
    edges = []
    for (u, v), perm in permutations.items():
        for s in range(8):
            a, b = (u, s), (v, perm[s])
            adj[a].add(b)
            adj[b].add(a)
            edges.append((a, b))
    assert all(len(ns) == 3 for ns in adj.values())
    assert all({v for v, _ in ns} == set(range(4)) - {u} for (u, s), ns in adj.items())
    seen, queue = {(0, 0)}, deque([(0, 0)])
    while queue:
        for v in adj[queue.popleft()]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    assert len(seen) == 32
    base_four_cycles = [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)]
    base_records = []
    for c in base_four_cycles:
        monodromy = I
        for u, v in zip(c, c[1:] + c[:1]):
            monodromy = compose(edge_perm(u, v), monodromy)
        assert cycle_type(monodromy) == [3, 5]
        base_records.append({'base_cycle': c, 'monodromy': monodromy,
                             'sheet_orbit_lengths': [3, 5],
                             'lifted_cycle_lengths': [12, 20]})
    witnesses = {}
    for length in [4, 8, 16, 32]:
        c = find_cycle(adj, length)
        witnesses[length] = c
        if c is not None:
            assert len(c) == len(set(c)) == length
            assert all(v in adj[u] for u, v in zip(c, c[1:] + c[:1]))
            # One exact dyadic witness suffices after the exhaustive shorter search.
            break
    assert witnesses[4] is None
    found_length = next(k for k,v in witnesses.items() if v is not None)
    c = witnesses[found_length]
    projection = [u for u, s in c]
    assert len(set(projection)) < len(projection)
    result = {'status': 'PASS_EXACT_A8_CUBIC_COVER_CONTROL',
        'base_graph': 'K4', 'sheets': 8, 'cover_order': 32,
        'cover_is_simple_connected_cubic': True,
        'generators_image_notation': {'p': P, 'q': Q},
        'generated_group_size': len(group), 'generated_group_is_A8': True,
        'normalized_edge_permutations': [{'edge': e, 'images': p} for e,p in permutations.items()],
        'all_simple_base_power_cycles': base_records,
        'all_base_power_cycles_monodromy_type_3_5': True,
        'all_base_power_cycles_lift_only_to_lengths12_and20': True,
        'found_power_of_two_cycle_length': found_length, 'power_of_two_cycle': c,
        'projected_vertex_word': projection, 'projection_is_simple': False,
        'edges': edges,
        'scope': 'Passing every simple base power-cycle monodromy test does not exclude dyadic cycles in the lift',
        'erdos_gyarfas_counterexample': False}
    Path(__file__).with_name('eight-sheet-projection-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ['status', 'generated_group_size',
        'found_power_of_two_cycle_length', 'power_of_two_cycle', 'projected_vertex_word']}, indent=2))


if __name__ == '__main__':
    main()
