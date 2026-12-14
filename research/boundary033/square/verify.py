"""An eligible square with a triangle group facing a path or ring."""
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.boundary031.short.profiles import masks, require


def bits(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


@lru_cache(200000)
def sums(x, y):
    if x.bit_count() > y.bit_count():
        x, y = y, x
    c = 0
    for j in bits(x):
        c |= y << j
    return c


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (sums(a, e) | sums(b, g), sums(a, f) | sums(b, h),
            sums(c, e) | sums(d, g), sums(c, f) | sums(d, h))


def union(x, y):
    return tuple(a | b for a, b in zip(x, y))


def prune(rows):
    known = []
    for row in sorted(set(rows), key=lambda x: sum(t.bit_count() for t in x)):
        if not any(a & row[0] == a and b & row[1] == b and c & row[2] == c and d & row[3] == d
                   for a, b, c, d in known):
            known.append(row)
    return known


def neighbors(k, terminal):
    return set((full, cut) for i, j, _, full, cuts, _ in masks(k)
               if k == "O" or (i, j)[terminal] == 0 for cut in cuts.values())


def parity(x):
    require(all(x), x)
    bit = next(bits(x[0])) % 2
    for i, mask in enumerate(x):
        require(all((t ^ i ^ (i >> 1)) % 2 == bit for t in bits(mask)), x)
    return bit


def three_blocks():
    centers = prune(full for k in "RSVWX" for _, _, _, full, _, _ in masks(k))
    print("triangle matrices", len(centers), flush=True)
    rows = []
    for left in "OT":
        for right in "OT":
            data = set()
            for b, cut_b in neighbors(left, 1):
                for d, cut_d in neighbors(right, 0):
                    for a in centers:
                        # Avoid the chord at B or D. Include both outer unit joins.
                        via = union(mul(mul(cut_b, a), d), mul(mul(b, a), cut_d))
                        data.add(mul((1, 2, 2, 1), via))
            kept = prune(data)
            print(left, right, "products", len(data), "minimal", len(kept), flush=True)
            rows.extend(kept)
    rows = prune(rows)
    for row in rows:
        parity(row)
        for x in row:
            values = list(bits(x))
            require(values[0] <= 21 and values[-1] >= 41, values)
            require(all(b - a <= 8 for a, b in zip(values, values[1:])), values)
    oriented = prune(tuple(x[i ^ s] for i in range(4)) for x in rows for s in range(4))
    print("three blocks", len(rows), "oriented", len(oriented), flush=True)
    return oriented


def opposite(n, protected):
    states = [(1, 0, 0, 1)]
    for i in range(n):
        new = set()
        a = 1 if i == 0 else 3
        b = 1 if i == n - 1 else 3
        for d in range(1, 10 - a - b):
            if a == b == 3 and d == 2:
                continue
            if protected and not i and d != 1:
                continue
            e = 10 - a - b - d
            face = (1 << d, 0, 0, 0 if protected and not i else 1 << e)
            for x in states:
                t = mul(x, face)
                if i < n - 1:
                    t = mul(t, (1, 8, 8, 1))
                new.add(t)
        states = prune(new)
    return states


def targets(x):
    goal = sum(1 << i for i in (*range(2, 11, 2), 16, 32, 64, 128))
    return tuple(sum_masks(goal, x[i]) for i in (0, 2, 1, 3))


@lru_cache(None)
def sum_masks(goal, x):
    mask = 0
    for i in bits(x):
        mask |= goal >> i
    return mask


def small(rows):
    # Every opposite route has at least one path from end zero.
    groups = [[], []]
    for x in rows:
        groups[parity(x)].append(targets(x))
    for n in range(1, 12):
        for fixed in (False, True) if n >= 7 else (False,):
            states = opposite(n, fixed)
            count = 0
            for v in states:
                a, b, c, d = v
                tag = next(bits(a)) % 2
                for w, x, y, z in groups[tag]:
                    require(a & w or b & x or c & y or d & z, (n, fixed, v, (w, x, y, z)))
                    count += 1
            print("order", n, "protected", int(fixed), "rows", len(states),
                  "eligible", count, flush=True)


def strips():
    rung = (1, 8, 8, 1)
    states = {rung}
    for n in range(1, 18):
        states = {mul(mul(x, (1 << j, 0, 0, 1 << (4 - j))), rung)
                  for x in states for j in (1, 3)}
        if n in (16, 17):
            lo, hi = (36, 79) if n == 16 else (39, 84)
            for x in states:
                parity(x)
                for mask in x:
                    p = next(bits(mask)) % 2
                    require(all(mask >> j & 1 for j in range(lo, hi + 1) if j % 2 == p), x)
            print("strip", n, "states", len(states), "interval", lo, hi, flush=True)


if __name__ == "__main__":
    strips()
    small(three_blocks())
