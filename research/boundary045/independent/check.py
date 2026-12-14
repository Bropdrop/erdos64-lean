#!/usr/bin/env python3
"""Exact local discharging check on the two small interior wheels.

Run with Python 3. All cyclic words are labelled, with no symmetry pruning.
In a wheel whose rim has no extra edges, a set U has cut size
sum(degrees on U) - 2 * (number of edges induced by U). We generate the
edge, three-vertex path and fan tests directly from the abstract wheel.
Their use as forbidden cuts in the ambient triangulation is a separate
geometric premise of the proof.

The label 14 represents any degree >= 14. A tested edge containing it
has cut at least 17, a path has cut at least 20 and a fan has cut at
least 17 (at least 19 for the full wheel). These labels also have the
same transfer rule. The symbol 0 in boundary tests means exceptional.
"""
from collections import Counter
from fractions import Fraction
from itertools import product

LABELS = (5, 6, 7, 9, 10, 11, 12, 13, 14)
UNIT = Fraction(1, 5)


def constraints(d, reduced):
    """Return (rim indices, forbidden sum) pairs for the interior wheel."""
    hub = d
    rim = range(d)
    edges = [(i, (i + 1) % d) for i in rim] + [(i, hub) for i in rim]
    tests = set()
    for mask in range(1, 2 ** (d + 1)):
        vertices = {v for v in range(d + 1) if mask & (1 << v)}
        indices = tuple(i for i in rim if i in vertices)
        count = len(vertices)
        inside = sum(i in vertices and j in vertices for i, j in edges)
        # A simple induced graph on three vertices with two edges is P3.
        edge = count == 2 and inside == 1
        path = count == 3 and inside == 2
        # The induced rim is a union of paths unless the entire rim is used.
        # A nonempty proper selection is one path iff it has t - 1 rim edges.
        t = len(indices)
        fan = hub in vertices and t > 0 and (t == d or inside == 2 * t - 1)
        forbidden = (8, 16) if edge else (16,) if path or fan else ()
        if reduced:
            # The six-center proof uses only three types of obstruction.
            if edge and hub not in vertices:
                forbidden = (8,)
            elif path and hub in vertices or fan and t < d:
                forbidden = (16,)
            else:
                forbidden = ()
        for cut in forbidden:
            target = cut + 2 * inside - (d if hub in vertices else 0)
            tests.add((indices, target))
    return sorted(tests, key=lambda pair: len(pair[0]))


def legal(word, tests):
    for indices, target in tests:
        if sum(word[i] for i in indices) == target:
            return False
    return True


def transfer(d, source, left, right):
    """Amounts received by center d from one neighbor."""
    if source == 0:
        return Fraction(1)
    if d == 5:
        if source == 5:
            raise ValueError("adjacent interior fives")
        return UNIT
    if source <= 7:
        return Fraction(0)
    if source == 9:
        return UNIT
    return (3 if left == right == 5 else 2) * UNIT


def balance(d, word):
    received = sum(transfer(d, source, word[i - 1], word[(i + 1) % d])
                   for i, source in enumerate(word))
    paid = word.count(5) * UNIT if d == 6 else Fraction(0)
    return d - 6 + received - paid


def run(d, reduced=False):
    tests = constraints(d, reduced)
    counts = Counter()
    margins = Counter()
    for word in product(LABELS, repeat=d):
        counts['total'] += 1
        if not legal(word, tests):
            continue
        counts['legal'] += 1
        net = balance(d, word)
        if net < 0:
            raise ValueError((d, word, net))
        margins[net] += 1
    # With a boundary neighbor retain only its unit payment. Other incoming
    # transfers are nonnegative and a six owes at most one fifth per five.
    # Check every pattern of boundary, interior five, other interior vertex.
    boundary = 0
    for word in product((0, 5, 6), repeat=d):
        if 0 not in word or (d == 5 and 5 in word):
            continue
        boundary += 1
        if balance(d, word) < 0:
            raise ValueError(("boundary", d, word))
    print(f"d={d} reduced={reduced} words={counts['total']} legal={counts['legal']} "
          f"min_balance={min(margins)} tight={margins[0]} "
          f"boundary_patterns={boundary}")


if __name__ == "__main__":
    run(5)
    run(6)
    run(6, reduced=True)
