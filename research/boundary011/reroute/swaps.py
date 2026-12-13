#!/usr/bin/env python3
"""Short even rings in the paired hexagon schedule. See SWAPS.md."""
from itertools import product

WEIGHTS = {"A": (2, 6), "B": (3, 5), "C": (4,)}


def fails(word, extra=0):
    sums = {extra}
    for letter in word:
        sums = {x + y for x in sums for y in WEIGHTS[letter]}
    return not (min(sums) & 1) and not any(
        s >= 4 and s & (s - 1) == 0 for s in sums
    )


def middle(k):
    for b in range(k + 1):
        if abs(k - 2 * b) <= 2:
            yield "B" * b + "A" * (k - b)


def check(kind, observed, expected):
    if observed != expected:
        raise ValueError((kind, observed, expected))


def single():
    bad = set()
    for k in range(2, 41):
        for mid, close in product(middle(k), "ABC"):
            if fails(mid + close):
                bad.add((mid, close))
    check("single", bad, {("AA", "A"), ("BB", "C")})
    print("Single-return exceptions", sorted(bad))


def gaps():
    expected = {
        ("B", 0): {1, 4, 10},
        ("BA", 0): {3},
        ("BB", 0): {0, 3, 9},
        ("BAA", 0): {2},
        ("BBB", 0): {2, 8},
        ("B", 4): {0, 2, 3, 9},
    }
    for (fixed, extra), gaps in expected.items():
        seen = set()
        for gap in range(41):
            k = max(0, gap - 1)
            for mid, ends in product(middle(k), product("ABC", repeat=1 if gap == 0 else 2)):
                # An initial B in a swapped pair has the other link
                # occupying the opposite corner of the earlier target.
                if mid.count("B") - mid.count("A") == 2 and ends[0] == "C":
                    continue
                if fails(mid + "".join(ends) + fixed, extra):
                    seen.add(gap)
        check((fixed, extra), seen, gaps)
        print("Fixed turns", fixed, "additional length", extra, "gaps", sorted(seen))


def odd_detours():
    for f in (0, 1):
        seen = set()
        for i in range(2-f, 41):
            k = i - 1
            counts = {(k + 1) // 2}
            if k and i % 2:
                counts.add(k // 2 + 1)
            for b, close in product(counts, "ABC"):
                if fails("B" * (b + 1 + f) + "A" * (k-b) + close, 4):
                    seen.add((i, 1 + "ABC".index(close)))
        expected = ({(3, 1), (3, 2), (3, 3), (9, 2), (9, 3)}
                    if f else {(4, 2), (10, 3)})
        check(("odd detour", f), seen, expected)
        print("Odd detour", f, "exceptions", sorted(seen))


if __name__ == "__main__":
    single()
    gaps()
    odd_detours()
