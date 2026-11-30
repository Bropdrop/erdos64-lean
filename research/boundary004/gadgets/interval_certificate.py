#!/usr/bin/env python3
"""Independent, standard-library certificates for a cubic gadget interval lemma.

This is an illustrative finite checker, NOT a proof of Erdős--Gyárfás.
The mathematical universal argument is in interval_theorem.txt.
Run: python3 interval_certificate.py --output interval_results.json
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


def normalize_edges(edges):
    return sorted({tuple(sorted(e)) for e in edges})


H7_EDGES = [
    ("v", "a"), ("a", "b"), ("b", "w"), ("c", "v"),
    ("w", "d"), ("a", "c"), ("c", "u"), ("u", "d"), ("d", "b"),
]
H15_EDGES = [(side + a, side + b) for side in "AB" for a, b in H7_EDGES]
H15_EDGES += [("Av", "Bv"), ("Aw", "z"), ("z", "Bw")]
GADGET_DATA = {
    "H7": (H7_EDGES, {"u": "u", "v": "v", "w": "w"}),
    "H15": (H15_EDGES, {"u": "z", "v": "Bu", "w": "Au"}),
    "triangle": ([("u", "v"), ("v", "w"), ("w", "u")],
                 {"u": "u", "v": "v", "w": "w"}),
    "unchanged": ([], {"u": "x", "v": "x", "w": "x"}),
}


def adjacency(vertices, edges):
    adj = {v: [] for v in vertices}
    for eid, (u, v) in enumerate(edges):
        assert u != v
        adj[u].append((v, eid))
        adj[v].append((u, eid))
    return adj


def all_paths(vertices, edges, start, end):
    """Exhaust all simple paths, retaining the first witness of each length."""
    adj = adjacency(vertices, edges)
    witness, counts = {}, {}

    def visit(path, seen):
        v = path[-1]
        if v == end:
            length = len(path) - 1
            witness.setdefault(length, list(path))
            counts[length] = counts.get(length, 0) + 1
            return
        for w, _ in adj[v]:
            if w not in seen:
                visit(path + [w], seen | {w})

    visit([start], {start})
    return witness, counts


def prepare_gadgets():
    gadgets = {}
    for name, (raw_edges, ports) in GADGET_DATA.items():
        edges = normalize_edges(raw_edges)
        vertices = sorted(set(ports.values()) | {v for e in edges for v in e})
        adj = adjacency(vertices, edges)
        if name == "unchanged":
            assert len(vertices) == 1 and not edges
        else:
            assert len(set(ports.values())) == 3
            assert all(len(adj[v]) == (2 if v in ports.values() else 3)
                       for v in vertices)
        pairs = {}
        for p, q in itertools.combinations("uvw", 2):
            paths, counts = all_paths(vertices, edges, ports[p], ports[q])
            spectrum = sorted(paths)
            a, b = spectrum[0], spectrum[-1]
            assert spectrum == list(range(a, b + 1)), (name, p, q, spectrum)
            pairs[p + q] = {"a": a, "b": b, "delta": b - 2 * a - 1,
                            "paths": paths, "path_counts": counts}
        gadgets[name] = {"vertices": vertices, "edges": edges, "ports": ports,
                         "pairs": pairs}
    expected = {"H7": [1, 1, -1], "H15": [7, 7, 3],
                "triangle": [-1, -1, -1], "unchanged": [-1, -1, -1]}
    for name, values in expected.items():
        assert [d["delta"] for d in gadgets[name]["pairs"].values()] == values
    return gadgets


def edge_key(u, v):
    return tuple(sorted((u, v)))


def components(vertices, edges, allowed=None):
    allowed = set(range(len(edges))) if allowed is None else set(allowed)
    adj = adjacency(vertices, edges)
    unseen = set(vertices)
    out = []
    while unseen:
        first = min(unseen)
        todo, component = [first], {first}
        unseen.remove(first)
        while todo:
            v = todo.pop()
            for w, eid in adj[v]:
                if eid in allowed and w in unseen:
                    unseen.remove(w)
                    component.add(w)
                    todo.append(w)
        out.append(component)
    return out


def bridges(vertices, edges):
    count = len(components(vertices, edges))
    return {eid for eid in range(len(edges))
            if len(components(vertices, edges, set(range(len(edges))) - {eid})) > count}


def perfect_matchings(vertices, edges):
    """Exact enumeration with edge IDs, retaining distinct parallel edges."""
    adj = adjacency(vertices, edges)
    found = []

    def search(unmatched, chosen):
        if not unmatched:
            found.append(frozenset(chosen))
            return
        v = min(unmatched)
        for w, eid in adj[v]:
            if w in unmatched:
                search(unmatched - {v, w}, chosen + [eid])

    search(set(vertices), [])
    return found


def cycles_from_degree_two(vertices, edges, chosen):
    chosen = set(chosen)
    adj = adjacency(vertices, edges)
    active = {v for eid in chosen for v in edges[eid]}
    assert all(sum(eid in chosen for _, eid in adj[v]) == 2 for v in active)
    result = []
    while active:
        start = min(active)
        cycle, v, previous = [], start, None
        while True:
            cycle.append(v)
            options = [(w, eid) for w, eid in adj[v]
                       if eid in chosen and eid != previous]
            w, eid = min(options)
            previous, v = eid, w
            if v == start:
                break
            assert v not in cycle
        active.difference_update(cycle)
        result.append(cycle)
    return result


def generalized_petersen(n, k):
    edges = [(i, (i + 1) % n) for i in range(n)]
    edges += [(i, i + n) for i in range(n)]
    edges += [(i + n, (i + k) % n + n) for i in range(n)]
    return list(range(2 * n)), normalize_edges(edges)


def bridged_k4_pair():
    # Each half is K4 with edge 0--1 subdivided by its fifth vertex.
    edges = []
    for offset in (0, 5):
        edges += [(offset + i, offset + j)
                  for i, j in itertools.combinations(range(4), 2)
                  if (i, j) != (0, 1)]
        edges += [(offset, offset + 4), (offset + 1, offset + 4)]
    edges += [(4, 9)]
    return list(range(10)), normalize_edges(edges)


def make_orientation(vertices, edges, seed):
    adj = adjacency(vertices, edges)
    permutations = list(itertools.permutations("uvw"))
    orientation = {}
    for v in vertices:
        p = permutations[(seed + 5 * v) % 6]
        orientation[v] = {w: port for (w, _), port in zip(sorted(adj[v]), p)}
    return orientation


def pair_data(gadgets, kinds, orientations, v, left, right):
    p, q = orientations[v][left], orientations[v][right]
    return gadgets[kinds[v]]["pairs"]["".join(sorted((p, q)))]


def cycle_score(cycle, gadgets, kinds, orientations):
    return sum(pair_data(gadgets, kinds, orientations, v,
                         cycle[i - 1], cycle[(i + 1) % len(cycle)])["delta"]
               for i, v in enumerate(cycle))


def half_weights(vertices, edges, gadgets, kinds, orientations):
    """Twice the half-edge weight; two used half-weights sum to 2*delta."""
    adj = adjacency(vertices, edges)
    weights = {}
    for v in vertices:
        ns = [w for w, _ in adj[v]]
        for x in ns:
            y, z = [w for w in ns if w != x]
            dxy = pair_data(gadgets, kinds, orientations, v, x, y)["delta"]
            dxz = pair_data(gadgets, kinds, orientations, v, x, z)["delta"]
            dyz = pair_data(gadgets, kinds, orientations, v, y, z)["delta"]
            weights[v, x] = dxy + dxz - dyz
    return weights


def choose_cycle(vertices, edges, gadgets, kinds, orientations):
    assert len(edges) == len(set(edges))
    adj = adjacency(vertices, edges)
    assert all(len(adj[v]) == 3 for v in vertices)
    half = half_weights(vertices, edges, gadgets, kinds, orientations)
    b = bridges(vertices, edges)
    if not b:
        work_vertices, work_edges = vertices, edges
        lifts = [[eid] for eid in range(len(edges))]
        edge_weights = [half[u, v] + half[v, u] for u, v in edges]
        budget = sum(sum(d["delta"] for d in gadgets[kinds[v]]["pairs"].values())
                     for v in vertices)
        assert budget >= 0
        mode = "bridgeless global sum"
        leaf = None
    else:
        selected = None
        for comp in components(vertices, edges, set(range(len(edges))) - b):
            incident = [eid for eid in b if bool(edges[eid][0] in comp) !=
                        bool(edges[eid][1] in comp)]
            if len(incident) != 1:
                continue
            z = next(v for v in edges[incident[0]] if v in comp)
            ns = [w for w, _ in adj[z] if w in comp]
            assert len(ns) == 2
            dz = pair_data(gadgets, kinds, orientations, z, *ns)["delta"]
            budget = sum(sum(d["delta"] for d in gadgets[kinds[v]]["pairs"].values())
                         for v in comp if v != z) + 2 * dz
            if budget >= 0:
                selected = (comp, z, ns, budget, dz)
                break
        assert selected is not None, "No certified terminal bridge component."
        comp, z, ns, budget, dz = selected
        work_vertices = sorted(comp - {z})
        retained = [eid for eid, (u, v) in enumerate(edges)
                    if u in comp and v in comp and z not in (u, v)]
        work_edges = [edges[eid] for eid in retained] + [tuple(ns)]
        lifts = [[eid] for eid in retained]
        lifts += [[eid for _, eid in adj[z] if edges[eid][0] in comp and edges[eid][1] in comp]]
        edge_weights = [half[u, v] + half[v, u] for u, v in work_edges[:-1]]
        edge_weights += [half[ns[0], z] + half[ns[1], z] + 2 * dz]
        assert not bridges(work_vertices, work_edges)
        assert all(len(a) == 3 for a in adjacency(work_vertices, work_edges).values())
        mode = "terminal bridge component"
        leaf = {"vertices": sorted(comp), "suppressed_vertex": z,
                "internal_turn_delta": dz}
    matchings = perfect_matchings(work_vertices, work_edges)
    assert matchings
    best = min(matchings, key=lambda m: sum(edge_weights[eid] for eid in m))
    factor = set(range(len(work_edges))) - best
    lifted = {original for eid in factor for original in lifts[eid]}
    cycles = cycles_from_degree_two(vertices, edges, lifted)
    scores = [cycle_score(c, gadgets, kinds, orientations) for c in cycles]
    assert sum(edge_weights[eid] for eid in factor) == 2 * sum(scores)
    assert sum(scores) >= 0
    index = next(i for i, score in enumerate(scores) if score >= 0)
    return cycles[index], {"mode": mode, "budget_numerator": budget,
                           "perfect_matchings_enumerated": len(matchings),
                           "selected_matching_edge_ids": sorted(best),
                           "working_edges": work_edges,
                           "factor_cycle_scores": scores,
                           "leaf": leaf}


def expansion(gadgets, vertices, edges, kinds, orientations):
    out_edges, out_vertices = set(), set()
    for v in vertices:
        gadget = gadgets[kinds[v]]
        out_vertices.update((v, x) for x in gadget["vertices"])
        out_edges.update(tuple(sorted(((v, x), (v, y)))) for x, y in gadget["edges"])
    for v, w in edges:
        x = gadgets[kinds[v]]["ports"][orientations[v][w]]
        y = gadgets[kinds[w]]["ports"][orientations[w][v]]
        out_edges.add(tuple(sorted(((v, x), (w, y)))))
    assert len(out_edges) * 2 == len(out_vertices) * 3
    assert all(len(a) == 3 for a in adjacency(out_vertices, sorted(out_edges)).values())
    return sorted(out_vertices), sorted(out_edges)


def instantiate_cycle(cycle, gadgets, kinds, orientations, expansion_edges):
    data = [pair_data(gadgets, kinds, orientations, v, cycle[i - 1],
                      cycle[(i + 1) % len(cycle)]) for i, v in enumerate(cycle)]
    lower = sum(d["a"] + 1 for d in data)
    upper = sum(d["b"] + 1 for d in data)
    assert upper >= 2 * lower
    target = 1 << (lower - 1).bit_length()
    excess, out, lengths = target - lower, [], []
    for i, v in enumerate(cycle):
        d = data[i]
        extra = min(excess, d["b"] - d["a"])
        length = d["a"] + extra
        excess -= extra
        path = list(d["paths"][length])
        incoming_port = orientations[v][cycle[i - 1]]
        incoming = gadgets[kinds[v]]["ports"][incoming_port]
        if path[0] != incoming:
            path.reverse()
        assert path[0] == incoming
        out += [(v, x) for x in path]
        lengths.append(length)
    assert excess == 0
    assert len(out) == len(set(out)) == target
    edge_set = set(expansion_edges)
    assert all(tuple(sorted((out[i - 1], v))) in edge_set for i, v in enumerate(out))
    assert target >= 4 and target & (target - 1) == 0
    return {"base_cycle": cycle, "interval": [lower, upper],
            "turn_slack_sum": upper - 2 * lower,
            "internal_path_lengths": lengths,
            "power_of_two_cycle_length": target, "cycle_vertices": out}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("interval_results.json"))
    args = parser.parse_args()
    gadgets = prepare_gadgets()
    k4 = (list(range(4)), list(itertools.combinations(range(4), 2)))
    petersen = generalized_petersen(5, 2)
    dodecahedron = generalized_petersen(10, 2)
    bridged = bridged_k4_pair()
    cases = [
        ("K4_all_H7", k4, ["H7"] * 4, 0),
        ("Petersen_H7_H15_mixed", petersen, ["H7", "H15"] * 5, 1),
        ("dodecahedron_15percent_H15", dodecahedron, ["H15"] * 3 + ["unchanged"] * 17, 2),
        ("dodecahedron_75percent_H7", dodecahedron, ["H7"] * 15 + ["unchanged"] * 5, 3),
        ("dodecahedron_H15_triangles", dodecahedron, ["H15"] * 3 + ["triangle"] * 17, 4),
        ("bridged_K4_all_H7", bridged, ["H7"] * 10, 5),
        ("bridged_K4_one_H15_nine_unchanged", bridged, ["H15"] + ["unchanged"] * 9, 3),
    ]
    results = []
    for name, (vertices, edges), kinds, seed in cases:
        orientations = make_orientation(vertices, edges, seed)
        cycle, certificate = choose_cycle(vertices, edges, gadgets, kinds, orientations)
        expanded_vertices, expanded_edges = expansion(gadgets, vertices, edges, kinds, orientations)
        witness = instantiate_cycle(cycle, gadgets, kinds, orientations, expanded_edges)
        results.append({"name": name, "base_vertices": vertices, "base_edges": edges,
                        "gadget_types": kinds, "port_assignment": orientations,
                        "expanded_order": len(expanded_vertices),
                        "expanded_edges": expanded_edges,
                        "certificate": certificate, "witness": witness})

    # Negative control: global turn sum alone does not suffice in a bridged base.
    # These are abstract turn scores, not a counterexample graph or gadget claim.
    vertices, edges = bridged
    abstract = {v: (-1, -1, -1) for v in vertices}
    abstract[4] = abstract[9] = (-1, 8, 8)
    # At 4 and 9, the -1 turn is specifically the internal pair; positive turns
    # require the bridge and hence occur on no simple cycle.
    total = sum(sum(scores) for scores in abstract.values())
    assert total == 6
    negative_control = {"description": "Positive global sum can be hidden in bridge-containing turns.",
                        "abstract_turn_score_total": total,
                        "all_cycle_turn_scores": "Every turn actually used by a cycle has score -1.",
                        "not_a_counterexample_to_erdos_gyarfas": True}
    payload = {"status": "PASS", "universal_theorem_proved_in": "interval_theorem.txt",
               "scope": "Exact finite illustrations; not an exhaustive graph search or formal Lean verification.",
               "gadgets": gadgets, "examples": results,
               "bridge_hypothesis_negative_control": negative_control}
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "gadget_count": len(gadgets),
                      "examples": [{"name": r["name"], "order": r["expanded_order"],
                                    "cycle_length": r["witness"]["power_of_two_cycle_length"],
                                    "interval": r["witness"]["interval"],
                                    "mode": r["certificate"]["mode"]}
                                   for r in results],
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
