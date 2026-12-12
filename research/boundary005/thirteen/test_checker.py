#!/usr/bin/env python3
"""Independent root-list cross-check and negative controls for certificate parsing."""
from collections import defaultdict
from itertools import combinations_with_replacement
import gzip
import json
from pathlib import Path
import subprocess
import tempfile

import replay


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_roots():
    # Avoid the generator's partition recursion, choice of designated first
    # component and explicit offsets. Check the recorded roots directly.
    rows = json.loads((replay.ROOT / "results.json").read_text())
    by_partition = defaultdict(list)
    for row in rows:
        partner, *parts = row["args"]
        by_partition[tuple(sorted(parts))].append((partner, tuple(parts)))
    cap = max(map(sum, by_partition))
    expected = set()
    for d in range(1, cap + 1):
        allowed = [m for m in range(3, d + 1) if m != 4 and (d <= 16 or m != 8)]
        for k in range(1, d // 3 + 1):
            if d >= 16 and (d - k) % 2:
                continue
            for parts in combinations_with_replacement(allowed, k):
                if sum(parts) == d:
                    expected.add(parts)
    require(expected == set(by_partition), "missing or extra partition")
    for parts, roots in by_partition.items():
        if len(parts) == 1:
            n = 4 * parts[0]
            distances = {min(i, n - i) for i in range(n) if i % 4 == 2}
            require(sorted(y for y, _ in roots) == sorted(distances), "wrong shortest chords")
            continue
        source = roots[0][1][0]
        needed = list(parts)
        needed.remove(source)
        reached = []
        for y, ordered in roots:
            require(ordered[0] == source, "changed distinguished component")
            sizes = [m for m in ordered for _ in range(4 * m)]
            require(4 * source <= y < len(sizes) and y % 4 == 2, "wrong crossing chord")
            reached.append(sizes[y])
        require(sorted(reached) == sorted(set(needed)), "missing target size")
    print(f"Independent partition and root checks passed for {len(rows)} cases through d={cap}")


def controls():
    params = (2, 13)
    path = replay.STATIC / replay.key(params)
    proof = gzip.decompress(path.read_bytes())
    # Replace a nonzero first-row path by an impossible length-one word.
    row = bytearray(proof)
    index = next(i for i in range(1, 1 + 2 * 12, 2) if row[i] or row[i + 1])
    row[index:index+2] = bytes((2, 0))
    with tempfile.TemporaryDirectory() as tmp:
        program = replay.compile_cpp("checker", Path(tmp))
        for data, code in ((proof, 0), (proof[:-1], 1), (proof + b"x", 1),
                           (b"\x00" + proof[1:], 1), (bytes(row), 1)):
            result = subprocess.run([program, *map(str, params)], input=data, capture_output=True)
            require(result.returncode == code, "checker failed a positive or negative control")
    print("Verified control tree and rejected all four corruptions")


if __name__ == "__main__":
    check_roots()
    controls()
