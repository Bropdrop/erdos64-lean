"""Check the subcubic control for the five-face bound, without external libraries."""
from collections import Counter, defaultdict


def graph():
    neighbors = defaultdict(set)

    def add(a, b):
        if a == b or b in neighbors[a]:
            raise ValueError((a, b))
        neighbors[a].add(b)
        neighbors[b].add(a)

    add("a", "p")
    add("p", "q")
    add("q", "b")
    for a, b in [("000", "010"), ("001", "100"), ("010", "000"),
                 ("100", "001"), ("110", "110")]:
        for root, leaf in (("a", a), ("b", b)):
            for depth in range(3):
                u, v = root + leaf[:depth], root + leaf[:depth+1]
                if v not in neighbors[u]:
                    add(u, v)
        add("a" + a, "b" + b)
    return dict(neighbors)


def cycles(neighbors):
    # Each simple cycle has one least vertex and one orientation in which
    # the next vertex is smaller than the last before returning.
    def extend(path):
        for v in neighbors[path[-1]]:
            if v == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            elif v > path[0] and v not in path:
                yield from extend(path + [v])

    for v in neighbors:
        yield from extend([v])


def main():
    neighbors = graph()
    degrees = Counter(map(len, neighbors.values()))
    lengths = Counter()
    through = 0
    for cycle in cycles(neighbors):
        lengths[len(cycle)] += 1
        # The two internal vertices p,q have degree two.
        if len(cycle) == 10 and "p" in cycle:
            through += 1
    if (len(neighbors) != 26 or set(degrees) != {2, 3} or through != 5 or
            lengths != {10: 8, 12: 4, 14: 3, 18: 8, 20: 5, 26: 1}):
        raise ValueError((degrees, lengths, through))
    print("degrees", sorted(degrees.items()), "cycles", sorted(lengths.items()),
          "ten-cycles through a-p-q-b", through)


if __name__ == "__main__":
    main()
