"""Exact local checks for the homogeneous terminal-spectrum proof.

Only small attachment configurations are enumerated. This is not an
enumeration of every block of the excluded orders. The arbitrary-order
coverage and deficit argument are proved in HOMOGENEOUS_GAP.md.
"""

from collections import Counter, deque
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import hashlib
import json


HERE = Path(__file__).resolve().parent


def allowed(length):
    return length == 7 or length >= 12


def tree(arms):
    adjacency = [set()]
    labels = {0: "o"}
    terminals = []
    positions = {}
    for letter, length in zip("abc", arms):
        previous = 0
        for depth in range(1, length + 1):
            vertex = len(adjacency)
            adjacency.append({previous})
            adjacency[previous].add(vertex)
            labels[vertex] = f"{letter}{depth}"
            positions[(letter, depth)] = vertex
            previous = vertex
        terminals.append(previous)
    assert len(set(terminals)) == 3
    return adjacency, labels, terminals, positions


def copy_graph(adjacency):
    return [set(neighbors) for neighbors in adjacency]


def add_vertex(adjacency, neighbors):
    vertex = len(adjacency)
    adjacency.append(set(neighbors))
    for old in neighbors:
        adjacency[old].add(vertex)
    return vertex


def path_spectra(adjacency, terminals):
    spectra = {}
    for a, b in combinations(terminals, 2):
        witnesses = {}
        stack = [(a, (a,), 1 << a)]
        while stack:
            vertex, path, seen = stack.pop()
            if vertex == b:
                witnesses.setdefault(len(path) - 1, path)
                continue
            for neighbor in adjacency[vertex]:
                if not ((seen >> neighbor) & 1):
                    stack.append((neighbor, path + (neighbor,), seen | (1 << neighbor)))
        spectra[f"{a},{b}"] = witnesses
    return spectra


def cycle_witness(adjacency, lengths=(3, 4, 8)):
    desired = set(lengths)
    maximum = max(desired)
    for start in range(len(adjacency)):
        stack = [(start, (start,), 1 << start)]
        while stack:
            vertex, path, seen = stack.pop()
            if len(path) in desired and start in adjacency[vertex]:
                return path
            if len(path) >= maximum:
                continue
            for neighbor in adjacency[vertex]:
                if neighbor > start and not ((seen >> neighbor) & 1):
                    stack.append((neighbor, path + (neighbor,), seen | (1 << neighbor)))
    return None


def distances(adjacency, source):
    result = [-1] * len(adjacency)
    result[source] = 0
    queue = deque([source])
    while queue:
        vertex = queue.popleft()
        for neighbor in adjacency[vertex]:
            if result[neighbor] == -1:
                result[neighbor] = result[vertex] + 1
                queue.append(neighbor)
    assert min(result) >= 0
    return result


def inspect(adjacency, terminals, original_tau):
    assert max(map(len, adjacency)) <= 3
    assert all(len(adjacency[t]) <= 2 for t in terminals)
    cycle = cycle_witness(adjacency)
    if cycle is not None:
        return {"reason": "forbidden_cycle", "length": len(cycle), "vertices": list(cycle)}
    spectra = path_spectra(adjacency, terminals)
    for pair, witnesses in spectra.items():
        for length, path in sorted(witnesses.items()):
            if not allowed(length):
                return {"reason": "forbidden_terminal_path", "pair": pair,
                        "length": length, "vertices": list(path)}
    ds = [distances(adjacency, terminal) for terminal in terminals]
    tau = min(sum(row[v] for row in ds) for v in range(len(adjacency)))
    if tau < original_tau:
        return {"reason": "shorter_connecting_tree", "steiner_edges": tau}
    return {"reason": "allowed", "path_length_sets": {
        pair: sorted(witnesses) for pair, witnesses in spectra.items()}}


def components(adjacency):
    seen = set()
    result = []
    for start in range(len(adjacency)):
        if start in seen:
            continue
        component = {start}
        queue = [start]
        seen.add(start)
        for vertex in queue:
            for neighbor in adjacency[vertex]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    component.add(neighbor)
                    queue.append(neighbor)
        result.append(sorted(component))
    return result


