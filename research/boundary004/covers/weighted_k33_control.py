#!/usr/bin/env python3
"""Exact obstruction to replacing a common dyadic path length by mixed ones.

Subdivide the six off-diagonal edges of K3,3 once and leave a perfect matching
unsubdivided. Both the weighted core and expanded graph are independently
enumerated. This graph has minimum degree TWO and is NOT an EG counterexample.
"""
import json
from collections import Counter
from pathlib import Path


def cycles(adj):
    found = set()
    for start in adj:
        def walk(path):
            for v in adj[path[-1]]:
                if v == start and len(path) >= 3:
                    a = tuple(path)
                    b = (a[0],) + tuple(reversed(a[1:]))
                    found.add(min(a,b))
                elif v > start and v not in path:
                    walk(path + [v])
        walk([start])
    return sorted(found)


def main():
    weights = {(i,j+3): 1 if i == j else 2
               for i in range(3) for j in range(3)}
    core = {v: [] for v in range(6)}
    expanded = {v: [] for v in range(12)}
    paths = []
    next_v = 6
    def edge(adj,u,v):
        adj[u].append(v)
        adj[v].append(u)
    for (u,v),weight in weights.items():
        edge(core,u,v)
        if weight == 1:
            edge(expanded,u,v)
            paths.append([u,v])
        else:
            edge(expanded,u,next_v)
            edge(expanded,next_v,v)
            paths.append([u,next_v,v])
            next_v += 1
    assert next_v == 12
    core_cycles = cycles(core)
    weighted_lengths = [sum(weights[tuple(sorted((u,v)))]
                            for u,v in zip(c,c[1:]+c[:1])) for c in core_cycles]
    expanded_cycles = cycles(expanded)
    expected = Counter({6:3,7:6,9:2,10:3,12:1})
    assert Counter(weighted_lengths) == expected
    assert Counter(map(len,expanded_cycles)) == expected
    assert len(core_cycles) == len(expanded_cycles) == 15
    assert all(k & (k-1) for k in expected)
    assert sorted(map(len,expanded.values())) == [2]*6+[3]*6
    data = {
      "claim": "Individual dyadic path lengths do not preserve existence of dyadic cycles",
      "not_an_erdos_gyarfas_counterexample": True,
      "minimum_degree": 2,
      "core": "K3,3 on parts {0,1,2} and {3,4,5}",
      "weighted_edges": [[u,v,w] for (u,v),w in weights.items()],
      "replacement_paths": paths,
      "expanded_edges": [[u,v] for u in expanded for v in expanded[u] if u<v],
      "expanded_cycles": expanded_cycles,
      "cycle_length_counts": dict(sorted(expected.items())),
      "status": "PASS"
    }
    out = Path(__file__).with_name("weighted_k33_control.json")
    out.write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps({k:data[k] for k in ("claim","minimum_degree","cycle_length_counts","status")},indent=2))


if __name__ == "__main__":
    main()
