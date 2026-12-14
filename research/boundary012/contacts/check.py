#!/usr/bin/env python3
"""Verify each byte of the short-contact certificates, generating missing streams."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def verify(n, span, data):
    cycle = n != (36 if span == 8 else 39)
    required = set(range(n)) if cycle else set(range(span, n-span))
    graph = [set() for i in range(n)]
    for i in range(n - 1 + int(cycle)):
        graph[i].add((i+1) % n)
        graph[(i+1) % n].add(i)
    contacts = []
    for i in range(n):
        ends = {i + sign*d for sign in (-1, 1) for d in range(2, span+1)}
        if cycle:
            ends = {v % n for v in ends}
        ends = {v for v in ends if 0 <= v < n and v != i and v not in graph[i]}
        contacts.append(sorted(ends))
    stats = Counter()
    pos = 0

    def check_savings():
        # Enumerate simple 8-to-30 paths lying entirely in the closed interval.
        need = set(range(13, 23))

        def visit(u, seen):
            if u == 30:
                need.discard(len(seen)-1)
            else:
                for v in graph[u]:
                    if need and 8 <= v <= 30 and v not in seen:
                        visit(v, seen | {v})

        visit(8, {8})
        require(not need, ("missing lengths", need))

    def node():
        nonlocal pos
        u = data[pos]
        pos += 1
        if u == 255:
            require(not required and span == 9 and n == 39, "illegal path leaf")
            check_savings()
            stats[255] += 1
            return
        require(u in required, ("covered pivot", u))
        stats[0] += 1
        for v in contacts[u]:
            require(v not in graph[u], "edge already present")
            k = data[pos]
            pos += 1
            if k == 0:
                graph[u].add(v)
                graph[v].add(u)
                both = v in required
                required.difference_update((u, v))
                node()
                required.add(u)
                if both:
                    required.add(v)
                graph[u].remove(v)
                graph[v].remove(u)
            else:
                require(k in (3, 7, 15), ("invalid distance", k))
                walk = [u, *data[pos:pos+k-1], v]
                pos += k - 1
                require(len(walk) == len(set(walk)) == k+1, "walk is not simple")
                require(all(b in graph[a] for a, b in zip(walk, walk[1:])), "nonedge")
                stats[k+1] += 1

    node()
    require(pos == len(data), "unexpected trailing bytes")
    return stats


def sharpness():
    # All 19 vertices 8..26 have contacts, but no C4, C8 or C16.
    graph = [set() for i in range(35)]
    for i in range(34):
        graph[i].add(i+1)
        graph[i+1].add(i)
    for i, j in ((5, 9), (6, 12), (8, 10), (11, 15), (13, 17), (14, 20),
                 (16, 18), (19, 25), (21, 23), (22, 26), (24, 32)):
        require(2 <= j-i <= 8, "span")
        graph[i].add(j)
        graph[j].add(i)
    require(all(len(graph[i]) >= 3 for i in range(8, 27)), "missing contact")

    def visit(first, u, seen):
        if len(seen) in (4, 8, 16):
            require(first not in graph[u], "unexpected short dyadic cycle")
        if len(seen) < 16:
            for w in graph[u]:
                if w > first and w not in seen:
                    visit(first, w, seen | {w})

    for first in range(len(graph)):
        visit(first, first, {first})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="save and reuse verified streams by order")
    args = parser.parse_args()
    sharpness()
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        cache = args.cache or temp
        cache.mkdir(parents=True, exist_ok=True)
        binary = temp / "generate"
        totals = Counter()
        parameters = [(8, n) for n in range(3, 37) if n not in (4, 8, 16, 32)]
        parameters += [(9, n) for n in (3, 6, 12, 24, 39)]
        for span, n in parameters:
            file = cache / f"span{span}-{n}.bin"
            if file.exists():
                data = file.read_bytes()
            else:
                if not binary.exists():
                    subprocess.run(["g++", "-std=c++17", "-O3", str(Path(__file__).with_name("generate.cpp")),
                                    "-o", str(binary)], check=True)
                data = subprocess.check_output([str(binary), str(n), str(span)])
            counts = verify(n, span, data)
            if not file.exists():
                file.write_bytes(data)
            print("path" if (span, n) in ((8, 36), (9, 39)) else "cycle",
                  span, n, counts[0], counts[255], sha256(data).hexdigest(), flush=True)
            totals.update(counts)
        print("Totals (0 pivots, 4/8/16 closures, 255 flexible leaves)", dict(sorted(totals.items())))


if __name__ == "__main__":
    main()
