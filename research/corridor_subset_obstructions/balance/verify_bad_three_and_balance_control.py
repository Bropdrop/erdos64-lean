#!/usr/bin/env python3
"""Exact local checks and a 30-vertex saturated balance control.

Standard library only. This is a finite certificate, not a proof of the
unrestricted conjecture or a replacement for the cited corridor theorem.
"""

from collections import Counter, deque
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path


def adjacent(i, j):
    return (i - j) % 5 in (1, 4)


def check_bad_three():
    checked = 0
    bad = 0
    for ports in combinations(range(5), 3):
        for neighbors in product(range(3), repeat=3):
            if max(Counter(neighbors).values()) > 2:
                continue
            checked += 1
            assignment = dict(zip(ports, neighbors))
            admissible = any(
                adjacent(i, j) and assignment[i] != assignment[j]
                for i, j in combinations(ports, 2)
            )
            if admissible:
                continue
            bad += 1
            pairs = [(i, j) for i, j in combinations(ports, 2)
                     if adjacent(i, j)]
            assert len(pairs) == 1
            i, j = pairs[0]
            k = next(k for k in ports if k not in (i, j))
            assert assignment[i] == assignment[j] != assignment[k]
            for unused in set(range(5)) - set(ports):
                choices = {assignment[z] for z in ports if adjacent(unused, z)}
                assert choices == {assignment[i], assignment[k]}

    endpoint_pairs = 0
    for left, right in product(combinations(range(4), 2), repeat=2):
        endpoint_pairs += 1
        assert any(x != y for x in left for y in right)

    matching_checks = 0
    for n in range(1, 13):
        for kind in ("path", "cycle"):
            if kind == "cycle" and n < 3:
                continue
            edges = [(i, i + 1) for i in range(n - 1)]
            if kind == "cycle":
                edges.append((n - 1, 0))
            neighbors = [set() for _ in range(n)]
            for u, v in edges:
                neighbors[u].add(v)
                neighbors[v].add(u)

            @lru_cache(None)
            def maximum(mask):
                if not mask:
                    return 0
                low = mask & -mask
                u = low.bit_length() - 1
                remaining = mask ^ low
                result = maximum(remaining)
                for v in neighbors[u]:
                    if remaining & (1 << v):
                        result = max(result, 1 + maximum(remaining ^ (1 << v)))
                return result

            assert maximum((1 << n) - 1) == n // 2
            matching_checks += 1

    assert (checked, bad, endpoint_pairs, matching_checks) == (240, 30, 36, 22)
    return {
        "three_port_assignments": checked,
        "bad_three_assignments": bad,
        "good_three_assignments": checked - bad,
        "two_endpoint_choice_checks": endpoint_pairs,
        "path_and_cycle_matching_checks": matching_checks,
        "matching_test_maximum_order": 12,
    }


def actual_cycles(adjacency, maximum):
    cycles = []
    for start in range(len(adjacency)):
        def visit(path, used):
            u = path[-1]
            for v in adjacency[u]:
                if v == start:
                    if len(path) >= 3 and path[1] < path[-1]:
                        cycles.append(tuple(path))
                elif v > start and v not in used and len(path) < maximum:
                    visit(path + [v], used | {v})
        visit([start], {start})
    return cycles


