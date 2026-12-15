#!/usr/bin/env python3
"""Exact small controls for shared matching-contraction witnesses."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def edge(u, v):
    return tuple(sorted((u, v)))


def dyadic(n):
    return n >= 4 and n & (n - 1) == 0


class Builder:
    def __init__(self, initial):
        self.next = initial
        self.edges = set()

    def path(self, u, v, length):
        inside = list(range(self.next, self.next + length - 1))
        self.next += length - 1
        out = [u] + inside + [v]
        self.edges.update(edge(a, b) for a, b in zip(out, out[1:]))
        return out


def theta(lengths):
    b = Builder(2)
    paths = [b.path(0, 1, length) for length in lengths]
    return b, paths


def adjacency(edges):
    out = {}
    for u, v in edges:
        out.setdefault(u, set()).add(v)
        out.setdefault(v, set()).add(u)
    return out


def all_cycles(edges):
    adj = adjacency(edges)
    found = []
    for start in sorted(adj):
        def visit(path):
            for v in sorted(adj[path[-1]]):
                if v == start and len(path) >= 3:
                    if path[1] < path[-1]:
                        found.append(tuple(path))
                elif v > start and v not in path:
                    visit(path + [v])
        visit([start])
    assert len(found) == len(set(found))
    return found


def cycle_edges(cycle):
    return {edge(u, cycle[(i + 1) % len(cycle)])
            for i, u in enumerate(cycle)}


def projection(cycle, selected, original_edges):
    representative = {v: v for e in original_edges for v in e}
    for u, v in selected:
        representative[max(u, v)] = min(u, v)
    quotient_edges = {
        edge(representative[u], representative[v])
        for u, v in original_edges if representative[u] != representative[v]
    }
    walk = []
    for v in cycle:
        x = representative[v]
        if not walk or x != walk[-1]:
            walk.append(x)
    if len(walk) > 1 and walk[0] == walk[-1]:
        walk.pop()
    simple = (len(walk) >= 3 and len(set(walk)) == len(walk)
              and cycle_edges(walk) <= quotient_edges)
    return walk if simple else None


def check(name, builder, matching, expected_lengths):
    edges = builder.edges
    adj = adjacency(edges)
    cycles = all_cycles(edges)
    assert sorted(map(len, cycles)) == sorted(expected_lengths)
    assert max(map(len, adj.values())) <= 3
    assert min(map(len, adj.values())) == 2
    assert not any(dyadic(len(c)) for c in cycles)
    assert not any(len(c) in (3, 4, 5, 8, 16) for c in cycles)
    assert len({v for e in matching for v in e}) == 2 * len(matching)
    assert set(matching) <= edges
    coverage = []
    for size in range(1, len(matching) + 1):
        for indices in combinations(range(len(matching)), size):
            selected = {matching[i] for i in indices}
            witnesses = []
            for ci, cycle in enumerate(cycles):
                projected = projection(cycle, selected, edges)
                actual = projected is not None and dyadic(len(projected))
                on = cycle_edges(cycle)
                vertices = set(cycle)
                chords = {e for e in selected
                          if set(e) <= vertices and e not in on}
                shortened = len(cycle) - len(selected & on)
                formula = not chords and dyadic(shortened)
                assert actual == formula, (name, indices, cycle)
                if actual:
                    gap = len(cycle) - (1 << (len(cycle).bit_length() - 1))
                    assert gap == len(selected & on) > 0
                    witnesses.append({"cycle_index": ci,
                                      "cycle_length": len(cycle),
                                      "projected_cycle": projected,
                                      "selected_cycle_edges": len(selected & on)})
            assert witnesses, (name, indices)
            coverage.append({"selected_matching_indices": list(indices),
                             "witnesses": witnesses})
    return {
        "name": name, "vertices": len(adj), "edges": len(edges),
        "degree_counts": dict(sorted(Counter(map(len, adj.values())).items())),
        "edge_list": sorted(edges), "matching": matching,
        "all_simple_cycles": cycles,
        "all_simple_cycle_lengths": sorted(map(len, cycles)),
        "subset_coverage": coverage,
        "scope": "Subcubic control with degree-two vertices; not an EG counterexample",
    }


def main():
    results = []
    b, paths = theta((3, 4, 6))
    common = paths[2]
    matching = [edge(common[1], common[2]), edge(common[4], common[5])]
    result = check("theta_3_4_6_shared_pair", b, matching, (7, 9, 10))
    # The selected pair is a genuine two-edge cut in this subcubic graph.
    cut_adj = adjacency(b.edges - set(matching))
    start = next(iter(cut_adj))
    seen = {start}
    frontier = [start]
    while frontier:
        v = frontier.pop()
        for w in cut_adj[v] - seen:
            seen.add(w)
            frontier.append(w)
    assert len(seen) < len(cut_adj)
    result["selected_pair_is_edge_cut"] = True
    results.append(result)

    b, paths = theta((2, 7, 7))
    matching = [edge(paths[0][0], paths[0][1]), edge(paths[1][2], paths[1][3])]
    results.append(check("theta_2_7_7_one_edge_joint_witness", b, matching, (9, 9, 14)))

    b = Builder(4)
    b.path(0, 1, 3)
    b.path(0, 1, 4)
    connector = b.path(1, 2, 5)
    b.path(2, 3, 3)
    b.path(2, 3, 4)
    common = b.path(0, 3, 6)
    matching = [edge(common[i], common[i + 1]) for i in (0, 2, 4)]
    result = check("two_bubbles_shared_triple", b, matching, (7, 7, 17, 18, 18, 19))
    assert result["vertices"] == 23 and result["edges"] == 25
    cycles = result["all_simple_cycles"]
    c17 = next(c for c in cycles if len(c) == 17)
    c19 = next(c for c in cycles if len(c) == 19)
    shared = cycle_edges(c17) & cycle_edges(c19)
    assert shared == ({edge(a, v) for a, v in zip(common, common[1:])}
                      | {edge(a, v) for a, v in zip(connector, connector[1:])})
    difference = cycle_edges(c17) ^ cycle_edges(c19)
    assert sorted(map(len, all_cycles(difference))) == [7, 7]
    result["C17_C19_intersection_path_lengths"] = [5, 6]
    result["C17_C19_symmetric_difference_cycle_lengths"] = [7, 7]
    results.append(result)

    data = {"status": "passed", "controls": results,
            "all_nonempty_subset_obligations_checked": 13,
            "not_claimed": ["minimum degree three", "cubic completion",
                            "counterexample to Erdős–Gyárfás"]}
    Path(__file__).with_name("shared_cycle_controls.json").write_text(
        json.dumps(data, indent=2) + "\n")
    print(json.dumps({"status": "passed", "controls": len(results),
                      "subset_obligations": 13,
                      "cycle_lengths": [r["all_simple_cycle_lengths"] for r in results]}))


if __name__ == "__main__":
    main()
