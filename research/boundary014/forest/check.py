#!/usr/bin/env python3
"""Two-mark forest recursion and all local contact choices. No external solver."""
from functools import lru_cache
from itertools import combinations_with_replacement, product

MARKS = ((0, 0), (1, 0), (0, 1), (1, 1))
EMPTY = (0, 0)


def require(test, issue):
    if not test:
        raise ValueError(issue)


def lift(state):
    return tuple((m << 1) & 127 for m in state)


@lru_cache(None)
def combine(a, b):
    for u, v in zip(a, b):
        for d in (2, 6):
            if any((u >> i) & (v >> (d-i)) & 1 for i in range(d+1)):
                return None
    return (a[0] | b[0], a[1] | b[1])


def add_children(state, kids):
    for child in kids:
        state = combine(state, lift(child))
        if state is None:
            break
    return state


def fringe():
    # All rooted trees with one parent edge. Children are unordered.
    trees = {}
    while True:
        new = dict(trees)
        for k in range(5):
            for children in combinations_with_replacement(sorted(trees), k):
                states = tuple(trees[t] for t in children)
                for labels in MARKS:
                    if k + sum(labels) < 2:
                        continue
                    state = add_children(labels, states)
                    if state is None:
                        continue
                    require((state[0] | state[1]) & 5, "no mark at depth 0 or 2")
                    new[labels, children] = state
        if new == trees:
            return trees
        trees = new


def order(tree):
    return 1 + sum(order(t) for t in tree[1])


def closed_types(trees):
    # Put a leaf on the parent side of a rooted tree.
    leaf = ((1, 1), ())
    m_arm = ((1, 0), (leaf,))
    y_arm = ((0, 1), (leaf,))
    hub = (EMPTY, tuple(sorted([m_arm, y_arm])))
    expected = {leaf}
    for label, other in [((1, 0), y_arm), ((0, 1), m_arm)]:
        fork = (EMPTY, tuple(sorted([hub, other])))
        expected.add((label, (fork,)))
    found = {t for t, s in trees.items() if combine((1, 1), lift(s)) is not None}
    require(found == expected, found)
    print("Closed shapes rooted opposite one leaf", sorted(1 + order(t) for t in found))


def minimal(states):
    return {s for s in states if not any(
        t != s and (s[0] & t[0], s[1] & t[1]) == t for t in states)}


def chains(states):
    # One unknown continuation, a parent, and up to four clean side trees.
    sides = []
    for k in range(5):
        for row in combinations_with_replacement(sorted(states), k):
            for label in MARKS:
                if k + sum(label) < 1:
                    continue
                state = add_children(label, row)
                if state is not None:
                    sides.append((label, k, state))
    seq = {EMPTY}
    for _ in range(8):
        candidates = {combine(lift(x), y) for x in seq for _, _, y in sides}
        seq = minimal(candidates - {None})
    require(seq == {(25, 102), (51, 76), (76, 51), (102, 25)}, seq)
    print("Eight-step lower masks", sorted(seq))
    outcomes = []
    for x, y in product(seq, repeat=2):
        both = combine(lift(x), lift(y))
        if both is None:
            continue
        for label, k, state in sides:
            if combine(both, state) is not None:
                require(k == 0 and sum(label) == 1, (x, y, k, label))
                outcomes.append((x, y, label))
    print("Two-sided possibilities", len(outcomes))
    require(len(outcomes) == 4, outcomes)


# Each unit has M positions, Y positions and tree edges. A position used
# for an M contact cannot be reused. D means a direct edge to S.
UNITS = {
    'E': ((0, 1), (0, 1), ((0, 1),)),
    'P': ((1, 2), (0, 3), ((0, 1), (1, 2), (2, 3))),
    'T': ((2, 3, 5, 6, 7, 9), (3, 4, 5, 7, 8, 9),
          ((0, 1), (0, 2), (2, 3), (0, 4), (4, 5),
           (1, 6), (6, 7), (1, 8), (8, 9)))
}


@lru_cache(None)
def path(kind, start, end):
    todo = [(start, frozenset([start]))]
    while todo:
        u, seen = todo.pop()
        if u == end:
            return seen
        for a, b in UNITS[kind][2]:
            if u in (a, b) and a+b-u not in seen:
                todo.append((a+b-u, seen | {a+b-u}))
    raise ValueError("Disconnected unit")


def arms(tag):
    kind, start = tag
    if kind == 'D':
        return [(1, frozenset())]
    result = []
    for y in UNITS[kind][1]:
        inside = path(kind, start, y)
        result.append((1 + len(inside), inside))
    return result


def compatible(p, r, d):
    # False means the pair already supplies a specified obstruction.
    i, a = p
    j, b = r
    if i == j:
        if a == b:
            return False
        if d + 1 + len(path(a[0], a[1], b[1])) in (4, 8, 16):
            return False
    for l, left in arms(a):
        for h, right in arms(b):
            if d+l+h in (4, 8, 16) and (i != j or not left & right):
                return False
    return True


def orders():
    labels = [('D', 0)] + [(k, x) for k, unit in UNITS.items() for x in unit[0]]
    rows = [()]
    counts = [1]
    for n in range(5):
        new = []
        for row in rows:
            for a in labels:
                # The first appearance of a unit names it by its position.
                choices = {n}
                if a[0] != 'D':
                    choices.update(i for i, b in row if b[0] == a[0])
                for i in choices:
                    nxt = (i, a)
                    if all(compatible(old, nxt, n-j) for j, old in enumerate(row)):
                        new.append(row + (nxt,))
        rows = new
        counts.append(len(rows))
        if n == 2:
            for row in rows:
                require(any(not compatible(row[i], row[j], 3-j+i)
                            for i in range(3) for j in range(i+1, 3)), row)
    print("Surviving ordered lists, 0 through 5", counts)
    require(not rows, rows)


def main():
    trees = fringe()
    states = set(trees.values())
    size = max(map(order, trees))
    print("Fringe shapes, masks and maximum size", len(trees), len(states), size)
    require(size <= 12, size)
    closed_types(trees)
    chains(states)
    orders()


if __name__ == "__main__":
    main()
