"""Exact dual certificate for the missing-turn bound. Uses Python integers only."""
from itertools import combinations_with_replacement, product
from pathlib import Path


def require(condition, subject):
    if not condition:
        raise ValueError(subject)


def read():
    rows = Path(__file__).with_name("weights.txt").read_text().splitlines()
    scale, target = map(int, rows[0].split())
    weights = {"turn": {}, "split": {}}
    for row in rows[1:]:
        tag, *rest = row.split()
        a, b, c, weight = map(int, rest)
        key = a, b, c
        require(key not in weights[tag], row)
        weights[tag][key] = weight
    return scale, target, weights["turn"], weights["split"]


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
        if h < a or h < d:
            if h > (2 if h < a and h < d else 3):
                continue
        if a == 5 and h < a and (not e or not f or d+e+f < 6 or h not in (2, 3)):
            continue
        if d == 5 and h < d and (not b or not c or a+b+c < 6 or h not in (2, 3)):
            continue
        yield h


def check():
    scale, target, turn, split = read()
    require(scale > 0 and target * 2861 == scale * 729, "claimed ratio")

    def correction(a, other, h):
        if a == h or a == 2*h:
            return 0
        return (a-h) * (1 if h < a-h else -1) * split[a, other, min(h, a-h)]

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
                arcs[i].append((j, int(b == 0) + int(c == 0), weight))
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
                for j, gain, weight in arcs[i]:
                    key = j, min(4, count + gain)
                    proposed = cost + weight
                    if key not in new or proposed < new[key]:
                        new[key] = proposed
            current = new
        if (start, 4) in current:
            minima.append(current[start, 4])
    require(minima and min(minima) >= 0, "negative face")
    print("feasible starts", len(minima), "minimum score", min(minima))
    print("verified 2861 U >= 729 n")


if __name__ == "__main__":
    check()
