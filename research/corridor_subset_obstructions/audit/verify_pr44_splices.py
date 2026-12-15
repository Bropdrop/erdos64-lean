#!/usr/bin/env python3
"""Independent actual-host lift checks for PR44's intersection argument.

Enumerates canonical pairs of five-block C circuits and all shared-port
orientations. This is a finite topology check, not an all-order proof.
"""

from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path


LOCAL_EDGES = tuple(tuple(s) for s in ("ua", "av", "ub", "bc", "cv", "ud", "de", "ev"))
ADJ = {v: set() for v in "uvabcde"}
for u, v in LOCAL_EDGES:
    ADJ[u].add(v)
    ADJ[v].add(u)


def paths(start, end):
    out = {}

    def visit(path):
        if path[-1] == end:
            out[len(path)] = tuple(path)
            return
        for v in sorted(ADJ[path[-1]] - set(path)):
            visit(path + [v])

    visit([start])
    return out


ROUTES = {(u, v): paths(u, v) for u in "abcde" for v in "abcde" if u != v}


def turn(u, v):
    pair = frozenset((u, v))
    if "a" in pair:
        return "A"
    if pair in (frozenset("bc"), frozenset("de")):
        return "B"
    if pair in (frozenset("bd"), frozenset("ce")):
        return "C"
    assert pair in (frozenset("be"), frozenset("cd"))
    return "D"


def edge(u, v):
    return tuple(sorted((u, v)))


def circuit_edges(order, contacts):
    return [(u, contacts[u][1], order[(i + 1) % len(order)],
             contacts[order[(i + 1) % len(order)]][0])
            for i, u in enumerate(order)]


def ordered_from(order, start, step):
    k = order.index(start)
    return [order[(k + step * j) % len(order)] for j in range(len(order))]


def arc(order, contacts, start, end, step):
    rotated = ordered_from(order, start, step)
    result = []
    for u, v in zip(rotated, rotated[1:]):
        if step == 1:
            result.append((u, contacts[u][1], v, contacts[v][0]))
        else:
            result.append((u, contacts[u][0], v, contacts[v][1]))
        if v == end:
            return result
    raise AssertionError("Arc endpoint was not reached")


def realize(visits, host_edges, fixed_target=None):
    choices = {0: []}
    for block, entry, exit_port, fixed in visits:
        options = {len(fixed): tuple(fixed)} if fixed else ROUTES[entry, exit_port]
        choices = {total + length: selected + [(block, route)]
                   for total, selected in choices.items()
                   for length, route in options.items()}
    targets = [n for n in choices if n >= 4 and n & (n - 1) == 0]
    assert targets
    target = fixed_target if fixed_target is not None else min(targets)
    assert target in targets
    cycle = [(block, v) for block, route in choices[target] for v in route]
    assert len(cycle) == target and len(set(cycle)) == target
    assert all(edge(u, cycle[(i + 1) % target]) in host_edges
               for i, u in enumerate(cycle))
    return cycle


def test_pair(first, second, shared, orientation):
    c1 = {v: ("b", "d") for v in first}
    c2 = {v: (("e", "c") if orientation.get(v, 0) else ("c", "e"))
          if v in shared else ("b", "d") for v in second}
    e1, e2 = circuit_edges(first, c1), circuit_edges(second, c2)
    macro_edges = e1 + e2
    host_edges = {edge((v, u), (v, w)) for v in set(first) | set(second)
                  for u, w in LOCAL_EDGES}
    host_edges |= {edge((u, p), (v, q)) for u, p, v, q in macro_edges}
    degree = Counter(v for pair in host_edges for v in pair)
    assert max(degree.values()) <= 3
    assert all(turn(*c1[v]) == "C" for v in first)
    assert all(turn(*c2[v]) == "C" for v in second)

    x = min(shared)
    if len(shared) == 1:
        # Actual edges bc and ed splice the two outside paths.
        direction = 1 if c2[x][1] == "c" else -1
        second_order = ordered_from(second, x, direction)
        visits = [(x, "b", "c", ("b", "c"))]
        for v in second_order[1:]:
            entry, out = c2[v] if direction == 1 else tuple(reversed(c2[v]))
            visits.append((v, entry, out, None))
        visits.append((x, "e", "d", ("e", "d")))
        visits += [(v, *c1[v], None) for v in ordered_from(first, x, 1)[1:]]
        cycle = realize(visits, host_edges, 2 * (3 * max(len(first), len(second)) + 1))
        return "one_shared", cycle

    first_order = ordered_from(first, x, 1)
    y = next(v for v in first_order[1:] if v in shared)
    segment = arc(first, c1, x, y, 1)
    assert all(v not in set(second) for v in first_order[1:first_order.index(y)])
    for direction in (1, -1):
        second_arc = arc(second, c2, y, x, direction)
        selected = segment + second_arc
        assert len({e[0] for e in selected}) == len(selected)
        types = [turn(selected[i - 1][3], e[1]) for i, e in enumerate(selected)]
        end_types = (types[0], types[len(segment)])
        assert set(end_types) <= {"B", "D"}
        assert all(t == "C" for i, t in enumerate(types) if i not in (0, len(segment)))
        if end_types == ("B", "B") or (set(end_types) == {"B", "D"} and len(second_arc) >= 3):
            visits = [(e[0], selected[i - 1][3], e[1], None) for i, e in enumerate(selected)]
            cycle = realize(visits, host_edges)
            return "two_or_more_" + "".join(sorted(end_types)), cycle
    raise AssertionError("Neither complementary arc gives the promised splice")


