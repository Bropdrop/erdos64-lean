"""Signed and flexible path profiles. See README.md."""
from functools import cache
from itertools import permutations, combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pieces import block, graph, require

NEW = "RSVWX"
SMALL = "OTBP"
SIGNED = SMALL + NEW
FLEX = "UQ"
ALL = SIGNED + FLEX
HITS = (1 << 11)-1 | sum(1 << n for n in (16, 32, 64, 128, 256))


def paths(k, i, j):
    faces, marks = block(k)
    g = graph(faces)
    first, last = marks[i], marks[j]
    flags = [0] * len(g)
    for r, (a, b) in enumerate(marks):
        if r != i and r != j:
            flags[a] = flags[b] = 1 << r

    def visit(v, seen, length, extra):
        if v in last:
            yield x, last.index(v), length, extra
            return
        for w in g[v]:
            if not (seen >> w & 1):
                yield from visit(w, seen | (1 << w), length+1, extra | flags[w])

    for x, start in enumerate(first):
        yield from visit(start, (1 << first[0]) | (1 << first[1]), 0, 0)


@cache
def choices(k, mode):
    result = set()
    marks = range(len(block(k)[1]))
    for i, j in permutations(marks, 2):
        paths_here = set(paths(k, i, j))
        if k in SIGNED:
            require(len({(x+y+w) % 2 for x,y,w,t in paths_here}) == 1, k)
            for r in marks:
                if r != i and r != j:
                    require(any(w <= (9 if k in SMALL else 12) and not (t >> r & 1) for x,y,w,t in paths_here),
                            (k, i, j, r))
        require(any(w <= 12 for x,y,w,t in paths_here), (k, i, j))
        if type(mode) is int:
            # Every possible set of unavailable marks, padded if necessary.
            spare = [r for r in marks if r not in (i, j)]
            for disabled in combinations(spare, mode):
                loss = sum(1 << r for r in disabled)
                arcs = set()
                for x, y, w, t in paths_here:
                    n = (2 if mode == 2 else 1) if t & ~loss else 0
                    arcs.update((x, y, w+8*a) for a in range(n+1))
                result.add(tuple(sorted(arcs)))
            continue
        arcs = set()
        for x, y, w, t in paths_here:
            n = t.bit_count()
            budget = n if mode == "all" else int(mode == "one" and n >= 5)
            arcs.update((x, y, w+8*a) for a in range(budget+1))
        result.add(tuple(sorted(arcs)))
    return result


def profile(arcs):
    # Both joins included. The two neighboring paths stay fixed.
    masks = [0, 0, 0, 0]
    for x, y, w in arcs:
        for side in range(4):
            masks[side] |= 1 << (w + (x ^ (side >> 1)) + (y ^ (side & 1)))
    return tuple(masks)


def size(row):
    return sum(mask.bit_count() for mask in row)


@cache
def actions(kinds, mode):
    all_arcs = set().union(*(choices(k, mode) for k in kinds))
    profiles = sorted(((profile(a), a) for a in all_arcs), key=lambda p: (size(p[0]), p))
    keep = []
    equivalents = []
    for masks, arcs in profiles:
        if any(all(a & b == b for a,b in zip(masks, other)) for other in equivalents):
            continue
        keep.append(arcs)
        for flip in range(4):
            equivalents.append(tuple(masks[h ^ flip] for h in range(4)))
    print("local choices", kinds, mode, len(all_arcs), "retained", len(keep), flush=True)
    return [tuple((x ^ twist, y, w) for x,y,w in arcs)
            for arcs in keep for twist in (0,1)]


def advance(state, arcs):
    out = [0,0]
    for x,y,w in arcs:
        out[y] |= state[x] << w
    a,b = out
    return tuple(sorted((a | (b << 1), b | (a << 1))))


@cache
def segment(steps):
    if not steps:
        return [(1,2)]  # starting join, two possible arrival bits
    before = segment(steps[:-1])
    moves = actions(*steps[-1])
    states = {advance(s, move) for s in before for move in moves}
    keep = []
    for a,b in sorted(states, key=lambda pair: (size(pair), pair)):
        if not any((a & x == x and b & y == y) or (a & y == y and b & x == x)
                   for x,y in keep):
            keep.append((a,b))
    return keep


def test(steps, limit, flexible=False):
    states = segment(steps)
    for pair in states:
        for mask in pair:
            require(mask > 0, pair)
            for fixed in range(1,limit+1):
                numbers = mask << fixed
                if not flexible and numbers.bit_length() % 2 == 0:
                    continue  # all totals odd
                require(numbers & HITS, (steps, fixed, pair))
    return len(states)


def signed(m, kinds, special, mode, limit):
    counts = []
    for j in range(m//2):
        steps = [(kinds, "plain")] * (m-1)
        steps[j] = (special, mode)
        counts.append(test(tuple(steps), limit))
    print("signed", m, special, counts, flush=True)


def main():
    for m in (5,6):
        signed(m, SIGNED, NEW, "one" if m == 5 else "plain", 12)
        signed(m, SMALL, "B", 9-m, 9)
    for m in (7,8):
        signed(m, SIGNED, "P", 2, 12)
    for m in range(5,9):
        steps = ((FLEX, "all"),) + ((ALL, "plain"),) * (m-2)
        print("flexible", m, test(steps, 12, True), flush=True)


if __name__ == "__main__":
    main()
