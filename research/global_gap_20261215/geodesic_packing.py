#!/usr/bin/env python3
"""Supporting exact checks for the arbitrary-order proofs in LARGE_CORES.md.

The proof is analytic. This receipt checks its finite contact classifications,
explicit witnesses, sharp path controls, and all eligible terminal pairs in
the ten classified twelve-vertex representatives. Standard library only.
"""

from collections import deque
from itertools import combinations, product
import json
from pathlib import Path


def add_edge(graph, u, v):
    graph.setdefault(u, set()).add(v)
    graph.setdefault(v, set()).add(u)


def distances(graph, source):
    result = {source: 0}
    parent = {source: None}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in sorted(graph[u]):
            if v not in result:
                result[v] = result[u] + 1
                parent[v] = u
                queue.append(v)
    return result, parent


def cycle_witness(graph, length):
    def visit(path):
        if len(path) == length:
            return path if path[0] in graph[path[-1]] else None
        for v in sorted(graph[path[-1]]):
            if v not in path:
                found = visit(path + [v])
                if found is not None:
                    return found
        return None

    for start in sorted(graph):
        result = visit([start])
        if result is not None:
            return result
    return None


def contact_graph(contacts, outside_edges):
    graph = {}
    for i in range(min(contacts), max(contacts)):
        add_edge(graph, ("P", i), ("P", i + 1))
    for i, at in enumerate(contacts):
        add_edge(graph, ("X", i), ("P", at))
    for i, j in outside_edges:
        add_edge(graph, ("X", i), ("X", j))
    return graph


def local_contact_checks():
    survivors = []
    for first, second, third in product((2, 3), (-3, -2, 2, 3),
                                         (-3, -2, 2, 3)):
        at = (0, first, first + second, first + second + third)
        if len(set(at)) != 4:
            continue
        if any(abs(at[i] - at[j]) > j - i + 2 or
               abs(at[i] - at[j]) + j - i + 2 == 8
               for i in range(4) for j in range(i + 1, 4)):
            continue
        graph = contact_graph(at, ((0, 1), (1, 2), (2, 3)))
        witness = cycle_witness(graph, 8)
        assert witness is not None
        survivors.append({"contacts": at, "C8_witness": witness})
    assert {tuple(row["contacts"]) for row in survivors} == {
        (0, 2, -1, 1), (0, 3, 1, 4)}

    stars = []
    for endpoint_index in (0, 2):
        endpoint_contact = (0, 3, 1)[endpoint_index]
        candidates = [v for v in range(endpoint_contact - 3,
                                       endpoint_contact + 4)
                      if v not in (0, 3, 1)]
        for a, b in combinations(candidates, 2):
            if max(endpoint_contact, a, b) - min(endpoint_contact, a, b) > 3:
                continue
            at = (0, 3, 1, a, b)
            graph = contact_graph(at, ((0, 1), (1, 2)))
            for i in (endpoint_index, 3, 4):
                add_edge(graph, ("Y", 0), ("X", i))
            shortcuts = []
            for i in range(min(at), max(at) + 1):
                metric, _ = distances(graph, ("P", i))
                for j in range(i + 1, max(at) + 1):
                    if metric[("P", j)] < j - i:
                        shortcuts.append({"contacts": (i, j),
                                          "outside_distance": metric[("P", j)],
                                          "path_distance": j - i})
            cycle = cycle_witness(graph, 8)
            assert shortcuts or cycle is not None
            stars.append({"endpoint_contact": endpoint_contact,
                          "other_star_contacts": (a, b),
                          "shortcuts": shortcuts, "C8_witness": cycle})
    assert len(stars) == 7
    return {"normalized_four_contact_candidates": 32,
            "survivors_of_single_connector_checks": survivors,
            "endpoint_star_cases": stars}


def path_lengths(graph, p, q):
    lengths = set()

    def visit(u, seen, length):
        if u == q:
            lengths.add(length)
            return
        for v in graph[u]:
            if v not in seen:
                visit(v, seen | {v}, length + 1)

    visit(p, {p}, 0)
    return lengths


