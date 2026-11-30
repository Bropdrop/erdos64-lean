#!/usr/bin/env python3
"""Independently verify the complete affine13 certificate without graph search.

Uses a direct edge predicate rather than the generator's adjacency builder.
Coverage checks are literal equality with the full Cartesian product.
The theoretical reduction to common multiplier +/-1 is in AFFINE13_PROOF.txt.
"""
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path


def adjacent(u, v, m, a, b, c):
    i, x = divmod(u, 13)
    j, y = divmod(v, 13)
    if i > j:
        i, j, x, y = j, i, y, x
    if i == 0 and j in (1, 2, 3):
        return x == y
    shifts = {(1, 2): a, (1, 3): b, (2, 3): c}
    return (i, j) in shifts and (y - m*x - shifts[(i, j)]) % 13 == 0


def verify(path):
    data = json.loads(path.read_text())
    assert data["format"] == "affine-k4-short-cycle-witnesses-v1"
    assert data["p"] == 13
    seen = set()
    counts = Counter()
    for row in data["cases"]:
        key = (row["m"], row["a"], row["b"], row["c"])
        assert key not in seen, ("duplicate", key)
        seen.add(key)
        m, a, b, c = key
        assert m in (1, -1) and all(0 <= x < 13 for x in (a, b, c))
        cycle = row["cycle"]
        assert len(cycle) in (4, 8, 16)
        assert all(type(v) is int and 0 <= v < 52 for v in cycle)
        assert len(set(cycle)) == len(cycle), ("not simple", key)
        assert all(adjacent(u, v, m, a, b, c)
                   for u, v in zip(cycle, cycle[1:] + cycle[:1])), ("nonedge", key)
        counts[(m, len(cycle))] += 1
    required = set(product((1, -1), range(13), range(13), range(13)))
    assert seen == required, ("coverage failure", len(seen), len(required))
    assert len(seen) == data["case_count"] == 4394
    expected = {(1,4):469, (1,8):768, (1,16):960,
                (-1,4):481, (-1,8):468, (-1,16):1248}
    assert counts == expected
    assert {(r["m"],r["length"]):r["count"]
            for r in data["first_cycle_length_counts"]} == expected
    return {"status": "PASS", "cases": len(seen), "all_cycles_simple": True,
            "cycle_lengths": [4,8,16],
            "coverage": "Every m in {1,-1} and every a,b,c in F13"}


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("affine_k4_13_witnesses.json")
    print(json.dumps(verify(path), indent=2))
