#!/usr/bin/env python3
"""Enumerate configurations of 6 to 11 lines with the two initial lines fixed."""
from collections import Counter
from itertools import combinations

# Nonzero vectors of F2^4 have distinct integer labels. Addition is XOR.
LINES = [frozenset((a, b, a ^ b))
         for a, b in combinations(range(1, 16), 2) if (a ^ b) > b]
FIRST = (LINES.index({1, 2, 3}), LINES.index({1, 4, 5}))
MEET = [[sum(a & b) if a != b else 0 for b in LINES] for a in LINES]


def closes_eight(chosen, i):
    """Check a new cycle in the order i, a, b, c of its lines."""
    for a, c in combinations(chosen, 2):
        u, v = MEET[a][i], MEET[c][i]
        if not u or not v or u == v:
            continue
        for b in chosen:
            if b == a or b == c:
                continue
            w, z = MEET[b][a], MEET[b][c]
            if w and z and len({u, v, w, z}) == 4:
                return True
    return False


def visit(chosen, later, points, counts):
    k = len(chosen)
    if k >= 6 and len(points) == k + 4:
        singleton = sum(sum(v in LINES[i] for i in chosen) == 1 for v in points)
        counts[k, singleton] += 1
    if k == 11:
        return
    for pos, i in enumerate(later):
        if any(sum(v in LINES[j] for j in chosen) >= 3 for v in LINES[i]):
            continue
        if closes_eight(chosen, i):
            continue
        visit(chosen + (i,), later[pos + 1:], points | LINES[i], counts)


def main():
    counts = Counter()
    if len(LINES) != 35:
        raise ValueError("Incorrect line list")
    visit(FIRST, [i for i in range(len(LINES)) if i not in FIRST],
          LINES[FIRST[0]] | LINES[FIRST[1]], counts)
    for k in range(6, 12):
        found = sorted((s, count) for (n, s), count in counts.items() if n == k)
        print(k, "lines, counts by singleton points", found)
    if counts != {(6, 3): 96, (6, 4): 320, (7, 4): 104}:
        raise ValueError("Unexpected incidence configurations")


if __name__ == "__main__":
    main()
