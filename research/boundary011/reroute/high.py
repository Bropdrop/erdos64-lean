#!/usr/bin/env python3
"""Allow coincident contacts in the paired hexagon schedule, see HIGH.md."""
from itertools import product

WEIGHTS = ((1,), (2, 6), (3, 5), (4,))


def fails(word, extra):
    values = set(extra)
    for d in word:
        values = {v+w for v in values for w in WEIGHTS[d]}
    return min(values) % 2 == 0 and not any(
        v >= 4 and v & (v-1) == 0 for v in values
    )


def check(kind, observed, expected):
    if observed != expected:
        raise ValueError((kind, observed, expected))


def middle(k):
    for b in range(k+1):
        if abs(k-2*b) <= 2:
            yield (1,)*(k-b) + (2,)*b


def single():
    bad = set()
    for k in range(2, 41):
        for mid, close in product(middle(k), range(4)):
            if fails(mid + (close,), (0,)):
                bad.add((mid, close))
    check("single", bad, {((1, 1), 1), ((2, 2), 3)})
    print("Single return exceptions", sorted(bad))


PAIRS = (1, 4, 10)
GENERAL = (0, 1, 2, 3, 4, 9, 21)
OPPOSITE = (2, 3, 9)


def gaps():
    expected = {
        ("B", (0,)): PAIRS,
        ("BA", (0,)): (3, 9),
        ("BB", (0,)): (0, 3, 9),
        ("BAA", (0,)): (2,),
        ("BBB", (0,)): (2, 3, 8),
        ("B", (4,)): GENERAL,
        ("B", (4, 6)): OPPOSITE,
    }
    for (fixed, extra), wanted in expected.items():
        seen = set()
        for gap in range(41):
            k = max(gap-1, 0)
            for mid, ends in product(middle(k), product(range(4), repeat=1 if gap == 0 else 2)):
                word = mid + ends + tuple(1 if c == "A" else 2 for c in fixed)
                if not fails(word, extra):
                    continue
                seen.add(gap)
                if fixed == "B" and extra == (0,):
                    if not set(ends) <= {2, 3} or (gap == 1 and set(ends) != {2, 3}):
                        raise ValueError(("targets", gap, ends))
                if extra == (4,):
                    if gap in (1, 4) and set(ends) != {0, 3}:
                        raise ValueError(("coincidence", gap, ends))
                    if gap == 2 and ends != (3, 3):
                        raise ValueError(("opposite", gap, ends))
        check((fixed, extra), sorted(seen), list(wanted))
        print("Fixed turns", fixed, "extra", extra, "gaps", sorted(seen))


def placements(cross, opposite):
    # Within each pair order is arbitrary. Translate and reflect so
    # that pair one is (0, g). Pair two is (x, y), with 0 opposite
    # x and g opposite y for the last-block collision test.
    for g in PAIRS:
        for sign, a, step, b in product((-1, 1), opposite, (-1, 1), opposite):
            x, y = sign*a, g + step*b
            if (abs(x-y) in PAIRS and abs(x-g) in cross and abs(y) in cross):
                lo = min(0, g, x, y)
                yield (g, abs(x-y)), tuple(sorted(z-lo for z in (0, g, x, y)))


def pairs():
    check("siblings", list(placements((2, 3, 8), (2, 3, 8))), [])
    seen = set(placements(GENERAL, OPPOSITE))
    normalized = {(tuple(sorted(gaps)), positions) for gaps, positions in seen}
    check("collision", normalized, {
        ((1, 1), (0, 1, 2, 3)), ((1, 1), (0, 1, 3, 4)),
        ((1, 4), (0, 1, 2, 4)), ((1, 4), (0, 2, 3, 4)),
    })
    print("Candidate collision layouts", sorted(normalized))


def odd_detours():
    for f in (0, 1):
        bad = set()
        for i in range(2-f, 41):
            k = i-1
            counts = {(k+1)//2}
            if k and i % 2:
                counts.add(k//2+1)
            for b, close in product(counts, range(4)):
                if fails((2,)*(b+1+f) + (1,)*(k-b) + (close,), (4,)):
                    bad.add((i, close))
        expected = ({(3, 1), (3, 2), (3, 3), (9, 2), (9, 3)}
                    if f else {(4, 2), (10, 3)})
        check(("odd detour", f), bad, expected)
        print("Odd detour", f, "exceptions", sorted(bad))


def star():
    # The prescribed part starts at index one. There can be a final
    # unpaired B, so allowing either imbalance of one suffices.
    tests = 0
    for k in range(41):
        for b in {k//2, (k+1)//2}:
            mid = (1,)*(k-b) + (2,)*b
            for weight in (1, 2):
                if k >= 2:
                    check(("star return", k, b, weight), fails(mid, (weight,)), False)
                    tests += 1
                for fixed, d in product(((2,), (2, 1), (2, 2)), range(4)):
                    check(("star gap", k, b, weight, fixed, d),
                          fails(mid + fixed + (d,), (weight,)), False)
                    tests += 1
    for i in range(2, 41, 2):
        for weight in (1, 2):
            turns = (1,)*(i//2-1) + (2,)*(i//2+1)
            check(("star detour", i, weight), fails(turns, (weight+4,)), False)
            tests += 1
    print("Star root tests", tests)


if __name__ == "__main__":
    single()
    gaps()
    pairs()
    odd_detours()
    star()
