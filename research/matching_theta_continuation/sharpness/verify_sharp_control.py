#!/usr/bin/env python3
"""Explicit C16-free matching-sharp cubic graph, with a checked C32.

Standard library only. No imports from the voltage search or prior packet.
Macro girth is checked on the actual graph by BFS from every vertex; the
host short-cycle conclusion then follows from the written projection lemma.
"""
from collections import deque, Counter
from pathlib import Path
import hashlib
import json


MODULUS = 251
VOLTAGES = (
    (0, 0, 0, 0, 0),
    (0, 167, 52, 116, 230),
    (0, 195, 186, 47, 36),
)
THETA_EDGES = ((0, 2), (2, 1), (0, 3), (3, 4),
               (4, 1), (0, 5), (5, 6), (6, 1))
PORTS = (2, 3, 4, 5, 6)


def graph(order, edges):
    out = [set() for _ in range(order)]
    es = set()
    for u, v in edges:
        assert 0 <= u < order and 0 <= v < order and u != v
        edge = tuple(sorted((u, v)))
        assert edge not in es
        es.add(edge)
        out[u].add(v)
        out[v].add(u)
    return out, sorted(es)


def connected(adj):
    seen = {0}
    todo = [0]
    while todo:
        u = todo.pop()
        for v in adj[u] - seen:
            seen.add(v)
            todo.append(v)
    return len(seen) == len(adj)


def check_cycle(adj, vertices):
    assert len(vertices) >= 3 and len(vertices) == len(set(vertices))
    assert all(v in adj[u] for u, v in zip(vertices, vertices[1:] + vertices[:1]))


def exclude_short_cycles(adj, cutoff):
    """Every cycle <= cutoff is detected from a root on that cycle."""
    examined = 0
    visits = 0
    for root in range(len(adj)):
        distance = {root: 0}
        parent = {root: None}
        todo = deque([root])
        while todo:
            u = todo.popleft()
            if distance[u] >= cutoff // 2:
                continue
            for v in adj[u]:
                examined += 1
                if v == parent[u]:
                    continue
                if v in distance:
                    length = distance[u] + distance[v] + 1
                    assert length > cutoff, (root, u, v, length)
                else:
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    todo.append(v)
        visits += len(distance)
    return {"roots": len(adj), "cutoff": cutoff,
            "visited_vertex_occurrences": visits,
            "examined_neighbor_occurrences": examined}


