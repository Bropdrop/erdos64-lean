"""Exact prefix spectra plus the three-terminal Steiner bound.

Uses packet-090 templates and exact transfer; new metric optimization and
complete size-history bookkeeping. All sizes per signature are retained.
"""
from pathlib import Path
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    'transfer090', ROOT / 'research/independent090/verify.py')
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)


def minimum_tripod_sum(state):
    """Positive tree distances have triangle inequalities and even sum.

    All forbidden lengths are <=16, so (17,17,18) supplies a feasible
    relaxation. Checking even sums through 52 finds the global minimum.
    Zero length of one arm is allowed (a terminal can be internal).
    """
    forbidden = []
    for spectrum in state[1:]:
        forbidden.append({power - length
                          for power in (4, 8, 16)
                          for length in range(17)
                          if spectrum >> length & 1 and power > length})
    for total in range(4, 53, 2):
        for a in range(1, total // 2 + 1):
            if a in forbidden[0]:
                continue
            for b in range(1, total // 2 + 1):
                c = total - a - b
                if (1 <= c <= total // 2 and
                        b not in forbidden[1] and c not in forbidden[2]):
                    return total, (a, b, c)
    raise AssertionError('The admissible triple (17,17,18) was missed')


def run():
    signatures = {}
    raw = 0
    for name, bypass, flag, n, edges in t.templates(8):
        raw += 1
        D = tuple(t.paths(n, edges, a, b) for a, b in t.P)
        E = tuple(t.paths(n, edges, a+3, b+3) for a, b in t.P)
        F = tuple(tuple(t.paths(n, edges, a+3, b+3, p)
                        for p in t.P) for a, b in t.P)
        signatures.setdefault((bypass, flag, D, E, F), set()).add(n-6)
    assert raw == 597 and len(signatures) == 324
    states = {(-1, 0, 0, 0): {0}}
    rows = [{'small_block_count': 0, 'minimum_completed_order': 10,
             'small_run_order': 0, 'following_block_bound': 10}]
    total_tested = total_accepted = total_states = 0
    for depth in range(1, 10):
        nxt = {}
        tested = accepted = 0
        for state, orders in states.items():
            for signature, sizes in signatures.items():
                if signature[0] >= 0 and signature[0] == state[0]:
                    continue
                tested += 1
                out = t.step(state, signature)
                if out is None:
                    continue
                accepted += 1
                nxt.setdefault(t.canon(out), set()).update(
                    old + size for old in orders for size in sizes)
        states = nxt
        total_tested += tested
        total_accepted += accepted
        total_states += len(states)
        candidates = []
        for state, orders in states.items():
            steiner_sum, triple = minimum_tripod_sum(state)
            # The successor is not a small block (N>=10), and has D=6.
            needed = max(10, steiner_sum - 2)
            shortest_lower_bounds = []
            for spectrum in state[1:]:
                forbidden = {power-length for power in (4, 8, 16)
                             for length in range(17)
                             if spectrum >> length & 1 and power > length}
                shortest_lower_bounds.append(next(d for d in range(1, 18)
                                                   if d not in forbidden))
            if all(a >= b for a, b in zip(sorted(shortest_lower_bounds), (7, 8, 9))):
                # Section 8 excludes equality at N=22, allowing degree-one
                # input terminals; no extra finite graph enumeration is used.
                needed = max(needed, 24)
            assert all(order <= 16 for order in orders)
            candidates.append((min(orders) + needed, min(orders), needed,
                               steiner_sum, triple, state))
        row = {'small_block_count': depth, 'tested': tested,
               'accepted': accepted, 'states': len(states)}
        if candidates:
            best = min(candidates)
            row.update(minimum_completed_order=best[0], small_run_order=best[1],
                       following_block_bound=best[2],
                       minimum_steiner_pair_sum=best[3],
                       minimizing_tree_metric=best[4], minimizing_state=best[5])
        rows.append(row)
    assert not states
    assert (total_tested, total_accepted, total_states) == (115181, 1376, 355)
    assert [r['minimum_completed_order'] for r in rows[:-1]] == [10,12,14,16,18,20,22,30,40]
    assert all(7*r['minimum_completed_order'] >= 22*(r['small_block_count']+1)
               for r in rows[:-1])
    return {'raw_templates': raw, 'transfer_signatures': len(signatures),
            'total_tested': total_tested, 'total_accepted': total_accepted,
            'total_nonempty_states': total_states, 'rows': rows,
            'scope': 'conditional packet-086 chain; analytic Steiner lemma plus exact finite prefix transfer'}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
