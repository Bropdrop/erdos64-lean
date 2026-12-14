#!/usr/bin/env python3
"""Arithmetic checks for the penultimate pivot in FINISH.md."""
from functools import lru_cache
from itertools import combinations_with_replacement, product


@lru_cache(None)
def sums(word):
    if not word:
        return 1
    d = word[-1]
    v = sums(word[:-1])
    return (v << (1 + d)) | (v << (11 - d))


# At most 54 scheduled turns and six others, each costing at most ten.
POWERS = sum(1 << (1 << k) for k in range(2, 10))
T = (2, 4)
ANGLES = range(1, 6)


def survives(word):
    return (sum(word) + len(word)) % 2 == 0 and not (sums(tuple(sorted(word))) & POWERS)


def singles():
    tested = 0
    live = set()
    for h in (0, 1):
        for n in range(2, 55):
            a = (n + h) // 2
            b = n - a
            for i in range(b):  # at least one four
                for c in ANGLES:
                    tested += 1
                    if survives((1,) * a + (2,) * i + (4,) * (b - i) + (c,)):
                        live.add((h, n))
    if live != {(0, 3), (1, 3), (1, 5)}:
        raise ValueError(live)
    print("Single tests", tested, "surviving (h,n)", sorted(live))


def gaps():
    tested = 0
    live = {}
    for h, d, e in product((0, 1), T, T):
        middle = (d, 1, e) + (1,) * h
        possible = set()
        for c in ANGLES:
            tested += 1
            if survives(middle + (c,)):
                possible.add(0)
        for n in range(55):
            for a in sorted({n // 2, (n + 1) // 2}):
                for i in range(n - a + 1):
                    prefix = (1,) * a + (2,) * i + (4,) * (n - a - i)
                    for ends in combinations_with_replacement(ANGLES, 2):
                        tested += 1
                        if survives(middle + prefix + ends):
                            possible.add(n + 1)
        live[h, d, e] = sorted(possible)
        allowed = {1, 2} if h else {0, 2, 4}
        if not h and d == e == 2:
            allowed.add(3)
        if not possible <= allowed:
            raise ValueError((h, d, e, possible))
    print("Comparison tests", tested, "surviving gaps", live)


def near():
    tested = 0
    for d, c in product(T, ANGLES):
        for p in T:
            tested += 1
            if survives((4, 1, p, c)) and survives((d, 1, 2, 4, p, c)):
                raise ValueError(("direct", d, c, p))
        tested += 1
        if survives((4, 1, 1, c)) and survives((d, 1, 2, 4, 1, c)):
            raise ValueError(("child", d, c))
    print("Near checks", tested, "survivors", 0)


if __name__ == "__main__":
    singles()
    gaps()
    near()
