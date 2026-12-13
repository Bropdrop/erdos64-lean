#!/usr/bin/env python3
"""Check the triangle controls by traversing their actual simple cycles."""
from collections import Counter


def graph(powers):
    a, b, c = (p-2 for p in powers)
    n = a+b+c
    adj = [set() for _ in range(n+3)]

    def link(x, y):
        if x == y or y in adj[x]:
            raise ValueError((x, y))
        adj[x].add(y)
        adj[y].add(x)

    for i in range(n):
        link(i, (i+1) % n)
    for i, y in enumerate((0, a, a+b)):
        link(n+i, n+(i+1) % 3)
        link(n+i, y)
    return adj


def cycles(adj):
    # Start at the least vertex and orient toward the lesser of its two
    # cycle neighbors. A return closes only after three distinct vertices.
    def visit(path):
        for v in adj[path[-1]]:
            if v == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            elif v > path[0] and v not in path:
                yield from visit(path + (v,))

    for start in range(len(adj)):
        yield from visit((start,))


def strengthened():
    powers = (8, 16, 32)
    adj = graph(powers)
    n = len(adj)-3
    contacts = (0, powers[0]-2, powers[0]+powers[1]-4)
    for x in contacts:
        for i in (1, 3):
            a, b = x+i, x+i+1
            if b not in adj[a]:
                raise ValueError("missing base edge")
            adj[a].add(len(adj))
            adj[b].add(len(adj))
            adj.append({a, b})

    def paths(path, target):
        if path[-1] == target:
            yield len(path)-1
            return
        for v in adj[path[-1]]:
            if v not in path and not n <= v < n+3:
                yield from paths(path + (v,), target)

    for i, x in enumerate(contacts):
        y = contacts[(i+1) % 3]
        lengths = set(paths((x,), y))
        print("exterior pair", x, y, sorted(lengths))
        p = powers[i]
        if adj[x] & adj[y] or not {p-2, p-1, p} <= lengths:
            raise ValueError("missing triple or shared neighbor")
    freq = Counter(len(p) for p in cycles(adj))
    degrees = Counter(map(len, adj))
    print("strengthened", powers, "degrees", sorted(degrees.items()),
          "cycles", sum(freq.values()), sorted(freq.items()))
    if (degrees != {2: 41, 3: 18} or sum(freq.values()) != 191
            or any(k & (k-1) == 0 for k in freq)):
        raise ValueError("unexpected strengthened control")


def main():
    for powers in [(4, 8, 16), (4, 4, 8)]:
        adj = graph(powers)
        degrees = Counter(map(len, adj))
        freq = Counter(len(p) for p in cycles(adj))
        expected = Counter([3, sum(powers)-6])
        for p, q in zip(powers, powers[1:]+powers[:1]):
            expected.update([p+1, p+2, p+q-1, p+q])
        dyadic = sorted(n for n in freq if n & (n-1) == 0)
        print(powers, "degrees", sorted(degrees.items()), "cycles", sorted(freq.items()),
              "dyadic", dyadic)
        if (degrees != {2: len(adj)-6, 3: 6} or freq != expected
                or dyadic != ([] if len(set(powers)) == 3 else [8])):
            raise ValueError(powers)
    strengthened()


if __name__ == "__main__":
    main()
