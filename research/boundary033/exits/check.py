"""Endpoint restrictions on a path of wide contacts."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.boundary030.chains.check import graph, issue, orderings, pairs, prune, require


def triangles():
    count = 0
    for a, b, c in product((1, 2), (1, 2), (1, 3)):
        h = (1, 3, 1)
        gaps = ((c, 8-c), (a, 6-a), (b, 6-b))
        for twists, ends in orderings(3):
            require(issue(graph(h, ends, gaps), 3), (gaps, twists))
            count += 1
    print("two singleton links to consecutive interior faces rejected", count)
    count = 0
    for a, c in product((1, 3), (2, 4)):
        h = (1, 3, 1)
        gaps = ((c, 8-c), (a, 6-a), (1, 5))
        for twists, ends in orderings(3):
            require(issue(graph(h, ends, gaps), 3), (gaps, twists))
            count += 1
    print("far center and first interior singleton rejected", count)


def masks():
    states = defaultdict(set)
    for w, b in product((1, 3), repeat=2):
        for d, e in pairs(w, b):
            states[w, b, int(w == 1), 1].add((1 << d, 0))
    targets = sum(1 << i for i in (2, 4, 6, 8, 10, 16, 32, 64, 128, 256))
    for m in range(2, 30):
        nxt = defaultdict(set)
        for (w, a, k, t), row in states.items():
            k += int(a == 1)
            if k > 2:
                continue
            for b in (1, 3):
                for d, e in pairs(a, b):
                    for x, y in row:
                        for i, j in ((x, y), (y, x)):
                            p = (i | j << a) << d
                            q = (j | i << a) << e
                            nxt[w, b, k, t].add((p, q))
                            if t < 3:
                                nxt[w, b, k, t+1].add((p, 0))
        states = {key: list(prune(row)) for key, row in nxt.items()}
        for (w, b, k, t), row in states.items():
            if w == b and k in (1, 2) and t in (2, 3) and m >= 16:
                for x, y in row:
                    for z in (x | y << w, y | x << w):
                        require(z.bit_length() % 2 == 0 or z & targets, (m, k, t, z))
    print("protected lengths 16 to 29, one or two thin joins, two or three protections")


if __name__ == "__main__":
    triangles()
    masks()
