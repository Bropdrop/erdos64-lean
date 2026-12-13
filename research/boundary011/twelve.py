#!/usr/bin/env python3
"""Short closures and joint target constraints for THREE_BLOCKS.md."""
from functools import lru_cache
from itertools import combinations, product

SCHEDULE = ((1,), (4, 5), (3,), (4, 5))
EXITS = (4, 5, 7, 8)
LIMIT = 60
# All tested sums use at most 65 blocks with at most 12 vertices apiece.
POWERS = sum(1 << (1 << i) for i in range(2, 12))


def distance(i, j):
    return min((i-j) % 12, (j-i) % 12)


@lru_cache(None)
def sums(turns):
    """Bit k is set exactly when k is attainable, multiplicities ignored."""
    if not turns:
        return 1
    d = turns[-1]
    before = sums(turns[:-1])
    if d == 0:
        return before << 1
    return (before << (1+d)) | (before << (13-d))


def failure(turns):
    return not ((sum(turns) + len(turns)) % 2 or sums(tuple(sorted(turns))) & POWERS)


def middles(k):
    # A 4/5 position contributes one of the two distances independently.
    # Enumerate their counts, since order does not affect the sumset.
    for start in range(4):
        segment = [SCHEDULE[(start+i) % 4] for i in range(k)]
        fixed = tuple(opt[0] for opt in segment if len(opt) == 1)
        free = k - len(fixed)
        for fours in range(free+1):
            yield fixed + (4,)*fours + (5,)*(free-fours)


def check_single():
    for k in range(3, LIMIT):
        for mid, q in product(middles(k), range(7)):
            if failure(mid + (q,)):
                raise ValueError(("single return", k, mid, q))
    print("All even single returns checked through", LIMIT - 1, "scheduled turns")


@lru_cache(None)
def gaps(fixed):
    bad = set()
    for g in range(LIMIT+1):
        if g + 1 + len(fixed) < 4:
            continue  # simple triangle-free quotient
        for mid in middles(max(g-1, 0)):
            base = mid + fixed
            if any(failure(base + ends) for ends in product(range(7), repeat=2 if g else 1)):
                bad.add(g)
                break
    if any(g > 12 for g in bad):
        raise ValueError(("gap", fixed, bad))
    return bad


def branch_turns(i, j, depth, other_depth, t):
    if i == j:
        return (distance(t, -t),)
    return (distance(EXITS[i], EXITS[j]),) + (t,)*(depth + other_depth)


def positions(t):
    """For t=0 the broad position is terminal. Otherwise a child turns by t."""
    def extend(layout):
        i = len(layout)
        if i == 4:
            if min(min(old) for old in layout) == 0:
                yield layout
            return
        for depth in range(2 if t else 1):
            choices = []
            for x in range(13):
                if all(abs(x-y) in gaps(branch_turns(i, j, depth, len(old)-1, t))
                       for j, old in enumerate(layout) for y in old):
                    choices.append(x)
            for targets in combinations(choices, depth+1):
                if depth and targets[1]-targets[0] not in gaps(branch_turns(i, i, 1, 1, t)):
                    continue
                yield from extend(layout + (targets,))
    yield from extend(())


def check_layout(t, layout):
    # Sorted by target position so earlier targets are assigned angles first.
    events = sorted((x, i) for i, old in enumerate(layout) for x in old)
    for phase in range(4):
        for word in product(*(SCHEDULE[(phase+x) % 4] for x in range(events[-1][0]+1))):
            def extend(angles):
                if len(angles) == len(events):
                    raise ValueError(("compatible", t, layout, phase, word, angles))
                x, i = events[len(angles)]
                # Different links may use the very same corner.
                for a in range(12):
                    for k, b in enumerate(angles):
                        y, j = events[k]
                        fixed = branch_turns(i, j, len(layout[i])-1, len(layout[j])-1, t)
                        if y == x:
                            ring = fixed + (distance(a, b),)
                        else:
                            ring = (fixed + word[y+1:x] +
                                    (distance(b, 0), distance(a, word[x])))
                        if not failure(ring):
                            break
                    else:
                        extend(angles + (a,))
            extend(())


def main():
    check_single()
    for t in (0, 1, 3):
        # Check the gap bound even for pairs not reached by the backtracking.
        for i, j in combinations(range(4), 2):
            for a, b in product(range(2 if t else 1), repeat=2):
                gaps(branch_turns(i, j, a, b, t))
        if t:
            gaps(branch_turns(0, 0, 1, 1, t))
        layouts = list(positions(t))
        for layout in layouts:
            check_layout(t, layout)
        print("Child turn", t, "candidate layouts", len(layouts), "compatible", 0)
    print("Distinct fixed lists checked", gaps.cache_info().currsize)


if __name__ == "__main__":
    main()
