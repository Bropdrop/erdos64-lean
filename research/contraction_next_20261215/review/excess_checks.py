"""Finite support and hypothesis controls for the third-terminal excess lemmas.

No graph enumeration completeness is claimed. The arbitrary-order proof is
THREE_TERMINAL_EXCESS.md. This standard-library checker uses exact shortest
distances and exhaustive simple-path lengths on certified representatives and
explicit path, tripod, cycle, and pendant-cycle controls.
"""

from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import hashlib
import json


HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
REPRESENTATIVES = RESEARCH / "twelve_blocks" / "representatives.json"


def adjacency(n, edges):
    result = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and b not in result[a]
        result[a].add(b)
        result[b].add(a)
    assert max(map(len, result)) <= 3
    return result


def distances(adj, root):
    ds = [-1] * len(adj)
    ds[root] = 0
    queue = deque([root])
    while queue:
        a = queue.popleft()
        for b in adj[a]:
            if ds[b] < 0:
                ds[b] = ds[a] + 1
                queue.append(b)
    assert -1 not in ds
    return ds


def simple_path_lengths(adj, start, finish):
    found = set()

    def visit(a, seen, length):
        if a == finish:
            found.add(length)
            return
        for b in adj[a]:
            if not (seen >> b & 1):
                visit(b, seen | (1 << b), length + 1)

    visit(start, 1 << start, 0)
    return found


def assert_cycle_hypotheses(adj):
    for start in range(len(adj)):
        def visit(a, seen, vertices):
            assert not (vertices in (3, 4, 8) and start in adj[a]), (
                "forbidden cycle", vertices, start)
            if vertices == 8:
                return
            for b in adj[a]:
                if b > start and not (seen >> b & 1):
                    visit(b, seen | (1 << b), vertices + 1)
        visit(start, 1 << start, 1)


def tripod(arms):
    edges = []
    n = 1
    for length in arms:
        current = 0
        for _ in range(length):
            edges.append((current, n))
            current = n
            n += 1
    return n, edges


def control_graphs():
    for length in (2, 3, 5, 8, 12, 20):
        yield {"id": f"path_{length}", "kind": "path",
               "n": length + 1,
               "edges": [(i, i + 1) for i in range(length)]}
    for arms in ((1, 1, 1), (1, 2, 3), (1, 6, 6), (2, 3, 4),
                 (3, 3, 4), (1, 7, 7)):
        n, edges = tripod(arms)
        yield {"id": "tripod_" + "_".join(map(str, arms)), "kind": "tripod",
               "n": n, "edges": edges}
    for length in (5, 6, 7, 9, 10, 11, 12, 13, 16, 17):
        edges = [(i, (i + 1) % length) for i in range(length)]
        yield {"id": f"cycle_{length}", "kind": "cycle",
               "n": length, "edges": edges}
    for length in (5, 6, 9):
        edges = [(i, (i + 1) % length) for i in range(length)]
        edges.extend([(0, length), (2, length + 1)])
        yield {"id": f"pendant_cycle_{length}", "kind": "pendant_cycle",
               "n": length + 2, "edges": edges}


def check_graph(graph):
    n = graph["n"]
    adj = adjacency(n, graph["edges"])
    assert_cycle_hypotheses(adj)
    deficit = sum(3 - len(neighbors) for neighbors in adj)
    terminal = [a for a in range(n) if len(adj[a]) <= 2]
    ds = {a: distances(adj, a) for a in terminal}
    counts = Counter()
    minima = {}

    def retain(label, slack, p, q, w, e):
        assert slack >= 0, (graph["id"], label, p, q, w, e, slack)
        counts[label] += 1
        if label not in minima or slack < minima[label]["slack"]:
            minima[label] = {
                "slack": slack, "terminals": [p, q, w],
                "pair_distance": ds[p][q],
                "other_distances": [ds[p][w], ds[q][w]], "excess": e,
            }

    for p, q in combinations(terminal, 2):
        lengths = simple_path_lengths(adj, p, q)
        d = ds[p][q]
        assert min(lengths) == d
        gap3 = all(d + j not in lengths for j in range(1, 4))
        gap5 = all(d + j not in lengths for j in range(1, 6))
        for w in terminal:
            if w == p or w == q:
                continue
            e = ds[p][w] + ds[q][w] - d
            assert e >= 0
            correction = 0 if e == 0 else 3 if e == 1 else 4
            label = "general_e0" if e == 0 else "general_e1" if e == 1 else "general_e_ge2"
            retain(label, 3 * n + 4 * deficit - 7 * d - 15 - correction,
                   p, q, w, e)
            if gap3:
                rhs = 3 * d + (9 if e > 0 else 7)
                retain("gap3_strict" if e else "gap3_e0",
                       n + 2 * deficit - rhs, p, q, w, e)
            if gap5:
                rhs = 7 * d + (22 if e > 0 else 17)
                retain("gap5_strict" if e else "gap5_e0",
                       2 * n + 5 * deficit - rhs, p, q, w, e)
    return {"id": graph["id"], "kind": graph.get("kind", "certified_B12"),
            "n": n, "deficit": deficit, "terminal_count": len(terminal),
            "counts": dict(sorted(counts.items())), "minimum_slack_witnesses": minima}


def main():
    source = json.loads(REPRESENTATIVES.read_text())
    graphs = source["representatives"] + list(control_graphs())
    records = [check_graph(graph) for graph in graphs]
    summary = Counter()
    for record in records:
        summary.update(record["counts"])
    assert summary["general_e1"] > 0
    assert summary["general_e_ge2"] > 0
    assert summary["gap3_strict"] > 0
    assert summary["gap5_strict"] > 0

    negative_controls = []
    for length in (2, 3, 5, 8, 12, 20):
        n, deficit = length + 1, length + 3
        assert 3 * n + 4 * deficit == 7 * length + 15
        assert n + 2 * deficit == 3 * length + 7
        assert 2 * n + 5 * deficit == 7 * length + 17
        negative_controls.append({
            "graph": f"path_{length}", "terminals": [0, length, 1], "excess": 0,
            "incorrect_strict_general_slack": -3,
            "incorrect_strict_gap3_slack": -2,
            "incorrect_strict_gap5_slack": -5,
        })

    result = {
        "status": "PASS",
        "scope": "Exact checks on 10 certified B12 representatives and 25 explicit control graphs, not an enumeration of all graphs.",
        "representatives_sha256": hashlib.sha256(REPRESENTATIVES.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "graph_count": len(records), "summary": dict(sorted(summary.items())),
        "strictness_negative_controls": negative_controls,
        "records": records,
    }
    (HERE / "excess_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("status", "graph_count", "summary")}, indent=2))


if __name__ == "__main__":
    main()
