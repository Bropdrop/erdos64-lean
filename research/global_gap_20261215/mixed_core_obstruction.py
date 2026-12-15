"""Exact mixed-degree control for the proposed global cubic/four-shore reduction.

This is NOT an Erdos-Gyarfas counterexample: an explicit C16 is recorded.
It is a connected, proper-subgraph-critical minimum-degree-three graph,
with only two degree-four vertices, no cubic subgraph, no cycles below nine,
and no edge cut of size at most four with both shores of order at least three.

All small edge cuts are enumerated exactly by orthogonality to a fundamental
cycle basis. Equal XORs of edge-label pairs cover every cut of weight four;
the lower weights are checked separately. Python standard library only.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations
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


def distances(graph, source, excluded_edge=None):
    distance = [-1] * len(graph)
    parent = [-1] * len(graph)
    distance[source] = 0
    todo = deque([source])
    while todo:
        u = todo.popleft()
        for v in sorted(graph[u]):
            if excluded_edge is not None and tuple(sorted((u, v))) == excluded_edge:
                continue
            if distance[v] == -1:
                distance[v] = distance[u] + 1
                parent[v] = u
                todo.append(v)
    return distance, parent


def components(graph, excluded_edges=frozenset()):
    unseen = set(range(len(graph)))
    out = []
    while unseen:
        root = min(unseen)
        component = {root}
        todo = [root]
        unseen.remove(root)
        while todo:
            u = todo.pop()
            for v in graph[u]:
                if tuple(sorted((u, v))) in excluded_edges:
                    continue
                if v in unseen:
                    unseen.remove(v)
                    component.add(v)
                    todo.append(v)
        out.append(sorted(component))
    return out


def girth_certificate(graph, edges):
    best = len(graph) + 1
    witness = None
    for edge in edges:
        u, v = edge
        dist, parent = distances(graph, u, edge)
        if dist[v] >= 0 and dist[v] + 1 < best:
            best = dist[v] + 1
            path = [v]
            while path[-1] != u:
                path.append(parent[path[-1]])
            path.reverse()
            witness = path + [u]
    return best, witness


def cycle_space_edge_labels(n, edges):
    """Column vectors of a full fundamental-cycle basis, as integer bitsets."""
    graph = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        graph[u].append((v, i))
        graph[v].append((u, i))
    parent = [-1] * n
    parent_edge = [-1] * n
    depth = [-1] * n
    depth[0] = 0
    todo = deque([0])
    tree = set()
    while todo:
        u = todo.popleft()
        for v, i in graph[u]:
            if depth[v] == -1:
                parent[v] = u
                parent_edge[v] = i
                depth[v] = depth[u] + 1
                tree.add(i)
                todo.append(v)
    assert min(depth) >= 0
    chords = [i for i in range(len(edges)) if i not in tree]
    labels = [0] * len(edges)
    for bit_index, chord in enumerate(chords):
        bit = 1 << bit_index
        labels[chord] ^= bit
        u, v = edges[chord]
        while u != v:
            if depth[u] < depth[v]:
                u, v = v, u
            labels[parent_edge[u]] ^= bit
            u = parent[u]
    assert len(chords) == len(edges) - n + 1
    return labels, chords


def all_small_cuts(n, edges):
    graph = adjacency(n, edges)
    labels, chords = cycle_space_edge_labels(n, edges)
    by_label = defaultdict(list)
    by_pair = defaultdict(list)
    cuts = set()
    for i, label in enumerate(labels):
        by_label[label].append(i)
        if label == 0:
            cuts.add((i,))
    for i, j in combinations(range(len(edges)), 2):
        value = labels[i] ^ labels[j]
        if value == 0:
            cuts.add((i, j))
        for k in by_label[value]:
            if k not in (i, j):
                cuts.add(tuple(sorted((i, j, k))))
        for a, b in by_pair[value]:
            if len({i, j, a, b}) == 4:
                cuts.add(tuple(sorted((i, j, a, b))))
        by_pair[value].append((i, j))
    records = []
    for cut in sorted(cuts, key=lambda x: (len(x), x)):
        removed = frozenset(edges[i] for i in cut)
        comps = components(graph, removed)
        assert len(comps) == 2, (cut, comps)
        shore = min(comps, key=lambda x: (len(x), x))
        inside = set(shore)
        actual = {i for i, (u, v) in enumerate(edges) if (u in inside) != (v in inside)}
        assert actual == set(cut)
        records.append({'edge_indices': cut, 'size': len(cut), 'smaller_shore': shore})
    return {
        'cycle_rank': len(chords),
        'fundamental_chord_indices': chords,
        'edge_cycle_signatures_hex': [hex(x) for x in labels],
        'cuts_by_size': dict(sorted(Counter(len(c) for c in cuts).items())),
        'nontrivial_small_cuts': [r for r in records if len(r['smaller_shore']) >= 3],
        'cuts': records,
    }


def peel_three_core(graph, removed_vertex=None, removed_edge=None):
    alive = set(range(len(graph)))
    if removed_vertex is not None:
        alive.remove(removed_vertex)
    degree = [0] * len(graph)
    for u in alive:
        degree[u] = sum(v in alive and tuple(sorted((u, v))) != removed_edge for v in graph[u])
    todo = deque(u for u in alive if degree[u] < 3)
    while todo:
        u = todo.popleft()
        if u not in alive:
            continue
        alive.remove(u)
        for v in graph[u]:
            if v in alive and tuple(sorted((u, v))) != removed_edge:
                degree[v] -= 1
                if degree[v] < 3:
                    todo.append(v)
    return sorted(alive)


def find_cycle(graph, length):
    bitadj = [sum(1 << v for v in neighbors) for neighbors in graph]
    for root in range(len(graph)):
        lower, _ = distances(graph, root)
        path = [root]

        def dfs(v, seen, remaining):
            if remaining == 1:
                return path + [root] if root in graph[v] else None
            if lower[v] > remaining:
                return None
            opts = bitadj[v] & ~seen
            # root is the least vertex of the represented cycle.
            opts &= ~((1 << (root + 1)) - 1)
            while opts:
                bit = opts & -opts
                opts ^= bit
                w = bit.bit_length() - 1
                path.append(w)
                answer = dfs(w, seen | bit, remaining - 1)
                if answer is not None:
                    return answer
                path.pop()
            return None

        answer = dfs(root, 1 << root, length)
        if answer is not None:
            return answer
    return None


def verify_cycle(graph, cycle, expected_length):
    assert cycle is not None and cycle[0] == cycle[-1]
    assert len(cycle) - 1 == expected_length
    assert len(set(cycle[:-1])) == expected_length
    assert all(v in graph[u] for u, v in zip(cycle, cycle[1:]))


def run():
    n = 90
    shifts = (17, -9, 37, -37, 9, -17)
    base_edges = {tuple(sorted((i, (i + 1) % n))) for i in range(n)}
    base_edges |= {tuple(sorted((i, (i + shifts[i % 6]) % n))) for i in range(n)}
    base_edges = tuple(sorted(base_edges))
    base = adjacency(n, base_edges)
    assert all(len(v) == 3 for v in base)
    base_girth, base_shortest = girth_certificate(base, base_edges)
    assert base_girth == 10
    base_cuts = all_small_cuts(n, base_edges)
    assert base_cuts['cuts_by_size'] == {3: 90, 4: 135}
    assert not base_cuts['nontrivial_small_cuts']

    removed = ((0, 1), (30, 31), (4, 5), (34, 35))
    assert len({v for e in removed for v in e}) == 8
    assert all(e in base_edges for e in removed)
    distances_matrix = [distances(base, u)[0] for u in range(n)]
    separation = lambda e, f: min(distances_matrix[u][v] for u in e for v in f)
    sep = [[separation(e, f) for f in removed] for e in removed]
    assert sep[0][1] == sep[2][3] == 7
    assert min(sep[i][j] for i in (0, 1) for j in (2, 3)) >= 3

    edges = set(base_edges) - set(removed)
    for hub, pair in enumerate((removed[:2], removed[2:]), n):
        for edge in pair:
            edges.update(tuple(sorted((u, hub))) for u in edge)
    edges = tuple(sorted(edges))
    graph = adjacency(n + 2, edges)
    degree = Counter(map(len, graph))
    assert degree == {3: 90, 4: 2}
    assert len(components(graph)) == 1
    cubic_core = adjacency(n, tuple(e for e in edges if max(e) < n))
    assert len(components(cubic_core)) == 1
    assert n + 1 not in graph[n]
    girth, shortest = girth_certificate(graph, edges)
    assert girth == 9
    cuts = all_small_cuts(n + 2, edges)
    assert cuts['cuts_by_size'] == {3: 90, 4: 133}
    assert not cuts['nontrivial_small_cuts']

    for vertex in range(n + 2):
        assert not peel_three_core(graph, removed_vertex=vertex), vertex
    for edge in edges:
        assert not peel_three_core(graph, removed_edge=edge), edge

    dyadic_cycle = find_cycle(graph, 16)
    verify_cycle(graph, dyadic_cycle, 16)
    verify_cycle(graph, shortest, 9)
    verify_cycle(base, base_shortest, 10)
    result = {
        'status': 'PASS',
        'scope': 'Structural control, NOT a dyadic-free counterexample; contains the recorded C16.',
        'base': {'order': n, 'size': len(base_edges), 'lcf_shifts': shifts, 'lcf_repetitions': 15,
                 'edges': base_edges, 'girth': base_girth, 'shortest_cycle': base_shortest,
                 'all_edge_cuts_of_size_at_most_four': base_cuts},
        'surgery': {'removed_edges': removed, 'edge_separations': sep,
                    'hub90_neighborhood': sorted(graph[90]), 'hub91_neighborhood': sorted(graph[91])},
        'control': {'order': n + 2, 'size': len(edges), 'edges': edges,
                    'degree_counts': dict(sorted(degree.items())), 'girth': girth,
                    'shortest_cycle': shortest, 'dyadic_cycle_16': dyadic_cycle,
                    'cubic_vertex_induced_graph_connected': True,
                    'high_vertices_independent': True,
                    'no_cubic_subgraph': 'Follows from the connected cubic-vertex closure lemma.',
                    'proper_subgraph_min_degree_three_critical': True,
                    'single_vertex_deletions_with_empty_three_core': n + 2,
                    'single_edge_deletions_with_empty_three_core': len(edges),
                    'all_edge_cuts_of_size_at_most_four': cuts},
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (HERE / 'mixed_core_obstruction.json').write_text(json.dumps(result, indent=2) + '\n')
    summary = {
        'status': result['status'],
        'scope': result['scope'],
        'base': {k: result['base'][k] for k in
                 ('order', 'size', 'girth', 'lcf_shifts', 'lcf_repetitions')},
        'surgery': result['surgery'],
        'control': {k: v for k, v in result['control'].items()
                    if k not in ('edges', 'all_edge_cuts_of_size_at_most_four')},
        'small_cut_counts': cuts['cuts_by_size'],
        'nontrivial_small_cut_count': len(cuts['nontrivial_small_cuts']),
        'source_sha256': result['source_sha256'],
        'full_receipt': 'mixed_core_obstruction.json',
    }
    (HERE / 'mixed_core_summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    return result


if __name__ == '__main__':
    r = run()
    print(json.dumps({'status': r['status'],
                      'base': {k: r['base'][k] for k in ('order', 'size', 'girth')},
                      'control': {k: v for k, v in r['control'].items()
                                  if k not in ('edges', 'all_edge_cuts_of_size_at_most_four')},
                      'small_cut_counts': r['control']['all_edge_cuts_of_size_at_most_four']['cuts_by_size']}, indent=2))
