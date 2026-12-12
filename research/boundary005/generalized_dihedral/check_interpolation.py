#!/usr/bin/env python3
"""Finite regression checks for the interpolation lemma and detours.

Enumerate every properly marked sheet cycle of length 3 through 10, without
quotienting by rotations or color permutations. The general proof is in
README.md. This script checks the constructed vertex lists on these cases
and stress-tests the orientation argument in docs/INVOLUTIONS.md.
"""
from itertools import product

MARKS = ({1, 2}, {1, 3}, {2, 3})


def choices(a):
    """Yield (requested direct joins, outgoing bits) in both proven ranges."""
    k = len(a)
    if not any(v == 0 for v in a):
        yield 0, [0]*k
        for m in range(1, k-1):
            yield m, [1]*(m+1) + [0]*(k-m-1)
        return
    assert a[0] == 0
    for m in range(k//2 + 1):
        bits, made = [0]*k, 0
        for i in range(k-1):
            if made == m:
                break
            if bits[i-1] == a[i]:
                bits[i] = 1
                made += 1
            else:
                bits[i] = a[i+1]
        assert made == m
        yield m, bits
    for m in range(1, sum(a)+1):
        bits = [1] + [0]*(k-1)
        made = 1
        for i in range(1, k-1):
            if made == m:
                break
            bits[i] = 1
            made += a[i]
        assert made == m
        yield m, bits


def verify(marks):
    k = len(marks)
    common = [next(iter(marks[i-1] & marks[i])) for i in range(k)]
    a = [int(common[i-1] != common[i]) for i in range(k)]
    if 0 in a:
        j = a.index(0)
        a, marks, common = (v[j:] + v[:j] for v in (a, marks, common))

    # Build the actual edges common to all basic tables.
    edges = set()

    def add(u, v):
        assert u != v
        edges.add((u, v))
        edges.add((v, u))

    for i in range(2*k):
        for color in (1, 2, 3):
            add((i, 0), (i, color))
    for i, mark in enumerate(marks):
        b, c = mark
        add((i, b), ((i+1) % k, c))
        add((i, c), ((i+1) % k, b))
    ordinary = edges.copy()
    for mode in ("basic", "fixed", "fresh"):
        edges = ordinary.copy()
        if mode != "basic":
            for i in range(k):
                b, c = marks[i-1] ^ marks[i]
                j = k+i if mode == "fresh" else i
                add((i, b), (j, c))
                add((i, c), (j, b))

        for m, x in choices(a):
            walk = []
            expected = 3*k - 2*m
            for i, A in enumerate(common):
                B, = marks[i-1] - {A}
                C, = marks[i] - {A}
                y = x[i-1] == a[i]
                if x[i] and y:
                    walk.append((i, A))
                elif mode == "basic":
                    walk += [(i, A if y else B), (i, 0), (i, A if x[i] else C)]
                else:
                    if y:
                        walk += [(i, A), (i, 0)]
                    walk.append((i, B))
                    if mode == "fresh":
                        walk += [(k+i, C), (k+i, 0), (k+i, B)]
                        expected += 4 if x[i] or y else 2
                    else:
                        expected += 1 if x[i] or y else -1
                    walk.append((i, C))
                    if x[i]:
                        walk += [(i, 0), (i, A)]
            assert len(walk) == expected == len(set(walk))
            assert all((u, v) in edges for u, v in zip(walk, walk[1:] + walk[:1]))


def stress_orientations(k):
    """Check even arbitrary bits, including those unrealizable by marks."""
    target = 1 << (2*k - 1).bit_length()
    assert 3*k < target <= 4*k - 8
    for a in product((0, 1), repeat=k):
        # Renumber so any exceptional positions are first. The proof
        # needs at most two, with the first of type 00 when there is one.
        odd = sum(a) % 2
        exceptions = odd if k % 4 == 0 else 2 - odd
        x = [0]*k
        for i in range(1, k):
            incoming = int(x[i-1] == a[i])
            x[i] = incoming if i < exceptions else 1 - incoming
        y = [int(x[i-1] == a[i]) for i in range(k)]
        assert [i for i in range(k) if x[i] == y[i]] == list(range(exceptions))
        assert not exceptions or x[0] == y[0] == 0
        basic = k + 2*sum(not (u and v) for u, v in zip(x, y))
        gain = 2 if k % 4 == 2 and basic == 3*k else 0
        # Worst case. Each exceptional position consumes an available slot
        # and the gain of two costs one further slot on a shared sheet.
        available = k//2 - 2 - exceptions - int(gain != 0)
        fours, remainder = divmod(target - basic - gain, 4)
        assert remainder == 0 and 0 <= fours <= (available + 1)//2
    print(f"Checked all {2**k} orientation inputs at length {k}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    count = 0
    for length in range(3, 11):
        for word in product(MARKS, repeat=length):
            if all(word[i-1] != word[i] for i in range(length)):
                verify(word)
                count += 1
    print(f"Checked interpolation and detours on all {count} proper mark words of lengths 3 to 10")
    for length in (10, 18, 20):
        stress_orientations(length)
