"""Exact dual certificate for the missing-turn bound. Uses Python integers only."""
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "adjacent"))
from check import faces, read as read_core


def require(condition, subject):
    if not condition:
        raise ValueError(subject)


def read():
    rows = Path(__file__).with_name("weights.txt").read_text().splitlines()
    scale, target = map(int, rows[0].split())
    weights = {"turn": {}, "split": {}, "edge": {}}
    for row in rows[1:]:
        tag, *rest = row.split()
        a, b, c, weight = map(int, rest)
        key = a, b, c
        require(key not in weights[tag], row)
        weights[tag][key] = weight
    return scale, target, weights["turn"], weights["split"], weights["edge"]


def states():
    # a counts the face turn, b the incoming outside turn and c the outgoing.
    # The two bits give forced continuation on the left and right.
    for a, b, c in product(range(1, 6), range(6), range(6)):
        for mask in (1, 2, 3):
            if a == 1 and mask != 3:
                continue
            if a >= 4 and mask == 3:
                continue
            yield a, b, c, mask


def allowed(a, c, d, e, b, f, h):
    if not h:
        return True
    if h < a or h < d:
        if h > (2 if h < a and h < d else 3):
            return False
    if a == 5 and h < a and (not e or not f or d+e+f < 6 or h not in (2, 3)):
        return False
    if d == 5 and h < d and (not b or not c or a+b+c < 6 or h not in (2, 3)):
        return False
    return True


def permitted(left, right):
    a, b, c, mask = left
    d, e, f, other = right
    if a + c != d + e:
        return
    for h in range(1, min(a, d) + 1):
        # The table is [[h,a-h],[d-h,c-d+h]].
        if c - d + h < 0:
            continue
        if bool(mask & 2) != (h == a) or bool(other & 1) != (h == d):
            continue
        if (allowed(a, c, d, e, b, f, h) and allowed(a, c, e, d, b, f, a-h)
                and allowed(c, a, d, e, b, f, d-h) and allowed(c, a, e, d, b, f, c-d+h)):
            yield h


def profile(line):
    _, graph = read_core(line)
    visible = list(faces(graph))

    def hits(*vertices):
        return sum(set(vertices) <= set(f) for f in visible)

    rows = []
    for i in range(10):
        u, v, w, z = ((i+delta) % 10 for delta in (-1, 0, 1, 2))
        p, q = max(graph[v]), max(graph[w])
        rows.append((hits(u, v, w), hits(u, v, p), hits(p, v, w),
                     hits(u, v, w, z), hits(p, v, w, q)))
    return tuple(rows)


def matches(left, right, h, row, following):
    a, b, c, _ = left
    d = right[0]
    x, y, z, shared, short, grow = row
    # All four table entries dominate the visible ones.
    if min(h-shared, (a-h)-(x-shared), (d-h)-(following[0]-shared),
           c-d+h-short, b-y, c-z) < 0:
        return False
    actual = (h, a-h, d-h, c-d+h)
    visible = (shared, x-shared, following[0]-shared, short)
    if any(actual[j] > visible[j] and not grow & (1 << j) for j in range(4)):
        return False
    # Missing bits and presence of a contact on just this edge are exact.
    return ((b == 0) == (y == 0) and (c == 0) == (z == 0)
            and (c-d+h == 0) == (short == 0))


def tight_minimum(vertices, arcs, rows):
    steps = []
    for i, row in enumerate(rows):
        exits = {}
        for j, choices in enumerate(arcs):
            for k, _, score, h in choices:
                if matches(vertices[j], vertices[k], h, row, rows[(i+1) % 10]):
                    exits.setdefault(j, []).append((k, score))
        steps.append(exits)
    offset = min(range(10), key=lambda t: len(steps[t]))
    steps = steps[offset:] + steps[:offset]
    results = []
    for initial in steps[0]:
        current = {initial: 0}
        for step in steps:
            new = {}
            for source, cost in current.items():
                for target, score in step.get(source, []):
                    total = cost + score
                    if target not in new or total < new[target]:
                        new[target] = total
            current = new
        if initial in current:
            results.append(current[initial])
    require(results, rows)
    return min(results)


def with_extensions(filename, extensions):
    masks = {}
    lines = Path(filename).read_text().splitlines()
    extra = Path(extensions).read_text().splitlines()
    require(len(lines) == len(extra) == 214, "extension inventory")
    for line, answer in zip(lines, extra):
        grow = masks.setdefault(profile(line), [0]*10)
        possible = answer.split()[0]
        require(len(possible) == 40 and set(possible) <= {"0", "1"}, possible)
        for j, bit in enumerate(possible):
            if bit == "0":
                continue
            start, index = divmod(j, 4)
            length = (1, 3, 4, 5)[index]
            for t in range(length):
                cell = 2 * (t == 0) + (t == length-1)
                grow[(start+t) % 10] |= 1 << cell
    return [tuple(row + (bits,) for row, bits in zip(rows, grow))
            for rows, grow in masks.items()]


def check(filename, extensions):
    scale, target, turn, split, edge = read()
    require(scale > 0 and target * 46 == scale * 15, "claimed ratio")

    def correction(a, other, h):
        if a == h or a == 2*h:
            return 0
        return (a-h) * (1 if h < a-h else -1) * split[a, other, min(h, a-h)]

    def balance(x, y, low):
        if x == y or not y:
            return 0
        return y * (1 if x < y else -1) * edge[min(x, y), max(x, y), low]

    def value(a, b, c):
        return turn[a, min(b, c), max(b, c)]

    for triple in combinations_with_replacement(range(6), 3):
        total = sum(x * value(x, triple[i-1], triple[i-2])
                    for i, x in enumerate(triple) if x)
        require(total <= scale * triple.count(0) - target, triple)

    vertices = list(states())
    arcs = [[] for _ in vertices]
    for i, left in enumerate(vertices):
        a, b, c, _ = left
        for j, right in enumerate(vertices):
            d, e, _, _ = right
            for h in permitted(left, right):
                weight = value(a, b, c) + correction(a, c, h) + correction(d, e, h)
                weight += balance(a, c, min(d, e)) + balance(d, e, min(a, c))
                arcs[i].append((j, int(b == 0) + int(c == 0), weight, h))
    print("states", len(vertices), "transitions", sum(map(len, arcs)))

    # Rotate and orient to start with a missing incoming outside turn.
    minima = []
    for start, (_, incoming, _, _) in enumerate(vertices):
        if incoming:
            continue
        current = {(start, 0): 0}
        for _ in range(10):
            new = {}
            for (i, count), cost in current.items():
                for j, gain, weight, _ in arcs[i]:
                    key = j, min(5, count + gain)
                    proposed = cost + weight
                    if key not in new or proposed < new[key]:
                        new[key] = proposed
            current = new
        if (start, 5) in current:
            minima.append(current[start, 5])
    require(minima and min(minima) >= 0, "negative face")
    print("feasible starts", len(minima), "minimum score", min(minima))
    profiles = with_extensions(filename, extensions)
    require(len(profiles) == 22, "profile count")
    tight = [tight_minimum(vertices, arcs, rows) for rows in profiles]
    require(min(tight) >= 0, "negative tight face")
    print("tight profiles", len(tight), "minimum score", min(tight))
    print("verified 46 U >= 15 n")


if __name__ == "__main__":
    check(*sys.argv[1:])