def checksum(edges):
    raw = json.dumps(edges, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def main():
    p = MODULUS
    b, c = 3 * p, 5 * p
    macro_order = b + c
    macro_edges = []
    host_edges = []
    external_edges = []
    for left in range(b):
        for u, v in THETA_EDGES:
            host_edges.append((7 * left + u, 7 * left + v))
    for row in range(3):
        for sheet in range(p):
            left = row * p + sheet
            for column in range(5):
                centre = column * p + (sheet + VOLTAGES[row][column]) % p
                macro_edges.append((left, b + centre))
                edge = (7 * left + PORTS[column], 7 * b + centre)
                host_edges.append(edge)
                external_edges.append(tuple(sorted(edge)))
    macro, macro_edges = graph(macro_order, macro_edges)
    assert connected(macro)
    assert all(len(macro[v]) == 5 for v in range(b))
    assert all(len(macro[v]) == 3 for v in range(b, macro_order))
    assert all((u < b) != (v < b) for u, v in macro_edges)
    girth_check = exclude_short_cycles(macro, 10)

    # A closed abelian-voltage theta word on two rows and three columns.
    # The direct girth check above implies that this length-12 walk is simple;
    # the explicit distinctness and adjacency checks below verify it directly.
    columns = (0, 1, 2, 0, 1, 2)
    row, sheet = 0, 0
    left_visits = []
    right_visits = []
    for column in columns:
        left_visits.append(row * p + sheet)
        right_sheet = (sheet + VOLTAGES[row][column]) % p
        right_visits.append(column * p + right_sheet)
        row = 1 - row
        sheet = (right_sheet - VOLTAGES[row][column]) % p
    assert (row, sheet) == (0, 0)
    macro_cycle = [v for pair in zip(left_visits, [b + x for x in right_visits])
                   for v in pair]
    assert len(macro_cycle) == 12
    check_cycle(macro, macro_cycle)

    host_order = 7 * b + c
    host, host_edges = graph(host_order, host_edges)
    assert connected(host)
    assert all(len(ns) == 3 for ns in host)
    assert 2 * len(host_edges) == 3 * host_order

    pentagon_edge_set = set()
    for left in range(b):
        for local in ((0, 2, 1, 4, 3), (0, 2, 1, 6, 5)):
            cycle = [7 * left + v for v in local]
            check_cycle(host, cycle)
            pentagon_edge_set.update(tuple(sorted((u, v)))
                                     for u, v in zip(cycle, cycle[1:] + cycle[:1]))
        check_cycle(host, [7 * left + v for v in (0, 3, 4, 1, 6, 5)])
    # By the projection theorem, every non-gadget cycle has length >=18.
    # Therefore these are all pentagons and their edge complement is F.
    f_edges = set(host_edges) - pentagon_edge_set
    assert f_edges == set(external_edges)
    cover = list(range(7 * b, host_order))
    cover_set = set(cover)
    matching = [(min(host[v]), v) for v in cover]
    endpoints = [v for edge in matching for v in edge]
    assert len(set(endpoints)) == 2 * len(matching)
    assert all(tuple(sorted(e)) in f_edges for e in matching)
    assert all(u in cover_set or v in cover_set for u, v in f_edges)
    assert len(matching) == len(cover) == c
    assert 26 * len(matching) == 5 * host_order

    # Internal lengths 3,3,4 repeated twice give 20; twelve exterior
    # edges complete a simple 32-cycle through six distinct gadgets.
    directed_paths = {
        (2, 0): (4, 3, 0, 2),   # c-b-u-a, length 3
        (0, 1): (2, 1, 4, 3),   # a-v-c-b, length 3
        (1, 2): (3, 0, 2, 1, 4),# b-u-a-v-c, length 4
    }
    host_cycle = []
    for k, left in enumerate(left_visits):
        incoming = columns[(k - 1) % len(columns)]
        outgoing = columns[k]
        host_cycle.extend(7 * left + v for v in directed_paths[incoming, outgoing])
        host_cycle.append(7 * b + right_visits[k])
    assert len(host_cycle) == 32
    check_cycle(host, host_cycle)

    certificate = {
        "status": "PASS",
        "claim": "C3/C4/C8/C16-free connected cubic matching equality control, with a checked C32",
        "not_a_counterexample": True,
        "construction": {"base": "K3,5", "modulus": p, "voltage_matrix": VOLTAGES,
                         "port_order": ["a", "b", "c", "d", "e"],
                         "gadget_local_vertices": ["u", "v", "a", "b", "c", "d", "e"]},
        "macro": {"order": macro_order, "edges": len(macro_edges),
                  "left_vertices_degree_5": b, "right_vertices_degree_3": c,
                  "connected": True, "simple": True, "bipartite": True,
                  "girth": 12, "bfs_no_cycle_through_10": girth_check,
                  "cycle_12": macro_cycle, "sorted_edge_sha256": checksum(macro_edges)},
        "host": {"order": host_order, "edges": len(host_edges),
                 "connected": True, "simple": True, "cubic": True,
                 "theta_gadgets": b, "pentagons": 2 * b, "hexagons_through_16": b,
                 "non_gadget_cycle_length_lower_bound": 18,
                 "short_cycle_exclusion_method": "Actual macro girth check plus proved closed-trail projection bound; not host cycle enumeration",
                 "cycles_of_length_at_most_16": {"5": 2 * b, "6": b},
                 "F_edges": len(f_edges), "F_components_nontrivial": "1255 copies of K1,3",
                 "matching_number": c, "matching_ratio": "5/26",
                 "matching_certificate": matching, "vertex_cover_certificate": cover,
                 "cycle_32": host_cycle, "sorted_edge_sha256": checksum(host_edges)},
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    directory = Path(__file__).parent
    (directory / "sharp_control_certificate.json").write_text(json.dumps(certificate, indent=2) + "\n")
    (directory / "sharp_control_graph.json").write_text(json.dumps({
        "order": host_order, "edges": host_edges, "cycle_32": host_cycle}, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "macro_order": macro_order, "macro_girth": 12,
                      "host_order": host_order, "host_edges": len(host_edges),
                      "F_edges": len(f_edges), "matching_number": c,
                      "matching_ratio": "5/26", "excluded_cycle_lengths": [3,4,8,16],
                      "explicit_cycle_32": host_cycle, "macro_bfs": girth_check,
                      "host_edge_sha256": checksum(host_edges)}, indent=2))


if __name__ == "__main__":
    main()
