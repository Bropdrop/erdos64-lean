"""Bounded falsification test for the new cyclic metric inequality.

Reuses the previously recorded normalized small-graph and seeded random graph
generators, but replaces their theorem check by actual terminal-distance sums.
Every graph counted here is also rechecked independently for forbidden cycles.
"""
from collections import deque
import importlib.util
from itertools import combinations
import json
from pathlib import Path

from independent_check import no_forbidden_cycle


HERE = Path(__file__).resolve().parent
source = HERE.parent / 'steiner_metric' / 'test_metric.py'
spec = importlib.util.spec_from_file_location('previous_metric_generators', source)
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)
stats = {}


def check_cyclic_graph(adj):
    n = len(adj)
    m = sum(map(len, adj)) // 2
    if m < n:
        return 0, 0
    distances = []
    for source_vertex in range(n):
        d = [-1] * n
        d[source_vertex] = 0
        queue = deque([source_vertex])
        while queue:
            v = queue.popleft()
            for w in adj[v]:
                if d[w] < 0:
                    d[w] = d[v] + 1
                    queue.append(w)
        if -1 in d:
            return 0, 0
        distances.append(d)
    assert all(len(a) <= 3 for a in adj)
    bit_adj = tuple(sum(1 << v for v in a) for a in adj)
    assert no_forbidden_cycle(bit_adj)
    stats['connected_cyclic_graphs'] += 1
    deficit = 3 * n - 2 * m
    triples = equality = 0
    terminals = [v for v, a in enumerate(adj) if len(a) <= 2]
    for p, q, r in combinations(terminals, 3):
        distance_sum = distances[p][q] + distances[p][r] + distances[q][r]
        bound = 2 * (distance_sum // 2) + 6
        assert n + deficit >= bound, {
            'edges': [(u, v) for u, a in enumerate(adj) for v in a if u < v],
            'terminals': [p, q, r], 'distance_sum': distance_sum,
            'order': n, 'deficit': deficit}
        triples += 1
        equality += int(n + deficit == bound)
    stats['graphs_with_eligible_triples'] += int(triples > 0)
    return triples, equality


def main():
    global stats
    generator.check_graph = check_cyclic_graph
    exhaustive = []
    for n in range(3, 8):
        stats = dict(connected_cyclic_graphs=0, graphs_with_eligible_triples=0)
        result = generator.exhaustive(n)
        result['cyclic_connected_graphs'] = stats['connected_cyclic_graphs']
        exhaustive.append(result)
        print(json.dumps(result), flush=True)
    stats = dict(connected_cyclic_graphs=0, graphs_with_eligible_triples=0)
    sampled = generator.samples(count=2000, seed=9112215)
    sampled['sampled_attempts'] = sampled.pop('sampled_graphs')
    sampled.update(stats)
    print(json.dumps(sampled), flush=True)
    receipt = dict(status='PASS', theorem='N+D >= 2 floor(s/2)+6 for connected cyclic inputs',
                   exhaustive=exhaustive, seeded_samples=sampled,
                   note='Finite supporting evidence; the written proof establishes all orders.')
    (HERE / 'cyclic_metric_check.json').write_text(json.dumps(receipt, indent=2) + '\n')


if __name__ == '__main__':
    main()
