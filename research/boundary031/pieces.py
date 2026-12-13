"""A three-face path and the grouped pieces from the matching theorem."""
from pathlib import Path
from functools import lru_cache
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "boundary030"
sys.path.insert(0, str(OLD / "higher"))
from blocksD import block as original, D, join, graph, require


@lru_cache(None)
def block(k):
    if k == "P":
        faces = [list(range(10)), list(range(4)) + list(range(10, 16)),
                 list(range(4, 8)) + list(range(16, 22))]
        marks = [(1, 2), (5, 6), (8, 9)] + [(i, i+1) for i in range(10, 22, 2)]
        return faces, marks
    if isinstance(k, tuple) and len(k) == 7:
        h, i, j, s, u, v, t = k
        return join(block("P"), block(h), [(i, j, (-1)**s), (u, v, (-1)**t)])
    return original(k)


def placements():
    rows = []
    for line in (HERE / "doubles/cases.txt").read_text().splitlines():
        k, *data = line.split()
        rows.append((k, *map(int, data)))
    return rows


E = placements()
