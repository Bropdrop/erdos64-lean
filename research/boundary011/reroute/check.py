#!/usr/bin/env python3
"""Exact sumsets for the alternating hexagon tree."""
from itertools import product

WEIGHTS = ((1,), (2, 6), (3, 5), (4,))


def hit_or_odd(turns, extra=0):
    sums = {extra}
    for d in turns:
        sums = {x + y for x in sums for y in WEIGHTS[d]}
    return min(sums) % 2 or any(x >= 4 and x & (x - 1) == 0 for x in sums)


def alternate(k, phase):
    return [1 + (phase + j) % 2 for j in range(k)]


def rings():
    # For a fixed part of the ring and a gap g, append g-1
    # alternating interior turns and the two uncontrolled turns.
    # With g=0 only the common target is uncontrolled.
    options = [([2], 0), ([2, 1], 0), ([2, 2], 0),
               ([2, 1, 1], 0), ([2, 2, 2], 0), ([2], 4)]
    expected = [[1, 4, 10], [3], [0, 3, 9], [2], [2, 8], [0, 2, 3, 9]]
    for i, (fixed, extra) in enumerate(options):
        failures = set()
        for g in range(41):
            tails = [(d,) for d in range(4)] if not g else product(range(4), repeat=2)
            for tail in tails:
                if extra and 0 in tail:
                    continue
                for phase in (0, 1):
                    middle = alternate(max(g - 1, 0), phase)
                    if not hit_or_odd(fixed + middle + list(tail), extra):
                        failures.add(g)
        if sorted(failures) != expected[i]:
            raise ValueError((fixed, extra, failures))
        print("Fixed turns", fixed, "additional length", extra, "gaps", sorted(failures))
    # Relative positions in a collision of two sibling links.
    for g, x, y in product(expected[0], expected[-1] + [-2, -3, -9],
                           expected[-1] + [-2, -3, -9]):
        if abs(y-x) in expected[0] and all(abs(a-g) in expected[-1] for a in (x, y)):
            raise ValueError(("collision", g, x, y))


def detours():
    # p is even. The p-i+1,...,p-1 turns are alternating.
    for f in (0, 1):
        failures = set()
        for i in range(2 - f, 41):
            middle = alternate(i-1, (1-i) % 2)
            for close in (1, 2, 3):
                if not hit_or_odd(middle + [2] * (1+f) + [close], 4):
                    failures.add((i, close))
        expected = {(4-f, 2), (10-f, 3)}
        if failures != expected:
            raise ValueError((f, failures))
        print("New final block", f, "detour exceptions", sorted(failures))


if __name__ == "__main__":
    rings()
    detours()
