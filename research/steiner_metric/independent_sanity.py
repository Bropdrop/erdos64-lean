"""Independent small labelled-graph sanity check for the Steiner inequality.

No dependency on packet090's graph templates or the proposed proof's local
contact-pattern enumeration. Enumerates all labelled graphs through order 7,
pruning only maximum degree 3 and the creation of triangles/four-cycles.
For each connected graph and eligible terminal triple, independently computes
the minimum connected vertex set and hence the exact three-terminal tree size.
"""
from itertools import combinations
import json


def connected(mask, adj):
    if not mask:
        return False
    seen = mask & -mask
    todo = seen
    while todo:
        bit = todo & -todo
        todo ^= bit
        v = bit.bit_length() - 1
        new = adj[v] & mask & ~seen
        seen |= new
        todo |= new
    return seen == mask


def check_order(n):
    adj = [0] * n
    edges = list(combinations(range(n), 2))
    totals = dict(order=n, connected_graphs=0, terminal_triples=0,
                  equality_triples=0, cyclic_graphs=0)

    def finish():
        full = (1 << n) - 1
        if not connected(full, adj):
            return
        totals['connected_graphs'] += 1
        degrees = [a.bit_count() for a in adj]
        m = sum(degrees) // 2
        totals['cyclic_graphs'] += int(m >= n)
        deficit = 3 * n - 2 * m
        available = [i for i, d in enumerate(degrees) if d <= 2]
        # Every optimal connected subgraph can be replaced by a spanning
        # tree on the same vertices, so tau=min_connected_set_order-1.
        connected_sets = [mask for mask in range(1, full + 1)
                          if connected(mask, adj)]
        connected_sets.sort(key=int.bit_count)
        for terminals in combinations(available, 3):
            terminal_mask = sum(1 << v for v in terminals)
            minimum = next(mask for mask in connected_sets
                           if mask & terminal_mask == terminal_mask)
            tau = minimum.bit_count() - 1
            totals['terminal_triples'] += 1
            assert n + deficit >= 2 * tau + 4, (n, adj, terminals, tau)
            totals['equality_triples'] += int(n + deficit == 2 * tau + 4)

    def generate(i):
        if i == len(edges):
            finish()
            return
        u, v = edges[i]
        generate(i + 1)
        if adj[u].bit_count() >= 3 or adj[v].bit_count() >= 3:
            return
        if adj[u] & adj[v]:
            return  # Newly formed triangle.
        bits = adj[u]
        while bits:
            bit = bits & -bits
            bits ^= bit
            if adj[bit.bit_length() - 1] & adj[v]:
                return  # Newly formed four-cycle.
        adj[u] |= 1 << v
        adj[v] |= 1 << u
        generate(i + 1)
        adj[u] ^= 1 << v
        adj[v] ^= 1 << u

    generate(0)
    return totals


if __name__ == '__main__':
    for order in range(3, 8):
        print(json.dumps(check_order(order)), flush=True)
