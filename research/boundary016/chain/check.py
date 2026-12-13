#!/usr/bin/env python3
"""Test all contact words on a 15-vertex forest chain and their prefixes."""
from itertools import combinations


def allowed(circumference, length, positions, labels, boundary):
    """Build just the chain, one block and the assigned contact edges."""
    a = circumference
    adj = [set() for _ in range(a + length)]

    def edge(i, j):
        adj[i].add(j)
        adj[j].add(i)

    for i in range(a):
        edge(i, (i + 1) % a)
    for i in range(length - 1):
        edge(a + i, a + i + 1)
    for i, x in zip(positions, labels):
        edge(a + i, x)

    def cycle(start, v, seen):
        if len(seen) in (4, 8, 16) and start in adj[v]:
            return True
        if len(seen) >= 16:
            return False
        return any(cycle(start, u, seen | {u}) for u in adj[v] - seen if u > start)

    # Every cycle meets the block. Start at its least vertex.
    if any(cycle(i, i, {i}) for i in range(a)):
        return False

    def reaches_boundary(v, seen):
        if len(seen) in (3, 7, 15) and v - a in boundary:
            return True
        if len(seen) >= 15:
            return False
        return any(reaches_boundary(u, seen | {u}) for u in adj[v] - seen)

    return not any(reaches_boundary(a + i, {a + i}) for i in boundary)


def component_passes(length, boundary, component):
    pairs = sorted(i for i in component if i + 2 in component)
    if not pairs:
        return True
    first = pairs[0]
    positions = [first, first + 2]
    # Try contacts constrained by the most preceding positions first.
    while len(positions) < len(component):
        def priority(i):
            return sum(10 * (abs(i-j) == 2) + (abs(i-j) == 6) for j in positions)
        positions.append(max(sorted(component - set(positions)), key=priority))

    def assign(a, step, labels):
        if not allowed(a, length, positions, labels, boundary):
            return False
        if len(labels) == len(positions):
            return True
        i = positions[len(labels)]
        for x in range(a):
            if any(abs(i-j) == 2 and (x-y) % a not in (step, a-step)
                   for j, y in zip(positions, labels)):
                continue
            if assign(a, step, labels + (x,)):
                return True
        return False

    return any(assign(a, d, (0, d)) for a, d in ((3, 1), (5, 2), (6, 3)))


def passes(word):
    length = len(word)
    boundary = {i for i, mark in enumerate(word) if mark == 'Y'}
    if any(j-i in (2, 6, 14) for i, j in combinations(sorted(boundary), 2)):
        return False
    unseen = set(range(length)) - boundary
    while unseen:
        component = {min(unseen)}
        while True:
            more = {i for i in unseen - component
                    if any(abs(i-j) in (2, 6) for j in component)}
            if not more:
                break
            component.update(more)
        if not component_passes(length, boundary, component):
            return False
        unseen -= component
    return True


def main():
    words = ['']
    counts = []
    for length in range(1, 16):
        words = [w + c for w in words for c in 'MY' if passes(w + c)]
        counts.append(len(words))
    print("Surviving prefixes of lengths 1 to 15", counts)
    print("Final words", words)
    expected = {('MMYY' * 5)[i:i+15] for i in range(4)}
    if set(words) != expected:
        raise ValueError("unexpected survivors")


if __name__ == '__main__':
    main()
