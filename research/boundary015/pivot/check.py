#!/usr/bin/env python3
"""Exhaust the short return words and compatible groups of returns."""

from functools import lru_cache
from itertools import product

# Read backwards, from the terminal vertex towards the initial block.
SCHEDULE = {7: ((1,), (1,), (1,), (3,), (2,), (3,)),
            9: ((1,), (1, 2), (4,), (2, 3))}


@lru_cache(None)
def avoids(k, turns):
    lengths = {0}
    for d in turns:
        weights = [1+d, 1+k-d] if d else [1]
        lengths = {a+b for a in lengths for b in weights}
    return all(x < 4 or (x & (x-1)) != 0 for x in lengths)


def bad(k, turns):
    return avoids(k, tuple(sorted(turns)))


def corners(distances):
    return [x for d in distances for x in (-d, d)]


def check_suffix(k, word):
    # One closing turn plus r prescribed turns, processing every multiset.
    words = {()}
    for r in range(1, 48):
        words = {tuple(sorted(ds+(d,))) for ds in words for d in word[r-1]}
        if r >= 8:
            for ds in words:
                for a in range(k//2+1):
                    if bad(k, ds+(a,)):
                        raise ValueError(("bad long suffix", k, ds, a))


def check_prefix(k, terminal, pivot, prefix):
    def dist(i):
        return min(i % k, -i % k)

    def options(fixed):
        # fixed contains either the pivot turn or the child and pivot turns.
        return [(x, i) for x in range(3-len(fixed), 8)
                for i in range(k)
                if len(fixed)+x-1 < 8
                and bad(k, fixed+prefix[:x-1]+(dist(i),))]

    def compare(a, b, extra):
        x, i = a
        y, j = b
        if x == y:
            return bad(k, (dist(i-j),)+extra)
        if x > y:
            x, i, y, j = y, j, x, i
        return bad(k, (dist(i-prefix[x-1]), dist(j))+prefix[x:y-1]+extra)

    groups = {}
    for c in corners(pivot):
        choices = []
        for direct in options((abs(c),)):
            choices.append(((0, direct),))

        def siblings(chosen):
            if len(chosen) == len(exits):
                choices.append(chosen)
                return
            f = exits[len(chosen)]
            for a in events[f]:
                if all(a[0] != b[0] and compare(a, b, (dist(f-g),))
                       for g, b in chosen):
                    siblings(chosen+((f, a),))

        exits = corners(terminal)
        events = {f: options((abs(f), abs(c))) for f in exits}
        siblings(())
        groups[c] = choices

    def compatible(c, first, d, second):
        for f, a in first:
            for g, b in second:
                if f == g == 0 and a[0] == b[0]:
                    return False
                extra = (dist(c-d),)+tuple(abs(e) for e in (f, g) if e)
                if not compare(a, b, extra):
                    return False
        return True

    def visit(chosen, child):
        if len(chosen) == len(order):
            if child:
                raise ValueError(("compatible returns", k, prefix, chosen))
            return 1
        c = order[len(chosen)]
        return 1 + sum(visit(chosen+((c, group),), child or bool(group[0][0]))
                       for group in groups[c]
                       if all(compatible(c, group, d, other) for d, other in chosen))

    order = corners(pivot)
    return visit((), False)


def main():
    for k, period in SCHEDULE.items():
        for phase in range(len(period)):
            word = (period*48)[phase:phase+48]
            check_suffix(k, word)
            counts = [check_prefix(k, word[0], word[1], prefix)
                      for prefix in product(*word[2:8])]
            print(k, "phase", phase, "prefixes", len(counts),
                  "joint search nodes", sum(counts))


if __name__ == "__main__":
    main()
