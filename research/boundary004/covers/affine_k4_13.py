#!/usr/bin/env python3
"""Generate explicit short-cycle witnesses for every reduced affine K4 13-cover.

Run: python affine_k4_13.py [output.json]
No third-party dependencies. This is a finite proof certificate generator,
not an exhaustive search of arbitrary S_13-valued covers.
"""
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

P = 13


def graph(m, a, b, c):
    adj = [[] for _ in range(4 * P)]

    def add(u, v):
        adj[u].append(v)
        adj[v].append(u)

    for x in range(P):
        for color in (1, 2, 3):
            add(x, color * P + x)
        add(P + x, 2 * P + (m * x + a) % P)
        add(P + x, 3 * P + (m * x + b) % P)
        add(2 * P + x, 3 * P + (m * x + c) % P)
    return adj


def find_cycle(adj, length):
    for start in range(len(adj)):
        path = [start]

        def visit(mask):
            u = path[-1]
            if len(path) == length:
                return path.copy() if start in adj[u] else None
            for v in adj[u]:
                if v > start and not (mask >> v) & 1:
                    path.append(v)
                    result = visit(mask | (1 << v))
                    if result is not None:
                        return result
                    path.pop()
            return None

        result = visit(1 << start)
        if result is not None:
            return result
    return None


def generate():
    cases = []
    counts = Counter()
    for m in (1, -1):
        for a, b, c in product(range(P), repeat=3):
            adj = graph(m, a, b, c)
            for length in (4, 8, 16):
                witness = find_cycle(adj, length)
                if witness is not None:
                    counts[(m, length)] += 1
                    cases.append({"m": m, "a": a, "b": b, "c": c,
                                  "cycle": witness})
                    break
            else:
                raise RuntimeError(f"No witness found: {(m, a, b, c)}")
    return {
        "format": "affine-k4-short-cycle-witnesses-v1",
        "p": P,
        "vertex_encoding": "13*color+sheet; color=0..3; sheet=0..12",
        "edges": "0x--ix for i=1,2,3; 1x--2(mx+a); 1x--3(mx+b); 2x--3(mx+c)",
        "cycle_convention": "Distinct vertex list, with implicit final edge back to first",
        "case_count": len(cases),
        "first_cycle_length_counts": [
            {"m": m, "length": length, "count": counts[(m, length)]}
            for m in (1, -1) for length in (4, 8, 16)
        ],
        "cases": cases,
    }


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("affine_k4_13_witnesses.json")
    data = generate()
    out.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(json.dumps({k: data[k] for k in ("case_count", "first_cycle_length_counts")}, indent=2))
