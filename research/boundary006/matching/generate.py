#!/usr/bin/env python3
"""Produce a matching-witness DAG, or exhibit a matching surviving the length cap."""

from collections import Counter
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def paths(neighbors, cap):
    """Enumerate one representative per simple cycle up to cap."""
    def visit(path, used):
        for w in neighbors[path[-1]]:
            if w == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            if len(path) < cap and w > path[0] and not (used >> w & 1):
                yield from visit(path + (w,), used | (1 << w))

    for v in range(len(neighbors)):
        yield from visit((v,), 1 << v)


def prove(neighbors, cap):
    """Try to cover every nonempty matching by a faithful positive-gap witness.

    On failure a surviving matching is valid for the cap only. On success the
    result is a proof DAG, regardless of the cap used to find it.
    """
    edges = [(i, j) for i, adj in enumerate(neighbors) for j in adj if i < j]
    bits = {p: 1 << i for i, (u, v) in enumerate(edges) for p in ((u, v), (v, u))}
    blocked = [sum(1 << j for j, f in enumerate(edges) if set(e) & set(f))
               for e in edges]
    witnesses = []
    for c in paths(neighbors, cap):
        length = len(c)
        gap = length - 2**(length.bit_length() - 1)
        if not gap or length < 5:
            continue
        on = sum(bits[u, v] for u, v in zip(c, c[1:] + c[:1]))
        inside = sum(1 << i for i, (x, y) in enumerate(edges) if x in c and y in c)
        witnesses.append((on, gap, inside ^ on, c))
    witnesses.sort(key=lambda row: len(row[3]))
    nodes = {}

    def visit(mask, unavailable):
        if mask in nodes:
            return
        fewest = len(edges) + 1
        best = None
        for on, gap, chords, c in witnesses:
            if (on & mask).bit_count() != gap or chords & mask:
                continue
            candidates = (on | chords) & ~unavailable
            if candidates.bit_count() < fewest:
                fewest = candidates.bit_count()
                best = (c, candidates)
                if fewest == 0:
                    break
        if best is None:
            selected = [edge for i, edge in enumerate(edges) if mask >> i & 1]
            raise ValueError(f"No faithful witness through length {cap} for {selected}")
        nodes[mask], choices = best
        while choices:
            bit = choices & -choices
            choices -= bit
            visit(mask | bit, unavailable | blocked[bit.bit_length() - 1])

    for i, (x, y) in enumerate(edges):
        if not set(neighbors[x]) & set(neighbors[y]):
            visit(1 << i, blocked[i])
    return nodes


if __name__ == "__main__":
    graph = json.loads((ROOT / "g34.json").read_text())
    proof = prove(graph, 14)
    with (ROOT / "matching.txt").open("w", encoding="ascii", newline="\n") as stream:
        for mask, cycle in sorted(proof.items()):
            print(f"{mask:x}", *cycle, file=stream)
    print(len(proof), "nodes", sorted(Counter(len(c) for c in proof.values()).items()))
