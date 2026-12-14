"""Exhaust paired returns on the ten-cycle, then test one joined pair at a time."""

from collections import Counter
from functools import lru_cache
from itertools import combinations


# A label (i, d, s) carries an odd return of length 17-d and an
# even-cycle return of length 18-d (s=0) or 10-d (s=1).
LABELS = tuple((i, d, s) for i in range(10) for d in range(1, 9)
               for s in ((0, 1) if d in (1, 3, 4, 5) else (0,)))
REQUESTS = {e: {e[0], 10 + (e[0] + e[1]) % 10} for e in LABELS}
ROOTS = {e: {x % 10 for x in REQUESTS[e]} for e in LABELS}
ALL = set(range(20))


def require(ok, case):
    if not ok:
        raise ValueError(case)


def conflict(pairs, base, count, short):
    """Try both ways to connect disjoint exterior pairs around the face."""
    vertices = sorted(x for pair in pairs for x in pair)
    require(len(set(vertices)) == len(vertices), pairs)
    link = dict(pairs)
    link.update({j: i for i, j in pairs})
    for offset in (0, 1):
        arcs = [(vertices[i], vertices[(i + 1) % len(vertices)])
                for i in range(offset, len(vertices), 2)]
        ring = dict(arcs)
        ring.update({j: i for i, j in arcs})
        x = vertices[0]
        steps = 0
        while True:
            x = ring[link[x]]
            steps += 1
            if x == vertices[0]:
                break
        if steps != len(pairs):
            continue
        length = base + sum((j - i) % 10 for i, j in arcs)
        if length - 7 * short < 10:
            return True
        for losses in range(short + 1):
            low = length - 7 * losses
            if any(low <= power <= low + count - short for power in (16, 32, 64)):
                return True
    return False


@lru_cache(None)
def independent(labels):
    if len(set().union(*(ROOTS[e] for e in labels))) != 2 * len(labels):
        return True  # no test on this subset
    pairs = [tuple(sorted(ROOTS[e])) for e in labels]
    return not conflict(pairs, sum(17 - e[1] for e in labels),
                        len(labels), sum(e[2] for e in labels))


def admissible(chosen, e):
    other = [f for f in chosen if ROOTS[f].isdisjoint(ROOTS[e])]
    return all(independent(tuple(sorted(sub + (e,))))
               for k in range(min(4, len(other)) + 1)
               for sub in combinations(other, k))


def covers(chosen, candidates, used):
    if used == ALL:
        yield chosen
        return
    available = Counter(r for e in candidates for r in REQUESTS[e] - used)
    request = min(ALL - used, key=lambda r: (available[r], r))
    for e in sorted(candidates):
        if request not in REQUESTS[e]:
            continue
        candidates = candidates - {e}  # earlier candidates for this request excluded
        new = chosen + (e,)
        total = Counter(r for f in new for r in REQUESTS[f])
        if any(all(total[r] > 1 for r in REQUESTS[f]) for f in new):
            continue
        # If one request of f is repeated the other must stay private.
        private = {r for f in new for r in REQUESTS[f]
                   if total[r] == 1 and any(total[t] > 1 for t in REQUESTS[f])}
        done = used | REQUESTS[e]
        options = {f for f in candidates if REQUESTS[f] - done
                   and REQUESTS[f].isdisjoint(private) and admissible(new, f)}
        yield from covers(new, options, done)


def lengths(labels, e, f, possible):
    """Allowed lengths after going from the far end of e to the far end of f."""
    fixed = ROOTS[e] | ROOTS[f]
    joined = tuple(sorted(ROOTS[e] ^ ROOTS[f]))
    other = [g for g in labels if fixed.isdisjoint(ROOTS[g])]
    for k in range(min(3, len(other)) + 1):
        for sub in combinations(other, k):
            if len(set().union(*(ROOTS[g] for g in sub))) != 2 * k:
                continue
            pairs = [joined] + [tuple(sorted(ROOTS[g])) for g in sub]
            base = sum(17 - g[1] for g in sub)
            short = sum(g[2] for g in sub)
            possible = {t for t in possible if not conflict(pairs, t + base, k, short)}
            if not possible:
                return set()
    return possible


def joined_test(labels):
    for e, f in combinations(labels, 2):
        if len(ROOTS[e] & ROOTS[f]) != 1:
            continue
        m = 34 - e[1] - f[1]
        possible = set(range(m - 2, 0, -2)) | set(range(1, m - 11))
        if not lengths(labels, e, f, possible):
            return False
    return True


def main():
    census = Counter()
    survivors = []
    for labels in covers((), {e for e in LABELS if admissible((), e)}, set()):
        census[len(labels)] += 1
        if joined_test(labels):
            survivors.append(sorted(labels))
    print("independent tests", sorted(census.items()))
    require(census == {10: 17, 11: 70, 12: 85}, census)
    expected = [(i, 1, 0) for i in range(10)]
    require(survivors == [expected], survivors)
    print("after joins", survivors[0])
    for i in range(10):
        allowed = lengths(expected, expected[i-1], expected[i], set(range(1, 33)))
        stems = {h for h in range(1, 16)
                 if all(32 + j - 2*h in allowed for j in range(3))}
        print("root", i, "possible common stems", sorted(stems))
        require(stems and min(stems) >= 6, stems)


if __name__ == "__main__":
    main()
