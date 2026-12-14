#!/usr/bin/env python3
"""Compare the crossing formulas with direct enumeration in small graphs."""
from itertools import combinations


def cycles(n, starts, ends, length):
    adj = [[] for _ in range(n)]
    def edge(u, v):
        adj[u].append(v)
        adj[v].append(u)
    for i in range(n):
        edge(i, (i+1) % n)
    for x, y in zip(starts, ends):
        for _ in range(length-1):
            adj.append([])
            edge(x, len(adj)-1)
            x = len(adj)-1
        edge(x, y)
    found = set()

    def visit(first, u, seen):
        for v in adj[u]:
            if v == first and len(seen) >= 3:
                found.add(len(seen))
            elif v > first and v not in seen:
                visit(first, v, seen | {v})

    for first in range(n):
        visit(first, first, {first})
    return found


def predicted(n, starts, ends, length):
    found = {n}
    r = len(starts)
    for i, j in combinations(range(r), 2):
        t = starts[j]-starts[i] + ends[j]-ends[i]
        found.update((2*length+t, 2*length+n-t))
    for q in range(1, r+1, 2):
        for choice in combinations(range(r), q):
            t = sum((-1)**j*(ends[i]-starts[i]) for j, i in enumerate(choice))
            found.update((q*length+t, q*length+n-t))
    return found


def main():
    count = 0
    for n in range(4, 13):
        for r in range(2, n//2+1):
            for data in combinations(range(n), 2*r):
                for length in (1, 2):
                    args = (n, data[:r], data[r:], length)
                    if cycles(*args) != predicted(*args):
                        raise ValueError(args)
                    count += 1
    print("Ordered crossing instances", count)
    for m in (8, 16, 32):
        for r in (m//2-2, m//2-1):
            starts = list(range(0, 2*r, 2))
            ends = [x+3*m//2-1 for x in starts]
            lengths = cycles(3*m, starts, ends, 1)
            powers = sorted(x for x in lengths if x & (x-1) == 0)
            if bool(powers) != (r == m//2-1):
                raise ValueError((m, r, powers))
            print("M", m, "chords", r, "dyadic lengths", powers)


if __name__ == "__main__":
    main()
