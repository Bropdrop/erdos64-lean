"""Tiny finite regression for the row lemmas, independent of any graph."""
from itertools import combinations, permutations, product
from math import gcd, prod


def subsets(family):
    for size in range(len(family) + 1):
        yield from combinations(family, size)


def instances(q, maximum):
    columns = range(q)
    sets = [frozenset(s) for s in subsets(columns)]
    marks = [f for f in subsets(sets[1:]) if f and all(
        not a <= b and not b <= a for a, b in combinations(f, 2))]
    possible = set()
    for m in product(range(maximum + 1), repeat=q):
        for s in sets:
            b = sum(m[i] for i in s)
            if b > 0 and gcd(b, *m) == 1:
                possible.add((b, m))
    rows = sorted(possible)
    assert len(rows) in (10, 12)
    totals = dict.fromkeys(("tested", "covered", "tight", "covers"), 0)
    for family in subsets(rows):
        # Check actual binary points, with a row active whenever it hits.
        hits = {y for y in sets if any(
            b == sum(m[i] for i in columns if i not in y)
            for b, m in family)}
        images = {frozenset()}
        for _, m in family:
            extra = {s | {i} for s in images for i in columns if m[i] and i not in s}
            images.update(extra)
        rank = max(map(len, images))
        largest = {s for s in images if len(s) == rank}
        for base in marks:
            totals["tested"] += 1
            survives = {s for s in sets if any(b <= s for b in base)}
            if len(survives | hits) != len(sets):
                continue
            totals["covered"] += 1
            assert largest <= survives
            h = min(map(len, base))
            assert rank >= h
            if rank != h:
                continue
            totals["tight"] += 1
            found = False
            for c in sets:
                j = tuple(i for i in columns if i not in c)
                a = [(b, m) for b, m in family if any(m[i] for i in j)]
                if len(a) + len(c) != rank:
                    continue
                found = True
                totals["covers"] += 1
                injections = {
                    f: prod(m[i] for (_, m), i in zip(a, f))
                    for f in permutations(j, len(a))
                }
                assert sum(injections.values()) == prod(b for b, _ in a)
                types = [tuple(m[i] % 2 for _, m in a) for i in j]
                zero = (0,) * len(a)
                span = {zero}
                for col in types:
                    span |= {tuple(v ^ w for v, w in zip(col, x)) for x in span}
                distinct = set(types) - {zero}
                if tuple(1 - b % 2 for b, _ in a) in span:
                    assert len(distinct) == len(a) and len(span) == 2**len(a)
                if all(b % 2 for b, _ in a):
                    assert all(types.count(col) % 2 for col in distinct)
                for z in subsets(j):
                    eq = any(b == sum(m[i] for i in j if i not in z)
                             for b, m in a)
                    inject = any(w and set(f) <= set(z)
                                 for f, w in injections.items())
                    assert eq != inject
            assert found
    print(f"q={q} max={maximum} rows={len(rows)}", totals)


if __name__ == "__main__":
    instances(2, 2)
    instances(3, 1)
