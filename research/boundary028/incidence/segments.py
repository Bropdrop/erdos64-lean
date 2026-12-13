"""Exact arc-length certificates for a circuit with two fixed positions."""
from functools import lru_cache


def expect(ok, case):
    if not ok:
        raise ValueError(case)


def minimal(values):
    # Keep an inclusion-minimal subfamily of bitsets.
    kept = []
    for mask in sorted(set(values), key=int.bit_count):
        if not any(mask & x == x for x in kept):
            kept.append(mask)
    return kept


def trim(states):
    # Comparing only within buckets is sufficient. More states may remain.
    groups = {}
    for a, b, w in states:
        groups.setdefault((a & -a, b & -b, w), []).append((a, b))
    for (_, _, w), pairs in groups.items():
        kept = []
        for a, b in sorted(pairs, key=lambda p: p[0].bit_count() + p[1].bit_count()):
            if not any((u & a) == u and (v & b) == v for u, v in kept):
                kept.append((a, b))
                yield a, b, w


WIDTHS = (1, 3, 5)


def initial():
    return {(1, 0, w) for w in WIDTHS}


def advance(states, small=None):
    for x, y, w in states:
        for b in WIDTHS:
            for d in range(1, (10-w-b)//2 + 1):
                e = 10-w-b-d
                if small is not None and (e < 5) != small:
                    continue
                for p, q in ((x, y), (y, x)):
                    yield (p | (q << w)) << d, (q | (p << w)) << e, b


def closed(states):
    return minimal(p | (q << w) for x, y, w in states
                   for p, q in ((x, y), (y, x)))


@lru_cache(None)
def sums(a, b):
    mask = 0
    while a:
        mask |= b << ((a & -a).bit_length() - 1)
        a &= a-1
    return mask


def failures(m, first, second, fixed):
    budget = (m+1)//2 - 2
    target = sum(1 << l for l in range(8, 8*m+1, 8)
                 if (1 << (l-1).bit_length()) - l <= 8*budget)
    bad = set()
    for a in first:
        for b in second:
            mask = sums(a, b)
            for h in fixed:
                if (a.bit_length() ^ b.bit_length() ^ h) & 1:
                    continue
                if not (mask << h) & target:
                    bad.add(h)
    return bad


def fifteen():
    # Count positions where neither option has length at least five.
    levels = [initial(), set(), set(), set()]
    tables = {}
    for n in range(1, 8):
        layers = [set(advance(s, False)) for s in levels]
        for j in range(1, 4):
            layers[j].update(advance(levels[j-1], True))
        levels = [set(trim(s)) for s in layers]
        if n >= 6:
            tables[n] = [closed(s) for s in levels]
    for i in range(4):
        for j in range(4-i):
            a, b = tables[6][i], tables[7][j]
            expect(a and b and not failures(15, a, b, (12, 13)), (i, j))
    print("order 15 with six and seven free positions, ten exception counts passed")


def main():
    tables = [[1 << w for w in (0,) + WIDTHS]]
    states = initial()
    for n in range(1, 34):
        states = set(trim(set(advance(states))))
        row = closed(states)
        for mask in row:
            parity = (mask.bit_length()-1) % 2
            expect(mask and all(i % 2 == parity for i in range(mask.bit_length())
                                if (mask >> i) & 1), (n, mask))
        tables.append(row)
        if n == 8:
            for mask in row:
                # Each choice of residue of the appropriate parity.
                for r in range((mask.bit_length()-1) % 2, 8, 2):
                    vals = [x for x in range(r, mask.bit_length(), 8) if mask >> x & 1]
                    expect(vals and min(vals) <= 39 and max(vals) >= 22, (mask, r))
            print("eight-position residue bounds 39 and 22 verified")
        m = n+2
        if m < 9:
            continue
        lengths = {14: (1,), 15: range(1, 7), 16: (2,)}.get(m, (0,))
        for k in lengths:
            bad = failures(m, tables[k], tables[n-k], range(2, 15))
            expect(bad <= ({12, 13} if m == 15 else set()), (m, k, bad))
        print("order", m, "closed sets for", n, "positions", len(row), flush=True)
    fifteen()


if __name__ == "__main__":
    main()
