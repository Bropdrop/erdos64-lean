"""Two doubled neighbors of a clean path. See README.md for mask coverage."""

from collections import defaultdict


def require(ok, item):
    if not ok:
        raise ValueError(item)


def prune(pairs):
    kept = []
    for x, y in sorted(pairs, key=lambda z: (z[0].bit_count() + z[1].bit_count(), z)):
        if not any((x & a == a and y & b == b) or (x & b == b and y & a == a)
                   for a, b in kept):
            kept.append((x, y))
    return tuple(kept)


def step(states, units=2, fold=lambda x: x):
    out = defaultdict(set)
    for (a, j), row in states.items():
        k = j + (a == 1)
        if k > units:
            continue
        for b in (1, 3):
            total = 10 - a - b
            for x, y in row:
                p, q = x | (y << a), y | (x << a)
                for d in range(1, total):
                    if total == 4 and d == 2:
                        continue
                    u, v = fold(p << d), fold(q << (total - d))
                    out[b, k].add((min(u, v), max(u, v)))
    return {key: prune(row) for key, row in out.items()}


def start():
    # First position touches the bridge. Its incoming width is always one.
    return {(1, 1): [(1 << d, 0) for d in range(1, 5)], (3, 1): [(4, 0)]}


def close(states, a=1, units=2):
    masks = set()
    for x, y in states[a, units]:
        z = (x | y << a) if x.bit_length() % 2 else (y | x << a)
        require(z and not z & band(0, z.bit_length(), 1), z)
        masks.add(z)
    kept = []
    for x in sorted(masks, key=int.bit_count):
        if not any(x & z == z for z in kept):
            kept.append(x)
    require(kept, (a, units))
    for z in kept:
        values = [i for i in range(z.bit_length()) if z >> i & 1]
        require(all(j - i <= 8 for i, j in zip(values, values[1:])), z)
    return kept


def band(lo, hi, parity=0):
    return sum(1 << i for i in range(lo, hi + 1) if i % 2 == parity)


def induction(s, masks):
    cut = 2 * s + 27
    low = (1 << cut) - 1
    window = (1 << (5 * s + 6)) - (1 << (2 * s - 4))

    def fold(x):
        return ((x >> 4 & low) | (x >> 10 & ~low)) & window

    row = start()
    for _ in range(1, s):
        row = step(row)
    row = {key: prune({(x & window, y & window) for x, y in pairs})
           for key, pairs in row.items()}
    known = []
    while row not in known:
        known.append(row)
        require(len(known) < 20, s)
        for pairs in row.values():
            for pair in pairs:
                for x in pair:
                    parity = (x.bit_length() - 1) % 2
                    want = band(cut - 14, cut + 14, parity)
                    require(x & want == want and not x & band(0, x.bit_length(), 1 - parity),
                            (s, x))
        masks[s].update(close(row))
        row = step(step(row), fold=fold)
    print('base', s, 'families', len(known))


def add(x, y):
    z = 0
    while x:
        a = x & -x
        z |= y << (a.bit_length() - 1)
        x -= a
    return z


def separated():
    masks = defaultdict(set)
    row = start()
    for m in range(2, 36):
        row = step(row)
        if m == 3:
            triangle = {(1, 1): [(16, 0)], (3, 1): [(4, 0)]}
            masks[m].update(close(step(step(triangle))))
        elif m >= 4:
            masks[m].update(close(row))
    for s in (18, 19):
        induction(s, masks)
    powers = sum(1 << d for d in (16, 32, 64, 128, 256))
    missed = defaultdict(set)
    for m in range(3, 20):
        for n in range(m, max(19, 35 - m) + 1):
            total = m + n
            if n > 19 and total > 35:
                continue
            for x in masks[m]:
                for y in masks[n]:
                    z = add(x, y)
                    if total >= 12:
                        want = band(2 * total + 8, 5 * total - 10)
                        require(z & want == want, (m, n, x, y))
                    for h in range(5):
                        if total < 4 * h + 20 and not (z << (4 * h)) & powers:
                            missed[h].add(total)
    for h in range(5):
        print('bridge', h, 'possible totals', sorted(missed[h]))


def overlap():
    # One fixed shorter face at the first unit join.
    targets = sum(1 << d for d in (2, 4, 6, 8, 10, 16, 32, 64, 128, 256))
    states = {(b, 1): [(1 << i, 0) for i in range(1, 1 + (9 - b) // 2)] for b in (1, 3)}
    for s in range(2, 44):
        states = step(states, units=4)
        if s >= 14:
            require(all(x & targets for x in close(states, units=4)), s)
    print('four units, protected short arc, orders 14 through 43 passed')
    # Enter the omitted path at a face or a mixed contact.
    for mixed, a in ((False, 1), (True, 1), (True, 3)):
        if mixed:
            states = {(b, 1 + (a == 1)): [(1 << i, 0) for i in range(2, 10 - (a + b) // 2)]
                      for b in (1, 3)}
        else:
            states = {(b, 1): [(1 << i, 0) for i in range(5, 9 - b)] for b in (1, 3)}
        for s in range(2 + mixed, 7):
            states = step(states, units=4)
            if s >= 5:
                limit = 2 if mixed or s == 6 else 3
                for x in close(states, a, 4):
                    require(x & targets or any((x << (4 * (j + mixed))) & targets
                                               for j in range(1, limit + 1)), (s, a, x))
    print('omitted path increments passed')


if __name__ == '__main__':
    separated()
    overlap()
