#!/usr/bin/env python3
"""Reproduce both finite bounds of the decagon proof in README.md."""
from functools import lru_cache
from itertools import combinations_with_replacement, product


def dist(x):
    return min(x % 10, (-x) % 10)


@lru_cache(None)
def sums(turns):
    if not turns:
        return 1
    d = turns[-1]
    s = sums(turns[:-1])
    return (s << (1 + d)) | ((s << (11 - d)) if d else 0)


# At most 49 scheduled turns and five other turns, each costing at most 10.
FORBIDDEN = (1 << 10) - 1
for j in range(4, 10):
    FORBIDDEN |= 1 << (1 << j)


EXCLUDED_SQUARES = {(0, 1, 1, 4), (1, 1, 2, 4), (1, 2, 2, 5), (1, 4, 4, 5)}


def survives(turns):
    # Necessary for every even ring used in the proof.
    return ((sum(turns) + len(turns)) % 2 == 0 and tuple(sorted(turns)) not in EXCLUDED_SQUARES
            and not sums(tuple(sorted(turns))) & FORBIDDEN)


def bounds():
    short = 0
    for t, d in product((2, 4), range(6)):
        for word in ((1, t, d), (1, t, 1, d), (t, 1, 2, d), (t, 1, 4, d)):
            short += 1
            if survives(word):
                raise ValueError(("short obstruction", word))
    print("Short cases", short, "survivors", 0)
    singles = pairs = 0
    exceptions = set()
    for n in range(4, 50):
        for a in sorted({n // 2, (n + 1) // 2}):
            for b in range(n - a + 1):
                word = (1,) * a + (2,) * b + (4,) * (n - a - b)
                for d in range(6):
                    singles += 1
                    if survives(word + (d,)):
                        exceptions.add((n, a, b, d))
                if n < 6:
                    continue
                for d, h, (i, j) in product((2, 4), range(3),
                                            combinations_with_replacement(range(6), 2)):
                    pairs += 1
                    if survives(word + (d, i, j) + (1,) * h):
                        raise ValueError(("long gap", word, d, h, i, j))
    if exceptions != {(5, 3, 0, 1), (5, 3, 1, 5), (5, 3, 2, 1)}:
        raise ValueError(exceptions)
    print("Single cases", singles, "exceptions", sorted(exceptions))
    print("Long gap cases", pairs, "survivors", 0)


def cluster(word):
    # First and last turns are only coordinate conventions.
    p = (0,) + word + (0,)
    targets = list(product(range(7), range(10)))

    def compare(left, right, pivot, children):
        (x, c), (y, f) = sorted((left, right))
        if x == y:
            if not children:
                return False
            segment = (dist(c - f),)
        else:
            segment = (dist(c - p[x]),) + p[x + 1:y] + (dist(f),)
        return survives(segment + (pivot,) + (1,) * children)

    # A bit mask lists all compatible targets of the other return.
    compatible = {
        (d, h, a): sum(1 << b for b, r in enumerate(targets)
                       if compare(l, r, d, h))
        for d, h in product((2, 4), range(3)) for a, l in enumerate(targets)
    }
    full = (1 << len(targets)) - 1
    visited = 0

    def visit(events, options, partial):
        nonlocal visited
        visited += 1
        if not options:
            raise ValueError(("cluster", word, events))
        # Remaining pivot corners and masks for direct and child targets.
        (z, direct, child), *rest = options

        def take(kind, used, missing):
            reduced = []
            for w, md, mc in rest:
                d = dist(z - w)
                for a in used:
                    md &= compatible[d, kind, a]
                    mc &= compatible[d, kind + 1, a]
                if not (md or mc):
                    return
                reduced.append((w, md, mc))
            visit(events + [(z, kind, [targets[a] for a in used])],
                  reduced, partial or missing)

        while direct:
            a = (direct & -direct).bit_length() - 1
            direct &= direct - 1
            take(0, (a,), False)
        while child:
            a = (child & -child).bit_length() - 1
            child &= child - 1
            if not partial:
                take(1, (a,), True)
            # Siblings use the child only, with turn two, and distinct targets.
            others = child & compatible[2, 0, a]
            while others:
                b = (others & -others).bit_length() - 1
                others &= others - 1
                take(1, (a, b), False)

    visit([], [(z, full, full) for z in (2, 4, 6, 8)], False)
    return visited


def main():
    bounds()
    words = list(product((1,), (2, 4), (1,), (2, 4), (1,)))
    words += list(product((2, 4), (1,), (2, 4), (1,), (2, 4)))
    nodes = sum(cluster(w) for w in words)
    print("Target words", len(words), "search nodes", nodes, "survivors", 0)


if __name__ == "__main__":
    main()