def audit_pair(graph, p, q):
    n = len(graph)
    deficit = sum(3 - len(neighbors) for neighbors in graph.values())
    metric, parent = distances(graph, p)
    d = metric[q]
    path = [q]
    while path[-1] != p:
        path.append(parent[path[-1]])
    path.reverse()
    pset = set(path)
    xset = set().union(*(graph[v] for v in path)) - pset
    yset = set(graph) - pset - xset
    contact = {}
    for u in xset:
        hits = graph[u] & pset
        assert len(hits) == 1
        contact[u] = path.index(next(iter(hits)))
    assert len(set(contact.values())) == len(contact)
    dx = sum(3 - len(graph[v]) for v in xset)
    dy = sum(3 - len(graph[v]) for v in yset)
    unvisited = set(xset)
    components = []
    while unvisited:
        stack = [unvisited.pop()]
        component = set(stack)
        while stack:
            for v in graph[stack.pop()] & unvisited:
                unvisited.remove(v)
                component.add(v)
                stack.append(v)
        assert len(component) <= 3
        components.append(component)
        if len(component) == 3:
            endpoints = [u for u in component if len(graph[u] & component) == 1]
            assert len(endpoints) == 2
            for u in endpoints:
                for v in graph[u] & yset:
                    assert len(graph[v] & xset) <= 2
    isolated = sum(len(c) == 1 for c in components)
    general_slack = 6 * n + 8 * deficit - 14 * d - 30 - 5 * dx - 8 * dy - 2 * isolated
    assert general_slack >= 0
    lengths = path_lengths(graph, p, q)
    gap3 = not (lengths & set(range(d + 1, d + 4)))
    gap5 = not (lengths & set(range(d + 1, d + 6)))
    if gap3:
        assert all(len(graph[v] & xset) <= 1 for v in xset | yset)
        assert n + 2 * deficit >= 3 * d + 7 + dx + 2 * dy
    if gap5:
        layer2 = set().union(*(graph[v] for v in xset)) - pset - xset if xset else set()
        layer3plus = yset - layer2
        dy2 = sum(3 - len(graph[v]) for v in layer2)
        dz = sum(3 - len(graph[v]) for v in layer3plus)
        assert all(len(graph[v] & layer2) <= 1 for v in layer2)
        assert all(len(graph[v] & layer2) <= 2 for v in layer3plus)
        assert 2 * n + 5 * deficit >= 7 * d + 17 + 2 * dx + 4 * dy2 + 5 * dz
    return {"p": p, "q": q, "distance": d, "path_lengths": sorted(lengths),
            "general_slack_doubled": general_slack, "gap3_applies": gap3,
            "gap5_applies": gap5}


def main():
    directory = Path(__file__).resolve().parent
    representatives = json.loads((directory.parent / "twelve_blocks" /
                                  "representatives.json").read_text())["representatives"]
    local_checks = local_contact_checks()
    path_controls = []
    for d in range(1, 25):
        graph = {}
        for i in range(d):
            add_edge(graph, i, i + 1)
        row = audit_pair(graph, 0, d)
        n, deficit = d + 1, d + 3
        assert 3 * n + 4 * deficit == 7 * d + 15
        assert n + 2 * deficit == 3 * d + 7
        assert 2 * n + 5 * deficit == 7 * d + 17
        path_controls.append({"distance": d, "N": n, "D": deficit,
                              "all_three_bounds_attained": True})
    reports = []
    for representative in representatives:
        graph = {i: set() for i in range(representative["n"])}
        for u, v in representative["edges"]:
            add_edge(graph, u, v)
        assert all(1 <= len(neighbors) <= 3 for neighbors in graph.values())
        assert all(cycle_witness(graph, length) is None for length in (3, 4, 8))
        ports = [v for v in graph if len(graph[v]) <= 2]
        pairs = [audit_pair(graph, p, q) for p, q in combinations(ports, 2)]
        reports.append({"representative": representative["id"], "pairs": pairs})
    all_pairs = [pair for report in reports for pair in report["pairs"]]
    receipt = {"status": "PASS", "scope": "Supporting finite checks, not an arbitrary-order census or a formal proof.",
               "proof": "LARGE_CORES.md", "local_contact_checks": local_checks,
               "sharp_path_controls": path_controls, "representatives": reports,
               "summary": {"representative_count": len(reports),
                           "terminal_pairs": len(all_pairs),
                           "gap3_pairs": sum(row["gap3_applies"] for row in all_pairs),
                           "gap5_pairs": sum(row["gap5_applies"] for row in all_pairs),
                           "sharp_path_controls": len(path_controls)}}
    output = directory / "geodesic_packing.json"
    output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": receipt["status"], **receipt["summary"]}, sort_keys=True))


if __name__ == "__main__":
    main()
