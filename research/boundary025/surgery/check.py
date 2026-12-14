"""Exhaust the colored six-port repairs used in the star argument."""
from itertools import combinations, permutations


PORTS = range(6)
PAIRS = [(a, b) for a, b in combinations(PORTS, 2) if a // 2 != b // 2]
ALL = (1 << len(PAIRS)) - 1
TEMPLATES = (
    # Port-to-hub assignment (None denotes omission), edges among hubs.
    ((0, 0, 0, 1, 1, 1), ()),
    ((0, 0, 0, 1, 2, 2), ((1, 2),)),
    ((0, 0, 1, 1, 2, 2), ((1, 2),)),
    ((0, 0, 1, 2, 2, None), ((0, 1), (1, 2))),
)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def mask(pairs):
    return sum(1 << PAIRS.index(pair) for pair in pairs)


def repairs():
    for assignment, edges in TEMPLATES:
        hubs = set(assignment) - {None}
        require(len(hubs) <= 3, assignment)
        degree = {u: assignment.count(u) + sum(u in e for e in edges) for u in hubs}
        deficit = assignment.count(None) + sum(max(0, 3-d) for d in degree.values())
        require(deficit <= 1, (assignment, degree))
        seen = set()
        for labels in permutations(assignment):
            if labels in seen:
                continue
            seen.add(labels)
            if len(edges) == 2 and any({labels[i], labels[i+1]} == {0, 2}
                                       for i in (0, 2, 4)):
                continue
            same = mask((a, b) for a, b in PAIRS if labels[a] == labels[b])
            near = mask((a, b) for a, b in PAIRS if (labels[a], labels[b]) in edges
                        or (labels[b], labels[a]) in edges)
            yield same, near


def residual(common, tests):
    # Blue forbids sharing a hub. Red forbids assignment to adjacent hubs.
    # A common cell forbids both. Other cells are colored just once.
    for blue in range(ALL + 1):
        if blue & common != common:
            continue
        red = (ALL ^ blue) | common
        if all(same & blue or near & red for same, near in tests):
            yield blue


def main():
    tests = set(repairs())
    require(not list(residual(0, tests)), "no common cell")
    common = mask([(0, 2)])
    found = set(residual(common, tests))
    forced = mask([(1, 3), (0, 4), (0, 5), (2, 4), (2, 5)])
    precisely = set()
    for blue in range(ALL + 1):
        if blue & (forced | common) != forced | common:
            continue
        red = ALL ^ blue
        # On {1,3} x {4,5} every row and column meets red.
        if all(red & mask(pairs) for pairs in (
                [(1, 4), (1, 5)], [(3, 4), (3, 5)],
                [(1, 4), (3, 4)], [(1, 5), (3, 5)])):
            precisely.add(blue)
    require(found == precisely and len(found) == 28, "unique common cell")
    print("distinct tests", len(tests), "residual masks", "0 of 4096 and 28 of 2048")


if __name__ == "__main__":
    main()
