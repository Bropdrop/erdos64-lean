"""Bounded straight circuits with alternating repeated visits, by length and gap."""

import argparse
from functools import cache
from itertools import product


def words(n, d):
    """Merge singleton letters, with the first minimum gap fixed at positions 0,d."""
    a = list(range(n))
    a[d] = 0

    def rec(i):
        if i == n:
            yield tuple(a)
            return
        if a[i] == i:
            for j in range(i + d, min(n, i + n - d + 1)):
                if a[j] != j:
                    continue
                # A shared neighbor would give a doubled edge of the link graph.
                other = (a[j - 1], a[(j + 1) % n])
                if a[i - 1] in other or a[(i + 1) % n] in other:
                    continue
                a[j] = i
                yield from rec(i + 1)
                a[j] = j
        yield from rec(i + 1)

    yield from rec(1)


def alternating(pairs):
    return any(i < k < j < l for i, j in pairs for k, l in pairs)


@cache
def hits(m, f):
    for i in range(m - f + 1):
        for j in range(f + 1):
            x = 3*m + f + 3*i + j
            if x >= 4 and x & (x - 1) == 0:
                return True
    return False


def code(i, side, j, other):
    """At a cross turn, which assignment of preferred sides makes this near?"""
    return 2*side + other if i < j else side + 2*other


def rings(a):
    """Yield simple ring orders and lists of cross-turn requirements."""
    n = len(a)
    adj = {v: [] for v in a}
    for i, u in enumerate(a):
        for side in (0, 1):
            j = (i + 2*side - 1) % n
            adj[u].append((i, side, a[j], j, 1 - side))

    def turn(u, i, side, j, other):
        return () if i == j else ((u, code(i, side, j, other)),)

    def walk(u, incoming, seen, req):
        for i, side, v, j, other in adj[u]:
            if (i, side) == incoming or v < start:
                continue
            if v == start:
                if u > first:
                    yield (len(seen), req + turn(u, i, side, *incoming)
                           + turn(v, j, other, k, initial))
            elif v not in seen:
                yield from walk(v, (j, other), seen | {v},
                                req + turn(u, i, side, *incoming))

    for start, edges in adj.items():
        for k, initial, first, j, other in edges:
            if first > start:
                yield from walk(first, (j, other), {start, first}, ())


def failures(a, pairs):
    fixed = {}
    for i, j in pairs:
        for u, v in ((i, j), (j, i)):
            part = a[u:v] if u < v else a[u:] + a[:v]
            if len(set(part)) == len(part):
                # An interval with no internal repetition has to close near.
                need = code(u, 1, v, 0)
                if i in fixed and fixed[i] != need:
                    return
                fixed[i] = need
    pending = []
    for m, turns in rings(a):
        if not turns:
            continue
        if all(v in fixed for v, x in turns):
            if hits(m, sum(fixed[v] != x for v, x in turns)):
                return
        else:
            pending.append((m, turns))
    rest = [v for v, j in pairs if v not in fixed]
    for choices in product(range(4), repeat=len(rest)):
        val = {**fixed, **dict(zip(rest, choices))}
        if not any(hits(m, sum(val[v] != x for v, x in turns)) for m, turns in pending):
            yield val


def check(n, d):
    count = crossed = 0
    for a in words(n, d):
        count += 1
        pairs = [(u, i) for i, u in enumerate(a) if u != i]
        if alternating(pairs):
            crossed += 1
            for val in failures(a, pairs):
                raise ValueError((a, val))
    print("length", n, "gap", d, "words", count, "alternating", crossed, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--length", type=int, choices=range(6, 17))
    parser.add_argument("--gap", type=int, choices=range(3, 9))
    args = parser.parse_args()
    if args.gap and (not args.length or args.gap > args.length // 2):
        parser.error("a gap requires a length at least twice the gap")
    for n in ([args.length] if args.length else range(6, 17)):
        for d in ([args.gap] if args.gap else range(3, n // 2 + 1)):
            check(n, d)
