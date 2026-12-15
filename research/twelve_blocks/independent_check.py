"""Independent audit of twelve-vertex intermediate blocks (standard library).

This does not import the primary classifier.  Independent constructions:
  * cubic multigraphs from simple supports and perfect matchings;
  * biconnected subcubic cores from exactly three open-ear additions;
  * isomorphism by all permutations of the <=6 branch vertices and exact
    suppressed-path lengths, rather than individualization/refinement;
  * forbidden C8 via two internally disjoint four-edge paths;
  * full simple-cycle spectra via even edge subsets, rather than cycle DFS.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path
import time


def bits(mask):
    while mask:
        bit = mask & -mask
        mask ^= bit
        yield bit.bit_length() - 1


def adjacency(n, edges):
    adj = [0] * n
    seen = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        edge = tuple(sorted((u, v)))
        assert edge not in seen
        seen.add(edge)
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return tuple(adj)


def edge_list(adj):
    return tuple((u, v) for u, a in enumerate(adj) for v in bits(a) if u < v)


def connected(adj, mask=None):
    if mask is None:
        mask = (1 << len(adj)) - 1
    if not mask:
        return False
    first = mask & -mask
    todo = seen = first
    while todo:
        v = (todo & -todo).bit_length() - 1
        todo &= todo - 1
        new = adj[v] & mask & ~seen
        seen |= new
        todo |= new
    return seen == mask


def no_forbidden_cycle(adj):
    n = len(adj)
    for u in range(n):
        for v in range(u + 1, n):
            common = adj[u] & adj[v]
            if (adj[u] >> v & 1) and common:
                return False
            if common.bit_count() >= 2:
                return False
    # An eight-cycle is exactly two internally vertex-disjoint four-edge
    # paths between some opposite pair.  Internal masks contain 3 vertices.
    for source in range(n):
        interiors = {}
        todo = [(source, 1 << source, 0)]
        while todo:
            v, seen, length = todo.pop()
            if length == 4:
                if v <= source:
                    continue
                inside = seen & ~(1 << source) & ~(1 << v)
                old = interiors.setdefault(v, [])
                if any(not (inside & other) for other in old):
                    return False
                old.append(inside)
                continue
            for w in bits(adj[v] & ~seen):
                todo.append((w, seen | (1 << w), length + 1))
    return True


def cut_ok(adj):
    n = len(adj)
    edge_counts = [0] * (1 << n)
    for mask in range(1, 1 << n):
        low = mask & -mask
        v = low.bit_length() - 1
        rest = mask ^ low
        edge_counts[mask] = edge_counts[rest] + (adj[v] & rest).bit_count()
        if mask.bit_count() >= 3 and 3 * mask.bit_count() - 2 * edge_counts[mask] < 5:
            return False
    return True


def peel_core(adj):
    active = (1 << len(adj)) - 1
    while True:
        doomed = sum(1 << v for v in bits(active)
                     if (adj[v] & active).bit_count() < 2)
        if not doomed:
            break
        active &= ~doomed
    vertices = list(bits(active))
    index = {v: i for i, v in enumerate(vertices)}
    core = tuple(sum(1 << index[w] for w in bits(adj[v] & active))
                 for v in vertices)
    return core, vertices


def core_code(adj, attachment=None):
    """Exact graph-isomorphism key using all branch-vertex permutations.

    attachment, if supplied, marks the core degree-two vertex carrying one
    additional pendant leaf.  Its exact position on its chain is preserved.
    """
    n = len(adj)
    assert connected(adj) and all(2 <= a.bit_count() <= 3 for a in adj)
    branch = [v for v, a in enumerate(adj) if a.bit_count() == 3]
    if not branch:
        return (n, 0, ())  # A single cycle; all one-leaf attachments equivalent.
    assert len(branch) <= 6
    branch_set = set(branch)
    used = set()
    paths = []
    for u in branch:
        for v in bits(adj[u]):
            if tuple(sorted((u, v))) in used:
                continue
            path = [u, v]
            used.add(tuple(sorted((u, v))))
            while path[-1] not in branch_set:
                candidates = adj[path[-1]] & ~(1 << path[-2])
                assert candidates.bit_count() == 1
                w = candidates.bit_length() - 1
                used.add(tuple(sorted((path[-1], w))))
                path.append(w)
            mark = path.index(attachment) if attachment in path else -1
            paths.append((path[0], path[-1], len(path) - 1, mark))
    assert len(used) == sum(a.bit_count() for a in adj) // 2
    index = {v: i for i, v in enumerate(branch)}
    best = None
    for labels in permutations(range(len(branch))):
        code = []
        for u, v, length, mark in paths:
            a, b = labels[index[u]], labels[index[v]]
            if a > b:
                a, b = b, a
                if mark >= 0:
                    mark = length - mark
            elif a == b and mark >= 0:
                mark = min(mark, length - mark)
            code.append((a, b, length, mark))
        code = tuple(sorted(code))
        if best is None or code < best:
            best = code
    return (n, len(branch), best)


def block_code(adj):
    core, old_vertices = peel_core(adj)
    removed = sorted(set(range(len(adj))) - set(old_vertices))
    assert len(removed) <= 1
    attachment = None
    if removed:
        leaf = removed[0]
        assert adj[leaf].bit_count() == 1
        attachment = old_vertices.index(adj[leaf].bit_length() - 1)
    return (len(adj), len(removed), core_code(core, attachment))


def perfect_matchings(vertices, adj):
    if not vertices:
        yield ()
        return
    u, *others = vertices
    for v in others:
        if adj[u] >> v & 1:
            for rest in perfect_matchings([w for w in others if w != v], adj):
                yield ((u, v),) + rest


def independent_multigraphs(n=6):
    """All labelled cubic multigraphs, via their simple support graph.

    Support degree 3: all incident edges simple.  Support degree 2: exactly
    one doubled edge, so these vertices must form a matching.  Support degree
    1: one loop, unless its component is a single triple edge on two vertices.
    """
    universe = list(combinations(range(n), 2))
    for mask in range(1 << len(universe)):
        support_edges = [e for i, e in enumerate(universe) if mask >> i & 1]
        adj = adjacency(n, support_edges)
        deg = [a.bit_count() for a in adj]
        if any(d == 0 or d > 3 for d in deg):
            continue
        doubles = [v for v, d in enumerate(deg) if d == 2]
        if len(doubles) % 2:
            continue
        isolated_pairs = [(u, v) for u, v in support_edges if deg[u] == deg[v] == 1]
        paired = {v for e in isolated_pairs for v in e}
        mandatory_loops = [(v, v) for v, d in enumerate(deg) if d == 1 and v not in paired]
        for matching in perfect_matchings(doubles, adj):
            for choices in range(1 << len(isolated_pairs)):
                edges = list(support_edges) + mandatory_loops + list(matching)
                for i, (u, v) in enumerate(isolated_pairs):
                    if choices >> i & 1:
                        edges.extend(((u, v), (u, v)))
                    else:
                        edges.extend(((u, u), (v, v)))
                edges = tuple(sorted(edges))
                assert Counter(v for e in edges for v in e) == dict.fromkeys(range(n), 3)
                yield edges, connected(adj)


PERMS6 = tuple(permutations(range(6)))


def multi_code(edges):
    return min(tuple(sorted(tuple(sorted((p[u], p[v]))) for u, v in edges))
               for p in PERMS6)


def multigraph_connected(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    return connected(adj)


def multigraph_bridges(n, edges):
    return [i for i in range(len(edges))
            if not multigraph_connected(n, edges[:i] + edges[i + 1:])]


def cycle_masks_from_edge_subsets(n, edges):
    """Every connected, nonempty, 2-regular edge subset, counted once."""
    out = []
    for mask in range(1, 1 << len(edges)):
        degrees = [0] * n
        adj = [0] * n
        active = 0
        valid = True
        for i in bits(mask):
            u, v = edges[i]
            degrees[u] += 1
            degrees[v] += 1
            if degrees[u] > 2 or degrees[v] > 2:
                valid = False
                break
            adj[u] |= 1 << v
            adj[v] |= 1 << u
            active |= (1 << u) | (1 << v)
        if valid and all(d in (0, 2) for d in degrees) and connected(adj, active):
            out.append(mask)
    return out


def ear_cores():
    """Independent complete generation: start a cycle, add exactly 3 ears."""
    current = {}
    for n in (5, 6, 7, 9, 10, 11, 12):
        adj = adjacency(n, [(i, (i + 1) % n) for i in range(n)])
        current[core_code(adj)] = adj
    levels = []
    for stage in range(1, 4):
        next_level = {}
        tried = cycle_passed = 0
        for adj in current.values():
            n = len(adj)
            free = [v for v, a in enumerate(adj) if a.bit_count() == 2]
            edges = edge_list(adj)
            for u, v in combinations(free, 2):
                for internal in range(13 - n):
                    if internal == 0 and adj[u] >> v & 1:
                        continue
                    tried += 1
                    path = [u] + list(range(n, n + internal)) + [v]
                    new_edges = edges + tuple(zip(path, path[1:]))
                    new = adjacency(n + internal, new_edges)
                    if not no_forbidden_cycle(new):
                        continue
                    cycle_passed += 1
                    next_level.setdefault(core_code(new), new)
        levels.append(dict(ears=stage, tried=tried, cycle_passed=cycle_passed,
                           classes=len(next_level),
                           order_counts=dict(sorted(Counter(len(a) for a in next_level.values()).items()))))
        print(json.dumps({'ear_level': levels[-1]}), flush=True)
        current = next_level
    # Cut pruning deliberately occurs only at the final stage.  Orders below
    # eleven cannot pass the full-core deficit bound, but are not pre-excluded.
    final = {key: adj for key, adj in current.items()
             if len(adj) in (11, 12) and cut_ok(adj)}
    return final, levels


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--classification', type=Path,
                        default=Path(__file__).with_name('classification.json'))
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).with_name('independent_report.json'))
    args = parser.parse_args()
    started = time.monotonic()
    data = json.loads(args.classification.read_text())
    report = {'status': 'independent written-proof-and-finite-certificate audit'}

    all_labelled = connected_labelled = 0
    kernel_codes = set()
    for edges, is_connected in independent_multigraphs():
        all_labelled += 1
        if is_connected:
            connected_labelled += 1
            kernel_codes.add(multi_code(edges))
    claimed_kernel_codes = {multi_code(tuple(map(tuple, k['edges']))) for k in data['kernels']}
    assert kernel_codes == claimed_kernel_codes
    kernel_checks = []
    for kernel in data['kernels']:
        edges = tuple(map(tuple, kernel['edges']))
        bridges = multigraph_bridges(6, edges)
        cycles = cycle_masks_from_edge_subsets(6, edges)
        assert bridges == kernel['bridges']
        assert set(cycles) == set(kernel['cycle_masks'])
        kernel_checks.append(dict(id=kernel['id'], bridges=bridges,
                                  cycles=len(cycles)))
    report['kernel_enumeration'] = dict(labelled=all_labelled,
        connected_labelled=connected_labelled, classes=len(kernel_codes),
        bridgeless=sum(not k['bridges'] for k in kernel_checks))
    assert all_labelled == data['counts']['labelled_cubic_multigraphs']
    assert connected_labelled == data['counts']['connected_labelled_cubic_multigraphs']
    print(json.dumps({'kernel_enumeration': report['kernel_enumeration']}), flush=True)

    reps = {r['id']: adjacency(12, r['edges']) for r in data['representatives']}
    codes = {name: block_code(adj) for name, adj in reps.items()}
    assert len(set(codes.values())) == len(reps)
    cycle_checks = []
    for entry in data['representatives']:
        adj = reps[entry['id']]
        assert connected(adj) and no_forbidden_cycle(adj) and cut_ok(adj)
        assert sum(a.bit_count() for a in adj) == 30
        core, vertices = peel_core(adj)
        assert len(core) == entry['core_order']
        assert all(connected(core, ((1 << len(core)) - 1) ^ (1 << v))
                   for v in range(len(core)))
        masks = cycle_masks_from_edge_subsets(12, tuple(map(tuple, entry['edges'])))
        spectrum = dict(sorted(Counter(m.bit_count() for m in masks).items()))
        assert spectrum == {int(k): v for k, v in entry['cycle_spectrum'].items()}
        cycle_checks.append(dict(id=entry['id'], cycle_spectrum=spectrum,
                                 cycle_edge_masks=masks))
    raw_counts = Counter()
    for entry in data['raw_graphs']:
        adj = adjacency(12, entry['edges'])
        assert connected(adj) and no_forbidden_cycle(adj) and cut_ok(adj)
        assert all(1 <= a.bit_count() <= 3 for a in adj)
        assert sum(a.bit_count() for a in adj) == 30
        core, vertices = peel_core(adj)
        assert len(core) == entry['core_order']
        assert block_code(adj) == codes[entry['representative_id']]
        mapping = entry['to_representative']
        assert sorted(mapping) == list(range(12))
        image = {tuple(sorted((mapping[u], mapping[v]))) for u, v in edge_list(adj)}
        assert image == set(edge_list(reps[entry['representative_id']]))
        raw_counts[entry['representative_id']] += 1
    for entry in data['representatives']:
        assert raw_counts[entry['id']] == entry['raw_graph_count']
    report['raw_graphs_checked'] = len(data['raw_graphs'])
    report['representatives_checked'] = len(reps)
    report['representative_cycles'] = cycle_checks

    cores, levels = ear_cores()
    ear_blocks = {}
    core_order_counts = Counter()
    for key, core in cores.items():
        core_order_counts[len(core)] += 1
        if len(core) == 12:
            ear_blocks[block_code(core)] = core
        else:
            assert len(core) == 11
            for v, a in enumerate(core):
                if a.bit_count() == 2:
                    block = adjacency(12, edge_list(core) + ((v, 11),))
                    if no_forbidden_cycle(block) and cut_ok(block):
                        ear_blocks.setdefault(block_code(block), block)
    assert set(ear_blocks) == set(codes.values()), {
        'ear_only': len(set(ear_blocks) - set(codes.values())),
        'primary_only': len(set(codes.values()) - set(ear_blocks))}
    report['ear_levels'] = levels
    report['ear_core_order_counts'] = dict(sorted(core_order_counts.items()))
    report['ear_block_classes'] = len(ear_blocks)
    report['ear_and_primary_exact_sets_agree'] = True
    report['elapsed_seconds'] = time.monotonic() - started
    args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'result': 'PASS', 'ear_core_order_counts': report['ear_core_order_counts'],
                      'ear_block_classes': len(ear_blocks),
                      'elapsed_seconds': report['elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()
