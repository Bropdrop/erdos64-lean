#!/usr/bin/env python3
"""Exact short cases for two returns, including coincident contacts."""
from collections import Counter
from itertools import product

WEIGHTS = ((1,), (2, 6), (3, 5), (4,))


def lengths(turns):
    values = {0}
    for turn in turns:
        values = {x + y for x in values for y in WEIGHTS[turn]}
    return values


def main():
    # k interior turns, two phases, two unrestricted turns, one turn at distance 2.
    total = 0
    bad = Counter()
    for k, phase, x, y in product(range(17), range(2), range(4), range(4)):
        total += 1
        turns = [1 + (phase + j) % 2 for j in range(k)] + [x, y, 2]
        values = lengths(turns)
        if values != set(range(min(values), max(values) + 1, 2)):
            raise ValueError((turns, values))
        if min(values) % 2 or any(v >= 4 and not v & (v - 1) for v in values):
            continue
        profile = tuple(turns.count(j) for j in range(4))
        bad[profile, min(values), max(values)] += 1
    expected = {
        ((0, 0, 2, 1), 10, 14): 4,
        ((0, 2, 2, 2), 18, 30): 1,
        ((0, 1, 4, 1), 18, 30): 2,
        ((0, 4, 6, 2), 34, 62): 1,
    }
    if total != 544 or bad != expected:
        raise ValueError((total, bad))
    print(f"checked {total} short records with {len(bad)} exceptional even profiles")
    for record, count in sorted(bad.items()):
        print(record, count)


if __name__ == "__main__":
    main()