def small_cycle_lengths(edges):
    graph = {}
    for u, v in edges:
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    lengths = set()
    for start in graph:
        def visit(path):
            for v in graph[path[-1]]:
                if v == start and len(path) >= 3:
                    lengths.add(len(path))
                elif v > start and v not in path:
                    visit(path + [v])
        visit([start])
    return lengths


def main():
    counts, lengths, by_shared = Counter(), Counter(), Counter()
    examples = {}
    first = tuple(range(5))
    for k in range(1, 6):
        for common in combinations(first, k):
            shared = set(common)
            second_vertices = tuple(common) + tuple(range(5, 10 - k))
            start = min(second_vertices)
            for rest in permutations(v for v in second_vertices if v != start):
                if rest[0] > rest[-1]:
                    continue
                second = (start,) + rest
                for bits in product((0, 1), repeat=k):
                    kind, cycle = test_pair(first, second, shared, dict(zip(common, bits)))
                    counts[kind] += 1
                    lengths[len(cycle)] += 1
                    by_shared[k] += 1
                    examples.setdefault(kind, {"first_circuit": first, "second_circuit": second,
                                               "shared_blocks": sorted(shared), "orientation_bits": bits,
                                               "actual_host_cycle": cycle})
    assert sum(counts.values()) == 2904
    assert counts["one_shared"] == 120

    # The boundary/deficit identity needs induced gadgets: this unused
    # bd chord leaves a subcubic dyadic-free graph, but consumes two ports.
    extra_edges = set(map(tuple, LOCAL_EDGES)) | {("b", "d")}
    spectrum = small_cycle_lengths(extra_edges)
    assert spectrum == {3, 5, 6}
    degree = Counter(v for pair in extra_edges for v in pair)
    deficit = sum(3 - d for d in degree.values())
    assert max(degree.values()) == 3 and deficit == 3

    receipt = {
        "status": "passed",
        "reviewed_commit": "141c228e8e88a4e2d41860633adc46faa9d54417",
        "scope": "Independent actual-host construction for canonical pairs of five-block C circuits",
        "cases": sum(counts.values()), "case_counts": dict(counts),
        "cases_by_shared_block_count": dict(sorted(by_shared.items())),
        "constructed_dyadic_cycle_lengths": dict(sorted(lengths.items())),
        "representative_actual_cycles": examples,
        "boundary_identity_qualification_control": {
            "edges": sorted(extra_edges), "cycle_lengths": sorted(spectrum),
            "max_degree": 3, "t": 1, "selected_q": 0,
            "external_boundary": 0, "degree_deficit": deficit,
            "five_t_minus_two_q": 5,
            "explanation": "Unused bd chord makes the theta non-induced; 5 != 0+3."
        },
        "all_order_status": "The universal result rests on the written routing and sumset proof, not this finite check."
    }
    Path(__file__).with_name("pr44_splice_checks.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": "passed", "cases": sum(counts.values()),
                      "case_counts": dict(counts), "cycle_lengths": dict(sorted(lengths.items()))}, sort_keys=True))


if __name__ == "__main__":
    main()
