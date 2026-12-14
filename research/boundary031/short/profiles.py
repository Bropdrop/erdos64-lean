"""Build the ordered matrices, retaining all placements behind each reduced row."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from pieces import OLD, block, graph, require

EXTRA = "RSVWXQ"


def canonical(k, i, j):
    if k == "O":
        return i == 0 and j in (1, 2)
    if k == "P":
        r = [1, 0, 2, 8, 7, 6, 5, 4, 3]
        return (i, j) < (r[i], r[j])
    if k == "T":
        def image(h, r, s):
            if h == 0:
                return 0
            p, q = divmod(h - 1, 3)
            return 1 + 3 * (p ^ s) + (2 - q if r else q)
        return (i, j) == min((image(i, r, s), image(j, r, s))
                            for r, s in product(range(2), repeat=2))
    return True


def masks(k):
    """Each row records full paths, deletions, and optional detours at U."""
    faces, marks = block(k)
    g = graph(faces)
    for i, j in permutations(range(len(marks)), 2):
        if not canonical(k, i, j):
            continue
        first, last = marks[i], marks[j]
        full, more = [0] * 4, [0] * 4
        choices = {h: [0] * 4 for h in range(len(marks)) if h != i and h != j}
        if k in EXTRA or k == "U":
            choices = {}

        def dfs(v, seen, n):
            if v in last:
                t = 2 * a + last.index(v)
                bits = 1 << n
                full[t] |= bits
                full[t ^ 1] |= bits << 1
                for h, x in choices.items():
                    if not seen >> marks[h][0] & 1:
                        x[t] |= bits
                        x[t ^ 1] |= bits << 1
                if k == "U" and max(i, j) < 5:
                    for u, _ in marks[5:]:
                        if seen >> u & 1:
                            bits |= bits << 8
                    more[t] |= bits
                    more[t ^ 1] |= bits << 1
                return
            for w in g[v]:
                if not seen >> w & 1:
                    dfs(w, seen | (1 << w), n + 1)

        for a, v in enumerate(first):
            dfs(v, (1 << first[0]) | (1 << first[1]), 0)
        for s in (0, 1):
            def mask(x):
                return tuple(x[r ^ s] & ((1 << 64) - 1) for r in range(4))
            yield i, j, s, mask(full), {h: mask(x) for h, x in choices.items()}, mask(more)


@lru_cache(None)
def returns(k):
    faces, marks = block(k)
    g = graph(faces)
    out = []
    for a, b in marks:
        lengths = set()

        def walk(v, seen, n):
            if v == b:
                if n > 1:
                    lengths.add(n)
                return
            for w in g[v]:
                if not seen >> w & 1:
                    walk(w, seen | (1 << w), n + 1)

        walk(a, 1 << a, 0)
        require(9 in lengths, k)
        out.append(lengths)
    return out


def compatible(x, y):
    return not any(a + b in (16, 32, 64) for a in x for b in y)


def links():
    require(not any(compatible(x, y) for x in returns("P") for y in returns("B")), "PB")
    require(not any(compatible(x, returns("U")[9]) for x in returns("P")), "PU9")
    for k in EXTRA:
        for x in returns(k):
            for h, allowed in [("P", ()), ("B", ()), ("U", (5,)), ("T", (0,))]:
                for j, y in enumerate(returns(h)):
                    require(j in allowed or not compatible(x, y), (k, h, j))


def flag(k, i):
    return k == "O" or k == "U" and i == 5 or k == "T" and i == 0


class Profile:
    def __init__(self, k, full):
        self.k = k
        self.full = full
        self.occurrences = []
        self.cuts = defaultdict(list)
        self.more = set()
        self.flags = 0

    def update(self, i, j, s, choices, more):
        self.occurrences.append((self.k, i, j, s))
        for h, x in choices.items():
            self.cuts[x].append((self.k, i, j, s, h))
        if self.k == "U":
            if max(i, j) >= 5:
                self.flags |= 4
            else:
                self.more.add(more)
        self.flags |= int(flag(self.k, i)) + 2 * int(flag(self.k, j))

    def lines(self):
        require(all(self.full), self.k)
        if self.k not in "UQ":
            for r, v in enumerate(self.full):
                b = (self.full[0] & -self.full[0]).bit_length() - 1
                p = (b ^ (r >> 1) ^ r) & 1
                require(not (v >> (1 - p)) & 0x5555555555555555, self.k)
        yield self.k, self.flags, len(self.cuts), len(self.more), *self.full
        yield from self.cuts
        yield from sorted(self.more)


def profiles():
    rows = {}
    for k in "POTBU" + EXTRA:
        for i, j, s, m, c, d in masks(k):
            if (k, m) not in rows:
                rows[k, m] = Profile(k, m)
            rows[k, m].update(i, j, s, c, d)
    return list(rows.values())
