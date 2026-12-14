"""Attainable lengths for circuits on the four merged block types. See README.md."""
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "doubles"))
from check import block, graph, require


def routes(k, i, j, factory=block):
    faces, marks = factory(k)
    g = graph(faces)
    first, last = marks[i], marks[j]

    def walk(v, seen):
        if v in last:
            extra = {r for r, (a, b) in enumerate(marks) if a in seen and b in seen}
            yield start, last.index(v), len(seen) - 1, extra
            return
        for w in g[v]:
            if w not in first and w not in seen:
                yield from walk(w, seen | {w})

    for start, v in enumerate(first):
        yield from walk(v, {v})


def cycles(k, i, factory=block):
    """For each possible exit, the increments available through the entrance mark."""
    faces, marks = factory(k)
    g = graph(faces)
    x, y = marks[i]
    out = [set() for _ in marks]

    def walk(v, seen):
        if v == y:
            if len(seen) > 2:
                for j, (a, b) in enumerate(marks):
                    if a in seen and b in seen:
                        out[j].add(len(seen) - 2)
            return
        for w in g[v]:
            if w not in seen:
                walk(w, seen | {w})

    walk(x, {x})
    return out


@lru_cache(None)
def options(k, mode="plain"):
    result = set()
    marks = range(len(block(k)[1]))
    for i, j in permutations(marks, 2):
        legs = list(routes(k, i, j))
        options = set()
        for x, y, d, extra in legs:
            if mode == "full":
                count = len(extra)
            elif mode == "one":
                count = int(len(extra) >= 5)
            else:
                count = 0
            for t in range(count + 1):
                options.add((x, y, d + 8*t))
        for twist in range(2):
            result.add(tuple(sorted((x ^ twist, y, d) for x, y, d in options)))
    return result


def local():
    for k in "OTBU":
        marks = range(len(block(k)[1]))
        for i in marks:
            inc = cycles(k, i)
            require(8 in inc[i], (k, i))
            require(sum(bool(v & {8, 12, 16}) for j, v in enumerate(inc) if i != j) >= 4, (k, i))
            require(16 in inc[i] or sum(8 in v for j, v in enumerate(inc) if i != j) >= 3, (k, i))
        for i, j in permutations(marks, 2):
            legs = list(routes(k, i, j))
            require(len({(x ^ y ^ d) % 2 for x, y, d, _ in legs}) == 1 + (k == "U"), (k, i, j))
            other = set(marks) - {i, j}
            if k != "U":
                for r in other:
                    require(any(d <= 7 and r not in s for _, _, d, s in legs), (k, i, j, r))
            require(len(set().union(*(s for _, _, d, s in legs if d <= 11))) >= 3, (k, i, j))
            for bit in range(2):
                require(min(d + (x ^ bit) for x, y, d, s in legs) <= (8 if k == "U" else 6),
                        (k, i, j, bit))
            if k == "U":
                require(any(20 <= d <= 27 for _, _, d, _ in legs), (i, j))
    print("All ordered mark pairs and all incoming detours verified.", flush=True)


def advance(s, paths):
    # Bit l in component i records a path ending at endpoint i with length l.
    a, b = s
    incoming = a | (b << 1), b | (a << 1)
    result = [0, 0]
    for x, y, d in paths:
        result[y] |= incoming[x] << d
    return tuple(sorted(result))


def reduce_states(states):
    keep = []
    for a, b in sorted(states, key=lambda t: t[0].bit_count() + t[1].bit_count()):
        if not any((a & x == x and b & y == y) or (a & y == y and b & x == x)
                   for x, y in keep):
            keep.append((a, b))
    return keep


def extend(states, kinds, mode="plain"):
    steps = set().union(*(options(k, mode) for k in kinds))
    return reduce_states({advance(s, p) for s in states for p in steps})


def close(states):
    return {a | b << 1 for x, y in states for a, b in ((x, y), (y, x))}


START = [(0, 1)]
HITS = (1 << 11) - 1 | sum(1 << p for p in [16, 32, 64, 128])
MOD = sum(1 << j for j in range(0, 512, 4))
EVEN = MOD | MOD << 2


def hit(states, fixed, targets, all_signed=False):
    for s in close(states):
        for h in fixed:
            t = s << h
            if all_signed or t & EVEN:
                require(t & targets, (h, t))


def bound(states, limit, flexible):
    # For every residue of the available parity, attain L and L+4.
    maximum = 0
    for s in close(states):
        for r in range(4):
            if flexible or s & ((MOD | MOD << 2) << (r % 2)):
                v = s & (s >> 4) & (MOD << r)
                require(v, (s, r))
                maximum = max(maximum, (v & -v).bit_length() - 1)
    require(maximum <= limit, maximum)
    print("segment bound", maximum, "states", len(states), flush=True)


def ordinary():
    states = START
    for _ in range(6):
        states = extend(states, "OTB")
    bound(states, 39, False)


def with_b():
    # The nth position of the free segment may be reversed to its first half.
    for j in (1, 2, 3):
        states = START
        for i in range(1, 7):
            states = extend(states, "B" if i == j else "OTB")
            if j > (i+1)//2:
                continue
            if i == 4:
                hit(states, range(1, 8), HITS)
            if i in (5, 6):
                hit(states, range(2, 20), HITS | 1 << 24 | 1 << 48 | 1 << 56)
        states = START
        for i in range(1, 6):
            states = extend(states, "B", "one") if i == j else extend(states, "OTB")
        hit(states, range(1, 8), HITS)
        print("B position", j, "passed", flush=True)


def with_u():
    states = extend(START, "U", "full")
    for _ in range(2):
        states = extend(states, "OTBU")
    hit(states, range(1, 33), HITS, True)
    print("U with short detours", len(states), flush=True)
    states = extend(START, "U")
    for n in range(2, 8):
        states = extend(states, "OTBU")
        if n == 3:
            bound(states, 33, True)
        if n == 6:
            for s in close(states):
                for h in range(1, 28):
                    t = s << h
                    starts = t & (t >> 4) & MOD
                    ok = any(starts & (((1 << (p+1)) - 1) ^ ((1 << max(0, p-52)) - 1))
                             for p in (16, 32, 64, 128))
                    require(t & HITS or ok, (t, h))
            print("U at order nine", len(states), flush=True)
    hit(states, range(1, 12), HITS | 1 << 24 | 1 << 48 | 1 << 56, True)
    print("U at order eight", len(states), flush=True)


if __name__ == "__main__":
    local()
    ordinary()
    with_b()
    with_u()
