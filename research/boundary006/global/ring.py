"""Decide the ring length test of TERMINALS.md for one finite path spectrum.

A list of lengths is not a graph. A returned (t,c) requires graph hypotheses
and verification of the input path spectrum before it yields a counterexample.
Running this module directly tests arithmetic only, using synthetic sets.
"""

from itertools import combinations
from math import gcd


def _defects(steps, cutoff):
    result = {0}
    for n in range(1, cutoff):
        if any(n - d in result for d in steps if d > 0):
            result.add(n)
    return result


def _tail(s):
    """Test all t >= 6 B^2 in the borderline case."""
    a, b = min(s), max(s)
    base = a + 1
    assert base == b - a
    cutoff = base**2
    lower = _defects([v - a for v in s], cutoff)
    upper = _defects([b - v for v in s], cutoff)

    # Keep one sufficiently large power per recurring residue.
    power = 1
    while power < 6 * cutoff * base + 2 * cutoff:
        power *= 2
    representatives = {}
    while power % base not in representatives:
        representatives[power % base] = power
        power *= 2

    for u in range(3 * cutoff):
        for j in range(-((u + cutoff - 1) // 2), cutoff - u):
            if j % base not in representatives:
                continue
            if j + u not in lower and -2 * j - u not in upper:
                power = representatives[j % base]
                t = (power - j) // base
                return t, t - u
    return None


def _direct(s, stop):
    """Use a bit set for the sumset, for t strictly below stop."""
    sums = 1
    powers = 0
    power = 4
    while power <= stop * (max(s) + 1):
        powers |= 1 << power
        power *= 2
    for t in range(1, stop):
        new = 0
        for v in s:
            new |= sums << v
        sums = new
        if t >= 2:
            for c in range(int(t == 2), t + 1):
                if not ((sums << c) & powers):
                    return t, c
    return None


def avoiding_ring(spectrum):
    """Return (t,c) avoiding every power >=4 in tS+c, or None if impossible."""
    s = set(spectrum)
    if not s or any(type(x) is not int or x < 1 for x in s):
        raise ValueError("a nonempty set of positive integer lengths is required")
    a, b = min(s), max(s)
    g = gcd(*(v - a for v in s))
    if not g % 2:
        return 2, 1
    if g > 1:
        return g, 0
    base, span = a + 1, b - a
    if span < base:
        power = 4
        while power < 2 * base or power * (base - span) <= base * (b + 1):
            power *= 2
        t = power // base + 1
        return t, t
    if span > base:
        excess = span - base
        return _direct(s, (3 * span**2 + excess - 1) // excess)
    return _direct(s, 6 * base**2) or _tail(s)


def _test():
    # Separate plain-set enumeration on intentionally small synthetic sets.
    count = 0
    for size in range(1, 9):
        for s in combinations(range(1, 9), size):
            count += 1
            answer = avoiding_ring(s)
            start = 6 * (min(s) + 1) ** 2 if max(s) - min(s) == min(s) + 1 else 0
            tail = _tail(s) if start else None
            if tail:
                assert tail[0] >= start
            samples = {r for r in (answer, tail) if r}
            sums = {0}
            for t in range(1, max([40, start + 10] + [r[0] for r in samples]) + 1):
                sums = {x + y for x in sums for y in s}
                powers = {1 << k for k in range(2, (max(sums) + t).bit_length())}
                for length, c in samples:
                    if t == length:
                        assert t >= 2 and int(t == 2) <= c <= t
                        assert all(p - c not in sums for p in powers)
                if answer is None and 2 <= t <= 40:
                    for c in range(int(t == 2), t + 1):
                        assert any(p - c in sums for p in powers)
                if start and tail is None and t >= start:
                    for c in range(t + 1):
                        assert any(p - c in sums for p in powers)
    print(f"Ring arithmetic checks passed for {count} synthetic spectra.")


if __name__ == "__main__":
    _test()