def check_shape(arms):
    base, labels, terminals, positions = tree(arms)
    tau = sum(arms)
    sites = [v for v in range(len(base))
             if len(base[v]) < (2 if v in terminals else 3)]
    repeated = []
    edge_checks = []
    permitted = []
    for a, b in combinations(sites, 2):
        graph = copy_graph(base)
        add_vertex(graph, [a, b])
        verdict = inspect(graph, terminals, tau)
        assert verdict["reason"] != "allowed", (arms, a, b, "repeated contact")
        repeated.append({"contacts": [labels[a], labels[b]], **verdict})

        graph = copy_graph(base)
        xa = add_vertex(graph, [a])
        xb = add_vertex(graph, [b, xa])
        verdict = inspect(graph, terminals, tau)
        edge_checks.append({"contacts": [labels[a], labels[b]], **verdict})
        if verdict["reason"] == "allowed":
            permitted.append((a, b))

    expected = []
    for arm, length in zip("abc", arms):
        for i in range(1, length - 2):
            expected.append((positions[(arm, i)], positions[(arm, i + 3)]))
    assert set(permitted) == set(expected), (arms, permitted, expected)
    contact_graph = [set() for _ in base]
    for a, b in permitted:
        contact_graph[a].add(b)
        contact_graph[b].add(a)
    component_orders = sorted(len(c) for c in components(contact_graph)
                              if any(contact_graph[v] for v in c))
    if arms == (1, 6, 6):
        assert max(map(len, contact_graph)) == 1
        assert not contact_graph[terminals[0]]
    else:
        assert max(map(len, contact_graph)) <= 2
        assert max(component_orders) == 3

    stars = []
    two_contact_stars = []
    if arms == (1, 6, 6):
        for order in (2, 3):
            for contacts in combinations(sites, order):
                graph = copy_graph(base)
                xs = [add_vertex(graph, [contact]) for contact in contacts]
                add_vertex(graph, xs)
                verdict = inspect(graph, terminals, tau)
                # The proof uses at most two X-neighbors. The direct local
                # check actually excludes two as well, using C8 in the final
                # depth-four cases. No stronger global theorem is inferred.
                assert verdict["reason"] != "allowed", (arms, contacts, "Y star")
                record = {"contacts": [labels[v] for v in contacts], **verdict}
                (stars if order == 3 else two_contact_stars).append(record)

    return {"arms": list(arms), "tree_order": len(base), "terminals": terminals,
            "labels": labels, "potential_contacts": len(sites),
            "repeated_contact_checks": repeated,
            "single_contact_edge_checks": edge_checks,
            "permitted_contact_edges": [[labels[a], labels[b]] for a, b in permitted],
            "nontrivial_contact_component_orders": component_orders,
            "three_contact_Y_stars": stars,
            "two_contact_Y_stars": two_contact_stars}


def main():
    tree_triples = [list(t) for t in combinations_with_replacement(range(1, 31), 3)
                    if all(allowed(v) for v in t) and sum(t) <= 30
                    and sum(t) % 2 == 0 and t[0] + t[1] >= t[2]]
    assert tree_triples == [[7, 7, 12], [7, 7, 14]]
    shapes = [check_shape((1, 6, 6)), check_shape((0, 7, 7))]
    arithmetic_checks = 0
    for n, deficit in product(range(1, 35), range(8)):
        if (n + deficit) % 2 or n + deficit > 34:
            continue
        assert n * 2 + deficit * 3 < 76
        assert n * 9 + deficit * 11 < 322
        arithmetic_checks += 1
    summary = {
        "status": "PASS", "tree_path_triples": tree_triples,
        "repeated_contacts_excluded": sum(len(s["repeated_contact_checks"]) for s in shapes),
        "single_contact_edge_cases": sum(len(s["single_contact_edge_checks"]) for s in shapes),
        "permitted_edge_counts": [len(s["permitted_contact_edges"]) for s in shapes],
        "three_contact_Y_stars_excluded": len(shapes[0]["three_contact_Y_stars"]),
        "two_contact_Y_stars_excluded": len(shapes[0]["two_contact_Y_stars"]),
        "integer_deficit_cases": arithmetic_checks,
    }
    output = {"status": "PASS",
              "scope": "Exact local attachment checks for the written arbitrary-order proof; not a census of large blocks.",
              "summary": summary, "shapes": shapes,
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "proof_sha256": hashlib.sha256((HERE / "HOMOGENEOUS_GAP.md").read_bytes()).hexdigest()}
    (HERE / "check_homogeneous_gap.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
