#!/usr/bin/env python3
"""Emit short paths certifying forbidden pairs in the last two nonempty levels."""
import argparse
import gzip
from itertools import combinations
import json
from pathlib import Path


def paths(graph):
    # Store one path for each possible first and last oriented edge.
    records = {}

    def extend(p):
        if len(p) in (3, 7):
            records[p[0], p[1], p[-2], p[-1]] = p
        if len(p) < 7:
            for j in graph[p[-1]]:
                if j not in p:
                    extend(p + [j])

    for i in range(len(graph)):
        extend([i])
    return list(records.values())


def witnesses(g):
    types = [(i,) for i in range(len(g))]
    types += [(i, j) for i, ns in enumerate(g) for j in ns if i < j]
    by_ends = {}
    for p in paths(g):
        by_ends.setdefault((p[0], p[-1]), []).append(p)
    output = []
    for a, b in combinations(types, 2):
        if set(a) & set(b):
            continue
        # A simple path can only use an edge incident to the start as its
        # first edge. The corresponding restriction applies to the end.
        choice = next((p for x in a for y in b for p in by_ends.get((x, y), [])
                       if p[1] not in a and p[-2] not in b), None)
        if choice:
            output.append([a, b, choice])
    return output


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", type=Path)
    root = ap.parse_args().directory
    for n in (14, 15):
        with gzip.open(root / f"b9-{n}.json.gz") as stream:
            graphs = json.load(stream)[2]
        rows = [witnesses(g) for g in graphs]
        data = json.dumps(rows, separators=(",", ":")).encode()
        (root / f"pairs-{n}.json.gz").write_bytes(gzip.compress(data, mtime=0))


if __name__ == "__main__":
    main()
