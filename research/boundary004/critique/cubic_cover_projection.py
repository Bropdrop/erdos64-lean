#!/usr/bin/env python3
"""Exact cubic cover control: base-cycle lifts do not exhaust cover cycles."""
from collections import deque, Counter
from pathlib import Path
import json


BASE_EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
# For u<v, an edge joins (u,s) to (v,s+voltage mod3).
VOLTAGE = {(0, 1): 0, (0, 2): 0, (0, 3): 0,
           (1, 2): 0, (1, 3): 2, (2, 3): 1}


def all_simple_cycles(adj):
    cycles = []
    for start in sorted(adj):
        def walk(path, used):
            u = path[-1]
            for v in adj[u]:
                if v == start and len(path) >= 3:
                    if path[1] < path[-1]:
                        cycles.append(tuple(path))
                elif v > start and v not in used:
                    walk(path + [v], used | {v})
        walk([start], {start})
    assert len(cycles) == len(set(cycles))
    return sorted(cycles, key=lambda c: (len(c), c))


def edge_voltage(u, v):
    return VOLTAGE[(u, v)] if u < v else -VOLTAGE[(v, u)]


def verify_cycle(adj, cycle):
    assert len(cycle) == len(set(cycle)) >= 3
    assert all(v in adj[u] for u, v in zip(cycle, cycle[1:] + cycle[:1]))


def main():
    base = {u: set(range(4)) - {u} for u in range(4)}
    adj = {(u, s): set() for u in range(4) for s in range(3)}
    edges = []
    for u, v in BASE_EDGES:
        for s in range(3):
            a, b = (u, s), (v, (s + VOLTAGE[u, v]) % 3)
            adj[a].add(b)
            adj[b].add(a)
            edges.append((a, b))
    assert all(len(ns) == 3 for ns in adj.values())
    assert all({v for v, _ in ns} == base[u] for (u, s), ns in adj.items())
    seen, q = {(0, 0)}, deque([(0, 0)])
    while q:
        for v in adj[q.popleft()]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    assert len(seen) == 12

    base_cycles = all_simple_cycles(base)
    base_power_cycles = [c for c in base_cycles if len(c) & (len(c) - 1) == 0]
    assert len(base_power_cycles) == 3 and all(len(c) == 4 for c in base_power_cycles)
    base_records = []
    for c in base_power_cycles:
        voltage = sum(edge_voltage(u, v) for u, v in zip(c, c[1:] + c[:1])) % 3
        assert voltage in (1, 2)
        lifted = []
        s = 0
        for _ in range(3):
            for u, v in zip(c, c[1:] + c[:1]):
                lifted.append((u, s))
                s = (s + edge_voltage(u, v)) % 3
        assert s == 0 and len(lifted) == 12
        verify_cycle(adj, lifted)
        base_records.append({'base_cycle': c, 'voltage_mod3': voltage,
                             'sheet_orbit_length': 3, 'only_lifted_cycle_length': 12,
                             'lifted_cycle': lifted})

    cycles = all_simple_cycles(adj)
    eight = next(c for c in cycles if len(c) == 8)
    verify_cycle(adj, list(eight))
    projection = [u for u, s in eight]
    assert len(set(projection)) < len(projection)
    assert all(projection[i - 1] != projection[(i + 1) % 8] for i in range(8))
    counts = dict(sorted(Counter(map(len, cycles)).items()))
    assert 4 not in counts and counts[8] > 0
    # Direct trace(A^8) check as a second walk counter: simple cycles give
    # 16 oriented, based closed walks each. Closed walks include many others.
    vertices = sorted(adj)
    counts8_closed = 0
    for start in vertices:
        dp = {start: 1}
        for _ in range(8):
            ndp = Counter()
            for u, count in dp.items():
                for v in adj[u]:
                    ndp[v] += count
            dp = ndp
        counts8_closed += dp.get(start, 0)
    assert counts8_closed >= 16 * counts[8]

    out = {
        'status': 'PASS_EXACT_CONNECTED_CUBIC_COVER_CONTROL',
        'construction': 'Cyclic3-cover ofK4 with the listed oriented edge voltages',
        'vertices': vertices, 'edges': edges, 'order': 12, 'degree': 3,
        'connected': True, 'cover_degree': 3,
        'oriented_base_voltages': [{'edge': e, 'voltage_mod3': VOLTAGE[e]} for e in BASE_EDGES],
        'base_power_of_two_cycles': base_records,
        'all_base_power_of_two_cycles_lift_only_to_length12': True,
        'simple_cycle_counts_by_length': counts,
        'simple_eight_cycle': eight,
        'eight_cycle_projected_vertex_word': projection,
        'projection_is_simple_base_cycle': False,
        'projection_is_cyclically_nonbacktracking': True,
        'trace_A_power8': counts8_closed,
        'scope': 'Refutes completeness of testing lifts of simple base power-of-two cycles; not an Erdos-Gyarfas counterexample',
        'original_conjecture_refuted': False,
    }
    Path(__file__).with_name('cubic-cover-projection-results.json').write_text(
        json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: out[k] for k in ['status', 'simple_cycle_counts_by_length',
        'simple_eight_cycle', 'eight_cycle_projected_vertex_word']}, indent=2))


if __name__ == '__main__':
    main()
