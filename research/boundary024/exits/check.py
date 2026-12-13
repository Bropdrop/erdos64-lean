"""Check exterior separation and the missing endpoint choice for the 52-vertex example."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "density"))
from control import graph

RADII = {
    11: 7, 12: 6, 13: 6, 15: 7, 16: 6, 17: 7, 19: 7, 20: 6, 21: 7,
    22: 7, 23: 6, 24: 7, 27: 7, 28: 7, 29: 7, 30: 7, 31: 4, 32: 4,
    35: 6, 36: 0, 37: 0, 38: 4, 39: 7, 40: 1, 42: 7, 43: 7, 44: 7,
    45: 7, 46: 0, 47: 4, 48: 4, 49: 3, 50: 0, 51: 6,
}
MINIMUM = [0, 1, 3, 7, 15, 31, 58, 65]


def require(condition, subject):
    if not condition:
        raise ValueError(subject)


def paths(g, start):
    # Depth-first search to the last unused vertex. Yield every prefix.
    seen = {start}

    def visit(v, parent):
        yield v, parent, len(seen) - 1
        for w in g[v]:
            if w not in seen:
                seen.add(w)
                yield from visit(w, v)
                seen.remove(w)
    yield from visit(start, None)


def main():
    g = graph()
    require(set(RADII) == {v for v, row in enumerate(g) if len(row) == 2}, "ports")
    require(all(len(row) in (2, 3) for row in g), "degrees")
    require(26 not in g[10] and not g[10].intersection(g[26]), "target pair")
    choices = {(d, parent) for v, parent, d in paths(g, 10)
               if v == 26 and d in (4, 8, 16, 32)}
    require(choices == {(8, 39), (16, 39), (32, 39)}, choices)

    lengths = {}
    for p in RADII:
        for v, parent, d in paths(g, p):
            if v in RADII and p < v:
                lengths.setdefault((p, v), set()).add(d)
    forbidden = set(range(2, 10)) | {16, 32, 64}
    pairs = 0
    bounds = 0
    for p, q in combinations(sorted(RADII), 2):
        pairs += 1
        for d in range(1, max(1, RADII[p]+RADII[q]) + 1):
            # A new edge cannot duplicate an edge of the example.
            if d == 1 and q in g[p]:
                continue
            require(any(d+t in forbidden for t in lengths[p, q]), (p, q, d))
            bounds += 1
    size = len(g) + sum(MINIMUM[r] for r in RADII.values())
    size += size % 2
    require(size == 1582, size)
    print("internal (length, last neighbor)", sorted(choices))
    print("pairs", pairs, "forbidden return lengths", bounds)
    print("radii", sorted(Counter(RADII.values()).items()), "minimum order", size)


if __name__ == "__main__":
    main()
