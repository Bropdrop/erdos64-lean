"""Bitset certificates for arcs with one protected position and a detour start.

Run directly with Python 3. The proof and coverage of the cases are in README.md.
"""
from functools import cache

WIDTHS = (1, 3)


def require(test, case):
    if not test:
        raise ValueError(case)


def minimal(masks):
    kept = []
    for x in sorted(set(masks), key=int.bit_count):
        if not any(x & y == y for y in kept):
            kept.append(x)
    return kept


def prune(states):
    # Incomplete pruning is safe. Compare only within equal low-bit buckets.
    buckets = {}
    for x, y, a in states:
        buckets.setdefault((x & -x, y & -y, a), []).append((x, y))
    for (_, _, a), pairs in buckets.items():
        kept = []
        for x, y in sorted(pairs, key=lambda p: p[0].bit_count() + p[1].bit_count()):
            if not any(x & u == u and y & v == v for u, v in kept):
                kept.append((x, y))
                yield x, y, a


def transitions(states, n, mode):
    """Mode 0 unrestricted, -1 mark the two special events.

    In mode -1 the caller keeps a separate layer once a marked event
    occurs. Mode k > 0 tests the k,k+1 adjacent long options with
    both marked events absent.
    """
    for x, y, a in states:
        for b in WIDTHS:
            for d in range(1, (10-a-b)//2+1):
                e = 10-a-b-d
                event = e >= 6 or (n > 1 and a == 3)
                if mode > 0 and (event or (n in (mode, mode+1) and e < 5)):
                    continue
                for p, q in ((x, y), (y, x)):
                    yield (p | q << a) << d, (q | p << a) << e, b, mode == -1 and event


def extend(states, n, mode=0):
    return set(prune({(x, y, a) for x, y, a, _ in transitions(states, n, mode)}))


def endings(states):
    """Both possible closures at the far end, with the shared width retained."""
    return {(p | q << a, q | p << a, a)
            for x, y, a in states for p, q in ((x, y), (y, x))}


def closed(states):
    return minimal(x for x, _, _ in endings(states))


@cache
def sums(a, b):
    out = 0
    while a:
        out |= b << ((a & -a).bit_length()-1)
        a &= a-1
    return out


@cache
def targets(m):
    budget = (m+1)//2-2
    return sum(1 << k for k in range(8, 8*m+1, 8)
               if (1 << (k-1).bit_length()) - k <= 8*budget)


def misses(m, left, right, fixed):
    for x in left:
        for y in right:
            z = sums(x, y)
            for h in fixed:
                if (x.bit_length() ^ y.bit_length() ^ h) & 1:
                    continue  # skip odd total lengths
                if not z << h & targets(m):
                    yield x, y, h


def test_pair(m, left, right, failures):
    """Retain the correlation of the two choices at a prescribed join."""
    count = 0
    for x, y, h in failures:
        for a, b, i in left:
            if a & x != x:
                continue
            for d, e, j in right:
                if d & y != y or sums(a, d) << h & targets(m):
                    continue
                # h is the smaller of the two fixed contributions.
                for p in range(1, 6):
                    for width, cost in ((1, 0), (1, 1), (3, 3)):
                        k = 2*p + 20-i-j-2*width+2*cost-h
                        if k >= h >= p+2+cost:
                            count += 1
                            require(sums(b, e) << k & targets(m), (m, i, j, width, cost, p, h, k))
    return count


def initial():
    return {(1, 0, w) for w in WIDTHS}


def general():
    """All spacings and all orders 9 to 34."""
    states = initial()
    rows, pairs = [], []
    for n in range(33):
        if n:
            states = extend(states, n)
        ends = endings(states)
        rows.append(minimal(x for x, _, _ in ends))
        if n <= 13:
            pairs.append(list(prune(ends)))
        for x in rows[n]:
            require(x and all(i % 2 == (x.bit_length()-1) % 2
                              for i in range(x.bit_length()) if x >> i & 1), (n, x))
        if n == 8:
            for x in rows[n]:
                for r in range((x.bit_length()-1) % 2, 8, 2):
                    values = [i for i in range(r, x.bit_length(), 8) if x >> i & 1]
                    require(values and min(values) <= 39 and max(values) >= 22, (r, x))
            print("eight-position residue bounds verified")
        for occupied in (2, 3):
            m = n + occupied
            if not 9 <= m <= 34:
                continue
            count = 0
            for j in range(n//2+1):
                a, b = rows[j], rows[n-j]
                if occupied == 2:
                    bad = {h for _, _, h in misses(m, a, b, range(2, 13))}
                    allowed = {12} if m == 15 else ({8} if m == 16 and j % 2 else set())
                    if j == 0 and m == 15:
                        allowed.add(10)
                    require(bad <= allowed, (m, j, bad))
                else:
                    bad = list(misses(m, a, b, range(3, 15)))
                    if bad:
                        require(n <= 13, (m, j, bad))
                        count += test_pair(m, pairs[j], pairs[n-j], bad)
            print("order", m, "occupied", occupied, "spacings", n//2+1,
                  "second-choice tests", count, flush=True)


def extra():
    """At orders 15 and 16 refine by events in a free segment."""
    plain, marked = initial(), set()
    rows = [(closed(plain), [])]
    for n in range(1, 14):
        next_plain, next_marked = set(), set()
        for x, y, a, event in transitions(plain, n, -1):
            (next_marked if event else next_plain).add((x, y, a))
        next_marked.update(extend(marked, n))
        plain, marked = set(prune(next_plain)), set(prune(next_marked))
        rows.append((closed(plain), closed(marked)))
    for m, h in ((15, 12), (16, 8)):
        n = m-2
        for j in range(1, n//2+1):
            for f, g in ((1, 0), (0, 1), (1, 1)):
                require(not list(misses(m, rows[j][f], rows[n-j][g], (h,))), (m, h, j, f, g))
        print("order", m, "free arc at least six or internal width three verified")
    count = 0
    for k in range(1, 13):
        states = initial()
        for n in range(1, 14):
            states = extend(states, n, k)
            if n > k and n % 2:
                count += 1
                require(not list(misses(16, closed(states), rows[14-n][0], (8,))), (n, k))
    print("order 16 adjacent long choices verified for", count, "placements")


if __name__ == "__main__":
    extra()
    general()
