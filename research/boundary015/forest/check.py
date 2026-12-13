#!/usr/bin/env python3
"""Exact size and contact costs for forest pieces. No graph search or external solver."""
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "boundary014/forest/check.py"
spec = spec_from_file_location("forest014", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
require = base.require


@lru_cache(None)
def data(tree):
    """Convert a rooted shape to tree edges and all its M and Y labels."""
    edges, contacts, exits = [], [], []

    def walk(node, parent):
        index = 0 if parent is None else 1 + len(edges)
        if parent is not None:
            edges.append((parent, index))
        marks, children = node
        if marks[0]:
            contacts.append(index)
        if marks[1]:
            exits.append(index)
        for child in children:
            walk(child, index)

    walk(tree, None)
    return tuple(contacts), tuple(exits), tuple(edges)


def install_shapes(trees):
    # Add each fringe shape as its own unit type. Its unused M vertices
    # remain in the tree and may occur on the routes of retained contacts.
    cost = {}
    for tree in sorted(trees):
        contacts, exits, edges = data(tree)
        name = len(base.UNITS)
        base.UNITS[name] = (contacts, exits, edges)
        kept = []
        for x in contacts:
            lengths = {n for n, route in base.arms((name, x))}
            if {2, 3} <= lengths or {3, 4} <= lengths or {2, 5, 6} <= lengths:
                kept.append(x)
        base.UNITS[name] = (tuple(kept), exits, edges)
        cost[tree] = len(contacts) - len(kept)
    require(max(len(row[0]) for row in base.UNITS.values()) <= 7, "unit port count")
    return cost


def attachments(trees, cost):
    for tree, (m, y) in trees.items():
        n = base.order(tree)
        require(n <= 12, "fringe size")
        if not (m & 5):
            require(y & 5 and n <= 10 and cost[tree] == 0, "Y attachment")
        elif m & 1:
            require(cost[tree] <= 2, "M at zero")
        else:
            require(cost[tree] <= 3, "M at two")


def sides(trees, cost):
    # Every vertex in a core outside Z can have zero to four side trees.
    # A side choice also includes the vertex's own marks.
    chain = []
    for k in range(5):
        for kids in combinations_with_replacement(sorted(trees), k):
            for marks in base.MARKS:
                state = base.add_children(marks, [trees[t] for t in kids])
                if state is None:
                    continue
                n = 1 + sum(base.order(t) for t in kids)
                lost = marks[0] + sum(cost[t] for t in kids)
                tree = (marks, kids)
                if tree in trees:
                    lost = min(lost, cost[tree])
                require(n <= 13 and lost <= 3, "branch budget")
                if k + sum(marks) >= 1:
                    chain.append((state, n, lost))
    return chain


def segments(chain):
    # Two independent upper bounds per exact mask. No minimization or
    # comparison of masks, so maximization preserves both upper bounds.
    best = {base.EMPTY: (0, 0)}
    for length in range(1, 9):
        nxt = {}
        for mask, (n, lost) in best.items():
            for piece, size, cost in chain:
                key = base.combine(base.lift(mask), piece)
                if key is None:
                    continue
                cur_n, cur_lost = nxt.get(key, (0, 0))
                nxt[key] = (max(cur_n, n + size), max(cur_lost, lost + cost))
        best = nxt
        upper_n = max(v[0] for v in best.values())
        upper_lost = max(v[1] for v in best.values())
        print("Chain length, masks, size, unused M", length, len(best), upper_n, upper_lost)
        require(upper_n <= 22 and upper_lost <= 6, "short chain budget")
    require(upper_n == 8, "eight positions admit no side trees")
    require(set(best) == {(25, 102), (51, 76), (76, 51), (102, 25)}, "periodic masks")


@lru_cache(None)
def compatible(x, y, distance):
    # Use unit names only to test identity. Distances are in F.
    i, a = x
    j, b = y
    if i == j:
        if a == b:
            return False
        if distance + 1 + len(base.path(a[0], a[1], b[1])) in (4, 8):
            return False
    for m, left in base.arms(a):
        for n, right in base.arms(b):
            if distance + m + n in (4, 8) and (i != j or not left & right):
                return False
    return True


def main():
    print("Source SHA-256 for boundary014/forest/check.py", sha256(SOURCE.read_bytes()).hexdigest())
    trees = base.fringe()
    require(len(trees) == 25, "shape count")
    base.closed_types(trees)
    cost = install_shapes(trees)
    attachments(trees, cost)
    segments(sides(trees, cost))
    # The same ordered-list enumeration with more types and only two
    # target lengths. Cache the pair test because prefixes reuse pairs.
    base.compatible = compatible
    base.orders()


if __name__ == "__main__":
    main()
