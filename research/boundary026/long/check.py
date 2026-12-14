"""Exact arc lengths for orders 8 through 15, and shared-edge supply in eight positions."""
from collections import Counter
from itertools import product


def require(ok, subject):
    if not ok:
        raise ValueError(subject)


def step(short_end, long_end, d, join):
    # Bit j represents a path of length j, ending in the indicated choice.
    if join:
        short_end, long_end = long_end, short_end
    return (short_end | (long_end << 1)) << d, (long_end | (short_end << 1)) << (8-d)


def close(short_end, long_end, join):
    if join:
        short_end, long_end = long_end, short_end
    return short_end | (long_end << 1)


def direct(mask):
    return any(mask & (1 << k) for k in (8, 16, 32, 64))


def free_eight():
    # Same seven changes of position for each of the two initial choices.
    cases = 0
    for d in product((1, 3), repeat=8):
        for b in product((0, 1), repeat=8):
            if sum(b) % 2:
                continue
            first, second = (1 << d[0], 0), (0, 1 << (8-d[0]))
            for t, join in zip(d[1:], b):
                first = step(*first, t, join)
                second = step(*second, t, join)
            mask = close(*first, b[-1]) | close(*second, b[-1] ^ 1)
            require(direct(mask), (d, b))
            cases += 1
    print("order eight with no chord, even patterns", cases)


def fixed_first():
    # Make the chosen path in the fixed position choice zero. Its actual
    # length can be any of the four possibilities. The bordering bits
    # are arbitrary, so this relabeling imposes no restriction.
    states = {(1 << length, 0) for length in (1, 3, 5, 7)}
    odd = sum(1 << k for k in range(1, 121, 2))
    for m in range(2, 16):
        states = {step(*state, d, b) for state in states
                  for d in (1, 3) for b in (0, 1)}
        if m < 8:
            continue
        target = {8: 40, 9: 48, 10: 48, 11: 48, 12: 56, 13: 56}.get(m)
        residual = set()
        for state in states:
            for b in (0, 1):
                lengths = close(*state, b)
                if lengths & odd:
                    require(lengths & ~odd == 0, state)
                    continue
                if direct(lengths):
                    continue
                require(target is not None and lengths & (1 << target), (m, lengths))
                residual.add(lengths)
        print("fixed order", m, "states", len(states), "residual length sets", len(residual))


def supply():
    # For each last choice and residue retain the largest number of
    # internal shared edges. Both exterior choices of the block are fixed.
    counts = Counter()
    for short in product((1, 3), repeat=8):
        for bits in product((0, 1), repeat=9):
            best = {(0, 0): 0}
            for d, b in zip(short, bits):
                new = {}
                for (prior, residue), count in best.items():
                    for choice, length in enumerate((d, 8-d)):
                        key = choice, (residue + length + (b ^ prior ^ choice)) % 8
                        new[key] = max(new.get(key, -1), count + (length-1)//2)
                best = new
            totals = {}
            for (last, residue), count in best.items():
                key = (residue + (bits[-1] ^ last)) % 8
                totals[key] = max(totals.get(key, -1), count)
            require(set(totals) == {sum(bits) % 2 + i for i in (0, 2, 4, 6)}, (short, bits))
            require(min(totals.values()) >= 12, (short, bits, totals))
            counts[min(totals.values())] += 1
    print("eight free switches", sum(counts.values()), "by minimum supply", sorted(counts.items()))


if __name__ == "__main__":
    free_eight()
    fixed_first()
    supply()
