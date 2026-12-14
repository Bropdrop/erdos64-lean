"""Final grouping of a triangle and a decagon with two marks in common."""
from pathlib import Path
import sys
from functools import lru_cache

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parent / "merged"))
from blocks import join, graph, block as base, require


def canonical(line):
    _, k, o, *link = line.split()
    i, j, r, p, q, s = map(int, link)
    require(o == "O" and i < p, line)
    return k, i, p, ((q - j) if r == 0 else (j - q)) % 5, (-1)**(r^s)


def cases(path):
    return sorted(set(map(canonical, path.read_text().splitlines())))


D = cases(DIR / "remaining.txt")


@lru_cache(None)
def block(k):
    if isinstance(k, str):
        return base(k)
    t, i, p, q, sign = k
    return join(base(t), base('O'), [(i, 0, 1), (p, q, sign)])
