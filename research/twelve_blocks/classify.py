"""Exact twelve-vertex intermediate-block classification, Python standard library.

Run from any directory. This enumerates shapes, not all ambient completions.
The JSON contains every normalized raw graph, cut witnesses, canonical
representatives, and explicit raw-to-representative bijections.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json
import time

ORDER = 12
KERNEL_ORDER = 6
FORBIDDEN = {1, 2, 3, 4, 8}


def connected(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    seen, todo = 1, 1
    while todo:
        low = todo & -todo
        todo ^= low
        v = low.bit_length() - 1
        new = adj[v] & ~seen
        seen |= new
        todo |= new
    return seen.bit_count() == n


def matrix(n, edges):
    out = [[0] * n for _ in range(n)]
    for u, v in edges:
        out[u][v] += 1
        out[v][u] += 1
    return out


def canonical(n, edges):
    """Exact individualization/refinement canonical form; also a vertex map.

    The matrix counts a loop twice on its diagonal. Refinement splits cells
    by neighbor multiplicities into all current cells. Every branch of one
    chosen nonsingleton cell is explored, so this is exact rather than a
    Weisfeiler-Lehman equality heuristic.
    """
    adj = matrix(n, edges)
    cells_by_key = defaultdict(list)
    for v in range(n):
        cells_by_key[(sum(adj[v]), adj[v][v])].append(v)
    initial = tuple(tuple(cells_by_key[k]) for k in sorted(cells_by_key))

    def refine(cells):
        while True:
            new = []
            for cell in cells:
                groups = defaultdict(list)
                for v in cell:
                    signature = tuple(sum(adj[v][w] for w in target) for target in cells)
                    groups[signature].append(v)
                new.extend(tuple(groups[k]) for k in sorted(groups))
            new = tuple(new)
            if len(new) == len(cells):
                return new
            cells = new

    def visit(cells):
        cells = refine(cells)
        if len(cells) == n:
            order = tuple(cell[0] for cell in cells)
            key = tuple(adj[order[i]][order[j]] for i in range(n) for j in range(i, n))
            return key, order
        _, idx = min((len(cell), i) for i, cell in enumerate(cells) if len(cell) > 1)
        cell = cells[idx]
        best = None
        for v in cell:
            rest = tuple(w for w in cell if w != v)
            branch = cells[:idx] + ((v,), rest) + cells[idx+1:]
            result = visit(branch)
            if best is None or result[0] < best[0]:
                best = result
        return best

    key, order = visit(initial)
    mapping = [None] * n
    for new, old in enumerate(order):
        mapping[old] = new
    result_edges = tuple(sorted(tuple(sorted((mapping[u], mapping[v]))) for u, v in edges))
    return key, result_edges, tuple(mapping)


def degree_allocations(total, caps):
    if not caps:
        if total == 0:
            yield ()
        return
    low = max(0, total-sum(caps[1:]))
    for x in range(low, min(total, caps[0])+1):
        for rest in degree_allocations(total-x, caps[1:]):
            yield (x,) + rest


def labelled_kernels(n=KERNEL_ORDER):
    """Cubic multigraphs by remaining-degree recursion, with no edge-count brute force."""
    def rows(i, remaining, edges):
        if i == n:
            if all(x == 0 for x in remaining):
                yield tuple(edges)
            return
        for loops in range(remaining[i]//2+1):
            need = remaining[i]-2*loops
            for allocation in degree_allocations(need, remaining[i+1:]):
                nxt = list(remaining)
                nxt[i] = 0
                added = [(i, i)] * loops
                for j, multiplicity in enumerate(allocation, i+1):
                    nxt[j] -= multiplicity
                    added.extend([(i, j)] * multiplicity)
                yield from rows(i+1, nxt, edges+added)
    yield from rows(0, [3]*n, [])


def bridge_edges(n, edges):
    return [i for i in range(len(edges)) if not connected(n, edges[:i]+edges[i+1:])]


def kernel_cycles(n, edges):
    """Every circuit, including loops and distinct-edge parallel two-circuits."""
    adj = [[] for _ in range(n)]
    masks = set()
    for i, (u, v) in enumerate(edges):
        if u == v:
            masks.add(1 << i)
        else:
            adj[u].append((v, i))
            adj[v].append((u, i))
    for root in range(n):
        def dfs(v, visited, used):
            for w, i in adj[v]:
                if used >> i & 1:
                    continue
                if w == root:
                    if used:
                        masks.add(used | (1 << i))
                elif w > root and not (visited >> w & 1):
                    dfs(w, visited | (1 << w), used | (1 << i))
        dfs(root, 1 << root, 0)
    return sorted(masks)


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total+1):
        for rest in compositions(total-x, parts-1):
            yield (x,)+rest


def expand_kernel(edges, lengths):
    n = KERNEL_ORDER
    out = []
    for (u, v), length in zip(edges, lengths):
        current = u
        for _ in range(length-1):
            out.append(tuple(sorted((current, n))))
            current = n
            n += 1
        out.append(tuple(sorted((current, v))))
    if any(u == v for u, v in out) or len(out) != len(set(out)):
        return None
    return n, tuple(sorted(out))


def simple_cycle_spectrum(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    counts = Counter()
    for root in range(n):
        path = [root]
        def dfs(v, seen):
            for w in adj[v]:
                if w == root:
                    if len(path) >= 3 and path[1] < path[-1]:
                        counts[len(path)] += 1
                elif w > root and not (seen >> w & 1):
                    path.append(w)
                    dfs(w, seen | (1 << w))
                    path.pop()
        dfs(root, 1 << root)
    return dict(sorted(counts.items()))


def cut_witness(n, edges):
    """Independent of kernel cycles: evaluate every induced subset by bitset DP."""
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    edge_counts = [0] * (1 << n)
    for mask in range(1, 1 << n):
        low = mask & -mask
        v = low.bit_length()-1
        rest = mask ^ low
        edge_counts[mask] = edge_counts[rest] + (adj[v] & rest).bit_count()
        size = mask.bit_count()
        boundary = 3*size-2*edge_counts[mask]
        if size >= 3 and boundary < 5:
            return {'vertices':[v for v in range(n) if mask >> v & 1],
                    'deficit':boundary, 'internal_edges':edge_counts[mask]}
    return None


def classify():
    started = time.monotonic()
    counts = Counter()
    kernel_reps = {}
    for edges in labelled_kernels():
        counts['labelled_cubic_multigraphs'] += 1
        if not connected(KERNEL_ORDER, edges):
            continue
        counts['connected_labelled_cubic_multigraphs'] += 1
        key, representative, _ = canonical(KERNEL_ORDER, edges)
        kernel_reps.setdefault(key, representative)
    kernels = []
    for index, edges in enumerate(sorted(kernel_reps.values()), 1):
        bridges = bridge_edges(KERNEL_ORDER, edges)
        cycles = kernel_cycles(KERNEL_ORDER, edges)
        kernels.append({'id':f'K6-{index:02d}', 'edges':edges, 'bridges':bridges,
                        'loop_count':sum(u == v for u, v in edges), 'cycle_masks':cycles,
                        'used_for_expansion':not bridges})
    counts['kernel_isomorphism_classes'] = len(kernels)
    counts['bridgeless_kernel_classes'] = sum(k['used_for_expansion'] for k in kernels)
    print('kernels',dict(counts),flush=True)

    cores = {}
    raw = {}
    per_kernel = {}
    for kernel in kernels:
        stats = Counter()
        per_kernel[kernel['id']] = stats
        if not kernel['used_for_expansion']:
            continue
        edges = kernel['edges']
        cycle_indices = [tuple(i for i in range(9) if mask >> i & 1) for mask in kernel['cycle_masks']]
        for k in (5, 6):
            for extras in compositions(k, 9):
                lengths = tuple(x+1 for x in extras)
                if any(edges[i] == edges[i+1] and lengths[i] > lengths[i+1] for i in range(8)):
                    continue
                stats['length_assignments_tested'] += 1
                if any(sum(lengths[i] for i in cycle) in FORBIDDEN for cycle in cycle_indices):
                    stats['weighted_cycle_rejected'] += 1
                    continue
                graph = expand_kernel(edges, lengths)
                assert graph is not None, (edges,lengths)
                n, expanded = graph
                provenance = {'core_order':n,'kernel_id':kernel['id'],'subdivision_lengths':lengths}
                cores.setdefault((n, expanded), provenance)
                stats[f'cycle_free_core_{n}'] += 1
                degree = Counter(v for uv in expanded for v in uv)
                parents = [None] if n == ORDER else [v for v in range(n) if degree[v] == 2]
                for parent in parents:
                    restored = expanded if parent is None else tuple(sorted(expanded + ((parent,n),)))
                    raw.setdefault(restored,{**provenance,'leaf_parent':parent})
        print(kernel['id'],dict(stats),flush=True)
    counts.update({'cycle_free_cores':len(cores),'raw_order12_graphs':len(raw)})
    counts.update({f'cycle_free_core_order_{n}':sum(key[0]==n for key in cores) for n in (11,12)})

    by_class = {}
    raw_records = []
    for edges, provenance in sorted(raw.items()):
        assert len(edges) == 15 and connected(ORDER,edges)
        spectrum = simple_cycle_spectrum(ORDER,edges)
        assert not ({3,4,8} & set(spectrum)), (edges,spectrum)
        witness = cut_witness(ORDER,edges)
        record = {'edges':edges,**provenance,'cut_pass':witness is None}
        if witness is not None:
            counts['cut_rejected'] += 1
            record['cut_witness'] = witness
        else:
            counts['cut_passed'] += 1
            key, representative, bijection = canonical(ORDER,edges)
            by_class.setdefault(key,{'edges':representative,'members':[]})['members'].append(len(raw_records))
            record['canonical_key'] = key
            record['to_representative'] = bijection
        raw_records.append(record)
    representatives = []
    for index,(key,data) in enumerate(sorted(by_class.items(),key=lambda item:item[1]['edges']),1):
        identity = f'B12-{index:02d}'
        edges = data['edges']
        degree = Counter(v for uv in edges for v in uv)
        representative = {'id':identity,'n':ORDER,'edges':edges,'degrees':[degree[v] for v in range(ORDER)],
            'degree_counts':dict(sorted(Counter(degree.values()).items())),
            'core_order':ORDER-sum(degree[v]==1 for v in range(ORDER)),
            'cycle_spectrum':simple_cycle_spectrum(ORDER,edges),'raw_graph_count':len(data['members']),
            'kernel_ids':sorted({raw_records[i]['kernel_id'] for i in data['members']})}
        representatives.append(representative)
        for i in data['members']:
            raw_records[i].pop('canonical_key')
            raw_records[i]['representative_id'] = identity
    counts['isomorphism_classes'] = len(representatives)
    counts.update({f'isomorphism_classes_core_{n}':sum(r['core_order']==n for r in representatives) for n in (11,12)})
    return {'status':'PASS','order':ORDER,'edge_count':15,'kernel_order':KERNEL_ORDER,
        'hypotheses':['connected simple','internal degrees 1..3','no cycles of lengths 3,4,8',
                      '3|A|-2e(A)>=5 for every |A|>=3'],
        'structural_pruning':{'outside_2_core_at_most':1,'core_bridgeless':True,
                             'subdivision_counts':[5,6]},
        'counts':dict(counts),'per_kernel_counts':{k:dict(v) for k,v in per_kernel.items()},
        'kernels':kernels,'representatives':representatives,'raw_graphs':raw_records,
        'elapsed_seconds':round(time.monotonic()-started,6)}


if __name__ == '__main__':
    result = classify()
    directory = Path(__file__).resolve().parent
    output = directory/'classification.json'
    output.write_text(json.dumps(result,indent=2)+'\n')
    (directory/'representatives.json').write_text(json.dumps({'order':ORDER,'representatives':result['representatives']},indent=2)+'\n')
    print(json.dumps({'status':result['status'],'counts':result['counts'],'elapsed_seconds':result['elapsed_seconds'],
                      'output':str(output)},indent=2),flush=True)
