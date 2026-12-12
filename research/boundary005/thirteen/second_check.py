#!/usr/bin/env python3
"""Standalone Python replay of every static K4 certificate through 13 sheets.

Uses only the standard library. Both the root schedule and the partial
graphs are reconstructed independently of replay.py and the C++ programs.
"""
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 13


def required_roots():
    """Cut a row of d objects into parts in all possible ways."""
    roots = set()
    for d in range(1, LIMIT + 1):
        for mask in range(1 << (d - 1)):
            cuts = [0] + [i for i in range(1, d) if mask & (1 << (i - 1))] + [d]
            parts = sorted(b - a for a, b in zip(cuts, cuts[1:]))
            if set(parts) & {1, 2, 4}:
                continue
            if len(parts) == 1:
                for j in range(2, 4*d, 4):
                    roots.add((min(j, 4*d - j), d))
            else:
                source = min(parts, key=parts.count)
                parts.remove(source)
                for size in set(parts):
                    before = source + sum(m for m in parts if m < size)
                    roots.add((4*before + 2, source, *parts))
    return roots


def check(row):
    first_partner, *parts = row["args"]
    d = sum(parts)
    name = "_".join(map(str, (d, first_partner, *parts))) + ".bin.gz"
    proof = gzip.decompress((HERE / "certificates" / name).read_bytes())
    assert len(proof) == row["bytes"] and hashlib.sha256(proof).hexdigest() == row["sha256"]
    stream = iter(proof)
    stats = Counter()
    n = 4*d
    neighbors = []
    for m in parts:
        lo = len(neighbors)
        for i in range(4*m):
            neighbors.append([lo + (i-1) % (4*m), lo + (i+1) % (4*m)])

    def insert(x, y):
        assert len(neighbors[x]) == len(neighbors[y]) == 2 and (x-y) % 4 == 2
        neighbors[x].append(y)
        neighbors[y].append(x)

    def node():
        stats["nodes"] += 1
        x = next(stream)
        assert len(neighbors[x]) == 2  # impossible at a completion
        children = []
        for y in range(n):
            if len(neighbors[y]) != 2 or (x-y) % 4 != 2:
                continue
            if len(parts) == 1 and min((x-y) % n, (y-x) % n) < first_partner:
                continue
            code = next(stream) + 256 * next(stream)
            if code == 0:
                children.append(y)
                continue
            length = code.bit_length() - 1
            assert length in (3, 7, 15)
            path = [-1, x]  # initial sentinel is outside the vertex set
            for _ in range(length):
                options = [v for v in neighbors[path[-1]] if v != path[-2]]
                path.append(options[code % 2])
                code //= 2
            assert path[-1] == y and len(set(path)) == len(path)
            stats[f"c{length + 1}"] += 1
        for y in children:
            insert(x, y)
            node()
            neighbors[x].pop()
            neighbors[y].pop()

    insert(0, first_partner)
    node()
    assert next(stream, None) is None
    for key in ("nodes", "c4", "c8", "c16", "c32"):
        assert stats[key] == row[key]
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    rows = [r for r in json.loads((HERE / "results.json").read_text())
            if sum(r["args"][1:]) <= LIMIT]
    expected = required_roots()
    assert len(rows) == len(expected) and {tuple(r["args"]) for r in rows} == expected
    total = Counter()
    for record in rows:
        total.update(check(record))
    print(f"Verified {len(rows)} static roots through {LIMIT} sheets, {dict(total)}")
