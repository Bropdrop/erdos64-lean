#!/usr/bin/env python3
"""Exact corroboration of the written small-quotient graph lemmas."""
from itertools import combinations
from pathlib import Path
import hashlib
import json


def square_pair_coverage(adj):
    n = len(adj)
    covered = set()
    for a, b, c, d in combinations(range(n), 4):
        for order in ((a, b, c, d), (a, b, d, c), (a, c, b, d)):
            if all(adj[u] & (1 << v) for u, v in zip(order, order[1:] + order[:1])):
                covered.update(combinations((a, b, c, d), 2))
                break
    return covered


def enumerate_small_graphs():
    receipts = []
    for n in (4, 5, 6):
        edges = list(combinations(range(n), 2))
        graphs = pairs = 0
        for mask in range(1 << len(edges)):
            if 2 * mask.bit_count() < 3 * n:
                continue
            adj = [0] * n
            for i, (u, v) in enumerate(edges):
                if mask & (1 << i):
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            if min(x.bit_count() for x in adj) < 3:
                continue
            graphs += 1
            covered = square_pair_coverage(adj)
            assert covered == set(edges), (n, mask, set(edges) - covered)
            pairs += len(edges)
        receipts.append({'order': n, 'graphs': graphs, 'prescribed_pairs': pairs})
    assert [r['graphs'] for r in receipts] == [1, 26, 1858]
    return receipts


def enumerate_cubic_eight():
    n = 8
    adj = [0] * n
    deg = [0] * n
    total = square_free = 0

    def visit(v):
        nonlocal total, square_free
        if v == n:
            assert all(d == 3 for d in deg)
            total += 1
            # A C4 exists exactly when two vertices share at least two neighbors.
            has_square = any((adj[u] & adj[w]).bit_count() >= 2
                             for u in range(n) for w in range(u + 1, n))
            square_free += not has_square
            assert has_square, adj
            return
        needed = 3 - deg[v]
        choices = [w for w in range(v + 1, n) if deg[w] < 3]
        for neighbors in combinations(choices, needed):
            for w in neighbors:
                adj[v] |= 1 << w
                adj[w] |= 1 << v
                deg[w] += 1
            deg[v] += needed
            # Necessary remaining-capacity pruning only; every completion is retained.
            feasible = all(3 - deg[w] <= sum(deg[z] < 3 for z in range(v + 1, n)
                                            if z != w and not (adj[w] & (1 << z)))
                           for w in range(v + 1, n))
            if feasible:
                visit(v + 1)
            deg[v] -= needed
            for w in neighbors:
                adj[v] ^= 1 << w
                adj[w] ^= 1 << v
                deg[w] -= 1

    visit(0)
    assert total == 19355 and square_free == 0
    return {'order': n, 'labeled_cubic_graphs': total, 'C4_free_graphs': square_free}


def main():
    small = enumerate_small_graphs()
    result = {'status': 'PASS', 'small_graphs': small,
              'total_small_graphs': sum(r['graphs'] for r in small),
              'total_prescribed_pairs': sum(r['prescribed_pairs'] for r in small),
              'cubic_eight': enumerate_cubic_eight(),
              'scope': 'Finite corroboration; all-order conclusions use the written proofs',
              'verifier_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(__file__).with_name('small_quotients_check.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
