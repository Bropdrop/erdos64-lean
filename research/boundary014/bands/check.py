#!/usr/bin/env python3
"""Verify every branch of the seam and two-rail certificates."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile

# rail lengths in vertices, link length, distinct targets, central edge
CASES = [(18, 18, 1, 0, 1), (9, 13, 1, 1, 0), (13, 10, 1, 0, 0),
         (11, 11, 2, 1, 0)] + [(k, k, 3, 1, 0) for k in range(3, 11)]
CASES += [(k, k, 1, 1, 0) for k in range(2, 9)] + [(11, 12, 3, 1, 0)]


def require(test, message):
    if not test:
        raise ValueError(message)


def verify(params, data):
    n, m, length, injective, seam = params
    a, b = (list(range(n)), list(range(n, n+m)))
    if seam:
        a, b = (list(range(0, 36, 2)), list(range(1, 36, 2)))
    graph = [{} for _ in range(n+m)]
    options = {}

    def edge(u, v, d):
        graph[u][v] = graph[v][u] = d

    for rail in (a, b):
        for u, v in zip(rail, rail[1:]):
            edge(u, v, 1)
    if seam:
        edge(a[0], b[0], 1)
        for rail, other in [(a, b), (b, a)]:
            for i, u in enumerate(rail[:6]):
                options[u] = [v for j, v in enumerate(other)
                              if (j < 15 or abs(j-i) <= 12) and v not in graph[u]]
    else:
        options = {u: b for u in a}

    count = Counter()
    pos = 0

    def node(required, used):
        nonlocal pos
        u = data[pos]
        pos += 1
        require(u in required, "pivot already covered")
        count[0] += 1
        for v in options[u]:
            if injective and v in used:
                continue
            require(v not in graph[u], "edge repeated")
            k = data[pos]
            pos += 1
            if not k:
                edge(u, v, length)
                node(required - {u, v}, used | {v})
                del graph[u][v], graph[v][u]
                continue
            vertices = [u, *data[pos:pos+k-1], v]
            pos += k-1
            require(len(vertices) == len(set(vertices)) == k+1, "nonsimple witness")
            total = length + sum(graph[x][y] for x, y in zip(vertices, vertices[1:]))
            require(total in ({4, 8, 16} if seam else {4, 8, 16, 32}), "incorrect length")
            count[total] += 1

    node(set(options), set())
    require(pos == len(data), "trailing bytes")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        cache = args.cache or Path(work)
        cache.mkdir(parents=True, exist_ok=True)
        gen = Path(work) / "generate"
        total = Counter()
        for row in CASES:
            words = list(map(str, row))
            tag = "-".join(words)
            target = cache / (tag+".bin")
            if target.exists():
                data = target.read_bytes()
            else:
                if not gen.exists():
                    subprocess.run(["g++", "-std=c++17", "-O3",
                                    str(Path(__file__).with_name("generate.cpp")),
                                    "-o", str(gen)], check=True)
                data = subprocess.check_output([str(gen), *words])
            counts = verify(row, data)
            if not target.exists():
                target.write_bytes(data)
            print(tag, dict(sorted(counts.items())), sha256(data).hexdigest(), flush=True)
            total.update(counts)
        print("Totals (0 nodes, remaining keys cycle lengths)", dict(sorted(total.items())))


if __name__ == "__main__":
    main()
