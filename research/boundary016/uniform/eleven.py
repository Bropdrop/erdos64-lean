#!/usr/bin/env python3
"""Eleven-cycles at girth eleven. Includes both long and short suffix checks."""

from functools import lru_cache
from itertools import product

PERIOD = ((1,), (1, 2), (5,), (3, 4))
ORDERS = (((1, -1, 2, -2), (2, 1, -1)), ((5,),),
          ((3, -3, 4, -4), (4, 3, -3, -4)), ((1, -1),))


def dist(i):
    return min(i % 11, -i % 11)


@lru_cache(None)
def test(turns):
    lengths = {0}
    for d in turns:
        weights = (1+d, 12-d) if d else (1,)
        lengths = {a+b for a in lengths for b in weights}
    return min(lengths) >= 11 and all((x & (x-1)) != 0 for x in lengths)


def possible(turns):
    return test(tuple(sorted(turns)))


def long_runs(word):
    words = {()}
    for i in range(31):
        words = {tuple(sorted(t+(d,))) for d in word[i] for t in words}
        if i+1 >= 11:
            for t in words:
                for e in range(6):
                    if possible(t+(e,)):
                        raise ValueError(("long return", t, e))


def check(terminal, prefix, order):
    def options(fixed):
        # Direct returns permit x=1. Child returns to x=0 are added below.
        return [(x, i) for x in range(1, 12-len(fixed)) for i in range(11)
                if possible(fixed+prefix[:x-1]+(dist(i),))]

    def compare(a, b, extra):
        x, i = a
        y, j = b
        if x == y:
            return possible((dist(i-j),)+extra)
        if x > y:
            x, i, y, j = y, j, x, i
        if x == 0:
            return possible((dist(i), dist(j))+prefix[:y-1]+extra)
        return possible((dist(i-prefix[x-1]), dist(j))+prefix[x:y-1]+extra)

    def choices(c):
        result = []
        if c != order[0]:
            result.extend(((0, a),) for a in options((abs(c),)))
        exits = [f for t in terminal for f in (-t, t)]
        events = {}
        for f in exits:
            events[f] = options((abs(f), abs(c)))
            events[f].extend((0, i) for i in range(11)
                             if possible((abs(f), dist(i-c))))

        def siblings(chosen):
            if len(chosen) == len(exits):
                result.append(chosen)
                return
            f = exits[len(chosen)]
            for a in events[f]:
                if all(compare(a, b, (dist(f-g),)) for g, b in chosen):
                    siblings(chosen+((f, a),))

        siblings(())
        return result

    def shared(c, first, d, second):
        if not (first[0][0] and second[0][0] and dist(c-d) >= 4):
            return False
        if terminal not in ((1,), (5,)):
            raise ValueError("unexpected shared-child phase")
        for shift in (-5, -4, 4, 5):
            if dist(c-d)+abs(shift) < 9:
                continue
            zero1 = [(f, i) for f, (x, i) in first if x == 0]
            zero2 = [(f, i) for f, (x, i) in second if x == 0]
            if zero1 != ([(shift, d % 11)] if abs(shift) in terminal else []):
                continue
            if zero2 != ([(-shift, c % 11)] if abs(shift) in terminal else []):
                continue
            if all(compare(a, b, (dist(f-g-shift),))
                   for f, a in first for g, b in second if a[0] and b[0]):
                return True
        return False

    def routes(c, group):
        for f, a in group:
            if a[0]:
                yield c, abs(f), a
                for r, (x, i) in group:
                    if x == 0:
                        yield i, dist(r-f), a

    def compatible(c, first, d, second):
        if shared(c, first, d, second):
            return True
        for u, h, a in routes(c, first):
            for v, j, b in routes(d, second):
                extra = (dist(u-v),)+tuple(e for e in (h, j) if e)
                if not compare(a, b, extra):
                    return False
        return True

    groups = {c: choices(c) for c in order}

    def visit(chosen):
        if len(chosen) == len(order):
            raise ValueError(("compatible returns", prefix, chosen))
        c = order[len(chosen)]
        return 1 + sum(visit(chosen+((c, group),)) for group in groups[c]
                       if all(compatible(c, group, d, other) for d, other in chosen))

    return visit(())


def main():
    for phase, lists in enumerate(ORDERS):
        word = (PERIOD*10)[phase:]
        long_runs(word)
        if {order[0] for order in lists} != set(word[1]):
            raise ValueError("incomplete pivot distances")
        for order in lists:
            if len(set(order)) != len(order) or not all(abs(c) in word[1] for c in order):
                raise ValueError("invalid pivot departures")
            counts = [check(word[0], prefix, order)
                      for prefix in product(*word[2:11])]
            print("phase", phase, "corners", order, "prefixes", len(counts),
                  "joint search nodes", sum(counts))


if __name__ == "__main__":
    main()
