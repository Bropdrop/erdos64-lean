"""Independent exact local checks for the (3,4,9) Steiner obstruction.

Standard library only.  No imported repository implementation.
This enumerates local ears, not arbitrary graphs or a counterexample census.
"""

from collections import deque
from itertools import combinations
import json
from pathlib import Path


def tree(arms):
    graph = {"O": set()}
    terminals = []
    for arm, length in zip("ABC", arms):
        prev = "O"
        for depth in range(1, length + 1):
            v = f"{arm}{depth}"
            graph[v] = {prev}
            graph[prev].add(v)
            prev = v
        terminals.append(prev)
    return graph, terminals


def add_ear(graph, u, v, length):
    out = {x: set(adj) for x, adj in graph.items()}
    previous = u
    for i in range(length - 1):
        x = f"X{i}"
        out[x] = {previous}
        out[previous].add(x)
        previous = x
    out[previous].add(v)
    out[v].add(previous)
    return out


def distances(graph, root):
    ds = {root: 0}
    todo = deque([root])
    while todo:
        v = todo.popleft()
        for w in graph[v]:
            if w not in ds:
                ds[w] = ds[v] + 1
                todo.append(w)
    return ds


def steiner(graph, terminals):
    ds = [distances(graph, x) for x in terminals]
    return min(sum(d[x] for d in ds) for x in graph)


def path_lengths(graph, start, end):
    result = set()
    todo = [(start, frozenset({start}), 0)]
    while todo:
        v, seen, length = todo.pop()
        if v == end:
            result.add(length)
            continue
        for w in graph[v] - seen:
            todo.append((w, seen | {w}, length + 1))
    return result


def cycle_lengths(graph):
    result = set()
    for u in sorted(graph):
        todo = [(u, frozenset({u}), 0)]
        while todo:
            v, seen, length = todo.pop()
            for w in graph[v]:
                if w == u and length >= 2:
                    result.add(length + 1)
                elif w > u and w not in seen:
                    todo.append((w, seen | {w}, length + 1))
    return result


def acceptable(graph, terminals, minimum_steiner):
    forbidden_paths = {}
    for u, v in combinations(terminals, 2):
        bad = sorted(n for n in path_lengths(graph, u, v)
                     if n != 7 and n < 12)
        if bad:
            forbidden_paths[f"{u}-{v}"] = bad
    bad_cycles = sorted(cycle_lengths(graph) & {3, 4, 8})
    tau = steiner(graph, terminals)
    return not forbidden_paths and not bad_cycles and tau >= minimum_steiner, {
        "forbidden_paths": forbidden_paths,
        "forbidden_cycles": bad_cycles,
        "steiner": tau,
    }


def main():
    graph, terminals = tree((3, 4, 9))
    assert steiner(graph, terminals) == 16
    sites = [v for v in graph if v != "O"]
    records = {}
    survivors = {}
    for length in (2, 3):
        rows = []
        kept = []
        for u, v in combinations(sites, 2):
            ok, evidence = acceptable(add_ear(graph, u, v, length), terminals, 16)
            row = {"contacts": [u, v], "accepted": ok, **evidence}
            rows.append(row)
            if ok:
                kept.append([u, v])
        records[str(length)] = rows
        survivors[str(length)] = kept
    assert survivors["2"] == []
    expected = {frozenset(e) for e in [
        ("A1", "B2"), ("A2", "B1"), ("B1", "B4"), ("B1", "C3"),
    ]}
    expected |= {frozenset((f"C{i}", f"C{j}"))
                 for i in range(1, 10) for j in range(i + 1, 10)
                 if j - i in (2, 3)}
    assert {frozenset(e) for e in survivors["3"]} == expected
    contact_graph = {v: set() for v in sites}
    for u, v in survivors["3"]:
        contact_graph[u].add(v)
        contact_graph[v].add(u)
    # Iterative degree <= 1 pruning gives the exact 2-core. Any cycle lies in it.
    core = {v: set(adj) for v, adj in contact_graph.items()}
    while True:
        remove = [v for v, adj in core.items() if len(adj) <= 1]
        if not remove:
            break
        for v in remove:
            for w in core.pop(v):
                core[w].discard(v)
    assert set(core) <= {f"C{i}" for i in range(1, 10)}
    data = {
        "scope": "All two- and three-edge ears between distinct noncentral sites of one (3,4,9) tree",
        "arms": [3, 4, 9], "steiner": 16, "contact_pairs_per_length": 120,
        "surviving_repeated_contacts": survivors["2"],
        "surviving_contact_edges": survivors["3"],
        "contact_graph_two_core": sorted(core),
        "maximum_cycle_supported_sites": 9,
        "minimum_outside_sites_for_D_at_most_7": 12,
        "all_checks_passed": True,
        "records": records,
    }
    destination = Path(__file__).with_name("shape_349_certificate.json")
    destination.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({k: v for k, v in data.items() if k != "records"}, indent=2))


if __name__ == "__main__":
    main()