def check_control():
    # Infinity is represented by 5. The arithmetic labels are 0,...,4.
    faces = {frozenset((5, i, (i + 1) % 5)) for i in range(5)}
    faces |= {frozenset((i, (i + 1) % 5, (i + 3) % 5)) for i in range(5)}
    assert len(faces) == 10
    ports = [(v, w) for v in range(6) for w in range(6) if v != w]
    vertex = {p: i for i, p in enumerate(ports)}
    adjacency = [set() for _ in ports]
    internal = [set() for _ in ports]

    def add(u, v, is_internal=False):
        assert u != v
        assert v not in adjacency[u]
        adjacency[u].add(v)
        adjacency[v].add(u)
        if is_internal:
            internal[u].add(v)
            internal[v].add(u)

    for v in range(6):
        neighbors = [w for w in range(6) if w != v]
        for x, y in combinations(neighbors, 2):
            if frozenset((v, x, y)) in faces:
                add(vertex[v, x], vertex[v, y], True)
    for v, w in combinations(range(6), 2):
        add(vertex[v, w], vertex[w, v])

    assert len(adjacency) == 30
    assert all(len(N) == 3 for N in adjacency)
    assert all(len(N) == 2 for N in internal)
    reached = {0}
    todo = deque([0])
    while todo:
        u = todo.popleft()
        for v in adjacency[u] - reached:
            reached.add(v)
            todo.append(v)
    assert len(reached) == 30

    # An induced simple 2-regular graph on five vertices is necessarily C5.
    blocks = [{vertex[v, w] for w in range(6) if w != v} for v in range(6)]
    for block in blocks:
        assert all(len(internal[u] & block) == 2 for u in block)
        assert sum(len(adjacency[u] & block) for u in block) == 10

    profiles = Counter()
    balanced = []
    quotient_cycles = []
    for length in range(3, 7):
        for subset in combinations(range(6), length):
            for tail in permutations(subset[1:]):
                cycle = (subset[0],) + tail
                if cycle[1] > cycle[-1]:
                    continue
                e = sum(frozenset((cycle[i - 1], cycle[i],
                                   cycle[(i + 1) % length])) in faces
                        for i in range(length))
                f = length - e
                profiles[length, e, f] += 1
                quotient_cycles.append(cycle)
                if f >= 2 and e >= 2 * f:
                    balanced.append(cycle)
    expected = {
        (3, 3, 0): 10, (3, 0, 3): 10, (4, 2, 2): 45,
        (5, 5, 0): 6, (5, 3, 2): 30, (5, 2, 3): 30,
        (5, 0, 5): 6, (6, 3, 3): 60,
    }
    assert profiles == expected
    assert len(quotient_cycles) == 197
    assert balanced == []

    short_cycles = actual_cycles(adjacency, 8)
    short_counts = Counter(map(len, short_cycles))
    assert short_counts == {5: 6, 6: 10}
    assert {frozenset(c) for c in short_cycles if len(c) == 5} == {
        frozenset(block) for block in blocks}

    quotient_witness = (0, 1, 2, 3)
    witness = []
    for i, v in enumerate(quotient_witness):
        prev = quotient_witness[i - 1]
        nxt = quotient_witness[(i + 1) % 4]
        start, finish = vertex[v, prev], vertex[v, nxt]
        paths = []

        def extend(path):
            if path[-1] == finish:
                paths.append(path)
                return
            for w in internal[path[-1]]:
                if w not in path:
                    extend(path + [w])
        extend([start])
        is_e = frozenset((prev, v, nxt)) in faces
        desired_edges = 4 if is_e else 2
        choices = [p for p in paths if len(p) - 1 == desired_edges]
        assert len(choices) == 1
        witness.extend(choices[0])
    assert len(witness) == len(set(witness)) == 16
    assert all(witness[(i + 1) % 16] in adjacency[u]
               for i, u in enumerate(witness))

    edge_bytes = "".join(f"{u} {v}\n" for u in range(30)
                         for v in sorted(adjacency[u]) if u < v).encode()
    return {
        "vertices": 30,
        "edges": sum(map(len, adjacency)) // 2,
        "cubic": True,
        "connected": True,
        "spanning_induced_pentagons": 6,
        "theta_blocks": 0,
        "quotient_simple_cycles": 197,
        "quotient_profile_counts": [
            {"length": m, "E": e, "F": f, "count": count}
            for (m, e, f), count in sorted(profiles.items())],
        "cycles_with_f_at_least_two_and_e_at_least_two_f": 0,
        "actual_host_cycle_counts_through_eight": {
            str(k): short_counts[k] for k in range(3, 9)},
        "C16_vertex_ids": witness,
        "C16_port_labels": [ports[v] for v in witness],
        "C16_quotient": quotient_witness,
        "port_map": [{"vertex": i, "block": v, "neighbor": w}
                     for i, (v, w) in enumerate(ports)],
        "adjacency": [sorted(N) for N in adjacency],
        "edge_list_sha256": sha256(edge_bytes).hexdigest(),
    }


def main():
    receipt = {
        "status": "PASS",
        "evidence_scope": "Finite local/graph checks; inherited unbounded corridor theorem not re-proved.",
        "verifier_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "bad_three_checks": check_bad_three(),
        "saturated_balance_control": check_control(),
    }
    destination = Path(__file__).with_name("bad_three_and_balance_check.json")
    destination.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": receipt["status"],
                      "receipt": str(destination),
                      "bad_three_checks": receipt["bad_three_checks"],
                      "actual_host_cycle_counts_through_eight":
                          receipt["saturated_balance_control"]["actual_host_cycle_counts_through_eight"],
                      "verifier_sha256": receipt["verifier_sha256"]}, indent=2))


if __name__ == "__main__":
    main()
