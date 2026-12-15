"""Exploratory component enumeration; results are not a graph census."""
from itertools import combinations
import json
from pathlib import Path
import importlib.util
spec = importlib.util.spec_from_file_location("shape_checker", Path(__file__).with_name("check_shape_349.py"))
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)
tree, acceptable = checker.tree, checker.acceptable


def build(base, seq):
    graph = {v: set(adj) for v, adj in base.items()}
    for i, contact in enumerate(seq):
        name = f"X{i}"
        graph[name] = {contact}
        graph[contact].add(name)
        if i:
            previous = f"X{i-1}"
            graph[previous].add(name)
            graph[name].add(previous)
    return graph


def main():
    base, terminals = tree((3, 4, 9))
    cert = json.loads(Path(__file__).with_name("shape_349_certificate.json").read_text())
    sites = [v for v in base if v != "O"]
    contact_graph = {v: set() for v in sites}
    for u, v in cert["surviving_contact_edges"]:
        contact_graph[u].add(v)
        contact_graph[v].add(u)
    valid = {1: [(v,) for v in sites]}
    level = valid[1]
    length = 1
    while level:
        fresh = []
        for seq in level:
            for v in sorted(contact_graph[seq[-1]] - set(seq)):
                newseq = seq + (v,)
                ok, _ = acceptable(build(base, newseq), terminals, 16)
                if ok:
                    fresh.append(newseq)
        length += 1
        if fresh:
            valid[length] = fresh
        level = fresh
    unique = {str(n): [list(p) for p in ps if p <= p[::-1]] for n, ps in valid.items()}
    summary = {"component_counts": {n: len(ps) for n, ps in unique.items()},
               "maximum_component_size": max(valid), "components": unique}
    Path(__file__).with_name("contact_components_349.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
