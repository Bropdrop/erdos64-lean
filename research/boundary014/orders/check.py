#!/usr/bin/env python3
"""Check all cyclic orders avoiding three disjoint two-link cycles."""

from itertools import combinations


def matchings(order):
    """Two ways to pair six cyclically ordered symbols with adjacent partners."""
    return {
        frozenset(frozenset((order[(i + r) % 6], order[(i + r + 1) % 6]))
                  for i in (0, 2, 4))
        for r in (0, 1)
    }


def survives(order):
    """The previous order without the largest symbol has already survived."""
    newest = len(order) - 1
    for old in combinations(range(newest), 5):
        first = old + (newest,)
        second = tuple(x for x in order if x in first)
        if matchings(first) & matchings(second):
            return False
    return True


def main():
    orders = {(0,)}
    counts = [len(orders)]
    for k in range(2, 10):
        extended = set()
        for order in sorted(orders):
            for i in range(1, k):
                candidate = order[:i] + (k-1,) + order[i:]
                if survives(candidate):
                    extended.add(candidate)
        orders = extended
        counts.append(len(orders))
        if k == 8:
            expected = {tuple((step * j) % 8 for j in range(8)) for step in (3, 5)}
            if orders != expected:
                raise ValueError(f"Unexpected eight-symbol orders {sorted(orders)}")
            print("Survivors at eight", sorted(orders))
    print("Survivor counts from one through nine", counts)
    if counts != [1, 1, 2, 6, 24, 90, 116, 2, 0]:
        raise ValueError("Unexpected cyclic order counts")


if __name__ == "__main__":
    main()
