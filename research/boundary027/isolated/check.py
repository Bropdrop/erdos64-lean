"""Exhaust balanced lifts with an optional chord at orders five through eight."""
from collections import Counter


def require(condition, subject):
    if not condition:
        raise ValueError(subject)


def chords(m, short):
    # The chord can occur in the short arc at i only if its length is three.
    yield 0, 0, 0
    for j in range(2, m//2 + 1):
        ends = 1 | (1 << j)
        for blocked in (0, 1, 1 << j, ends):
            if not (ends & ~short & ~blocked):
                yield j, ends, blocked


def margin(m, short, ends, blocked, good):
    # A signature records all 24-lifts traversing a particular internal slot.
    counts = Counter()
    for i in range(m):
        d = (short >> i) & 1  # (short length - 1) / 2
        for arc, slots in enumerate((d, 3-d)):
            if ends & (1 << i) and ((blocked >> i) & 1) == arc:
                slots -= 1
            require(slots >= 0, (short, ends, blocked, i, arc))
            signature = tuple(x for x in good if ((x >> i) & 1) == arc)
            if slots and signature:
                counts[i, signature] += slots
    missing = Counter()
    for (i, signature), slots in counts.items():
        # At most one outside face can pair slots of two given origins.
        others = sum(j != i and other == signature for j, other in counts)
        missing[i] += max(0, slots - others)
    return max(missing.values(), default=0)


def check(m):
    choices = range(1 << m)
    transitions = [x ^ (x >> 1) ^ ((x & 1) << (m-1)) for x in choices]
    totals, residual, need_four = Counter(), Counter(), Counter()
    for short in choices:
        # A set bit of short denotes length three. A set bit of x chooses long.
        base = m + 2*short.bit_count()
        arcs = [base + 2*(x & short).bit_count() + 6*(x & ~short).bit_count()
                for x in choices]
        options = list(chords(m, short))
        for joins in choices:
            if (m + joins.bit_count()) % 2:
                continue
            direct, target = [], []
            for x, length, change in zip(choices, arcs, transitions):
                length += (joins ^ change).bit_count()
                if length in (8, 16, 32, 64):
                    direct.append(x)
                elif length == 24:
                    target.append(x)
            for j, ends, blocked in options:
                totals[j] += 1
                if not ends:
                    if direct:
                        continue
                    good = target
                else:
                    if any(x & ends != blocked for x in direct):
                        continue
                    good = [x for x in target if x & ends != blocked]
                residual[j] += 1
                score = margin(m, short, ends, blocked, good)
                if score == 2:
                    need_four[j] += 1
                require(score >= (2 if m == 5 and ends else 3),
                        (m, short, joins, ends, blocked, good))
    expected = {5: [16, 98], 6: [1, 27, 21], 7: [0, 0, 0], 8: [0, 0, 0, 0]}
    keys = [0] + list(range(2, m//2+1))
    require([residual[k] for k in keys] == expected[m], (m, residual))
    require(totals[0] == 2**(2*m-1), (m, totals))
    for j in keys[1:]:
        require(totals[j] == 9*2**(2*m-3), (m, totals))
    require(need_four == ({2: 14} if m == 5 else {}), (m, need_four))
    print("order", m, "gap, patterns, requiring detour, margin two",
          [(k, totals[k], residual[k], need_four[k]) for k in keys])


if __name__ == "__main__":
    for order in range(5, 9):
        check(order)
