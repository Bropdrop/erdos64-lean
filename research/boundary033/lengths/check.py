"""One-arc arithmetic for a balanced lift with fixed positions and detours."""
from collections import defaultdict
from functools import lru_cache


def require(ok, witness):
    if not ok:
        raise ValueError(witness)


def least_pairs(pairs):
    kept = []
    for x, y in sorted(pairs, key=lambda p: p[0].bit_count() + p[1].bit_count()):
        if not any((x & u == u and y & v == v) or (x & v == v and y & u == u)
                   for u, v in kept):
            kept.append((x, y))
    return kept


def closed_masks(row, b):
    masks = set()
    for x, y in row:
        masks.update((x | y << b, y | x << b))
    kept = []
    for z in sorted(masks, key=int.bit_count):
        if not any(z & w == w for w in kept):
            kept.append(z)
    return tuple(kept)


def segments(n):
    # Key = first width, next width, unit count (including both).
    # At size zero the first and next width denote the same join.
    states = {(a, a, int(a == 1)): [(1, 0)] for a in (1, 3)}
    table = []
    for size in range(n + 1):
        table.append({key: closed_masks(row, key[1]) for key, row in states.items()})
        if size == n:
            break
        new = defaultdict(set)
        for (a, b, k), row in states.items():
            for c in (1, 3):
                out = new[a, c, k + int(c == 1)]
                total = 10 - b - c
                for x, y in row:
                    p, q = x | y << b, y | x << b
                    for d in range(1, total):
                        if total == 4 and d == 2:
                            continue
                        u, v = p << d, q << (total - d)
                        out.add((u, v) if u < v else (v, u))
        states = {key: least_pairs(row) for key, row in new.items()}
    return table


def add(x, y):
    if x.bit_count() > y.bit_count():
        x, y = y, x
    result = 0
    while x:
        i = x & -x
        result |= y << (i.bit_length() - 1)
        x -= i
    return result


@lru_cache(maxsize=4096)
def combinations(left, right):
    return {add(x, y) for x in left for y in right}


def masks(table, s, k, fixed):
    # The two segments exclude the fixed positions. Their endpoints
    # include the incident joins. With three fixed positions, w counts
    # the internal join of the prescribed pair, otherwise w = 0.
    bound = {}
    for t in range((s - fixed) // 2 + 1):
        other = table[s - fixed - t]
        for (a, b, j), left in table[t].items():
            for c in (1, 3):
                for d in (1, 3):
                    for w in ((1, 3) if fixed == 3 else (0,)):
                        right = other.get((c, d, k - j - int(w == 1)))
                        if right:
                            cap = 9 * fixed - a - b - c - d - w
                            for z in combinations(left, right):
                                bound[z] = max(bound.get(z, 0), cap)
    return bound


# Powers through 512 suffice as *targets*. A larger available length
# not tested cannot invalidate a witness to one of these powers.
DYADIC = sum(1 << (1 << k) for k in range(2, 10))


def finite(table, s, k, m, fixed, extra):
    paired = 0
    for t in range(4, 8 * (m - 2) + 5, 4):
        paired |= DYADIC >> t
    direct = DYADIC | (DYADIC >> 8)
    tested = 0
    for z, bound in masks(table, s, k, fixed).items():
        parity = (z.bit_length() - 1) % 2
        start = fixed + (fixed + parity) % 2
        for h in range(start, bound + extra + 1, 2):
            v = z << h
            require((v & direct) or (v & (v >> 4) & paired),
                    (s, k, m, fixed, h, bin(v)))
            tested += 1
    require(tested, (s, k, m, fixed, extra))
    return tested


def ten_block(s, k, m, fixed, extra):
    if s < 20 + fixed:
        return False
    for h in range(extra + 1):
        lo = 2 * s + 2 * k + 4 * fixed + 5 + h
        lo -= lo % 2
        hi = 5 * s - 7 - 4 * fixed + h + 8 * (m - 2)
        if not any(lo <= 1 << t <= hi for t in range(2, 10)):
            return False
    return True


def cases(fixed, extra, twice):
    start = 10 if fixed == 3 else 9
    for s in range(start, 80):
        for k in range(9, s + 1):
            m = max(9, (k + 1) // 2 if twice else (2 * k + 2) // 3)
            if not ten_block(s, k, m, fixed, extra):
                yield s, k, m


def main():
    strategies = [(2, 0, True), (2, 8, False), (3, 0, False)]
    tasks = [list(cases(*strategy)) for strategy in strategies]
    n = max(s - fixed for (fixed, _, _), rows in zip(strategies, tasks) for s, _, _ in rows)
    table = segments(n)
    print("maximum segment length", n, "closed masks", sum(sum(map(len, d.values())) for d in table))
    for (fixed, extra, twice), rows in zip(strategies, tasks):
        count = sum(finite(table, s, k, m, fixed, extra) for s, k, m in rows)
        print("fixed", fixed, "extra", extra, "ratio", "2" if twice else "3/2",
              "finite pairs", len(rows), "translations", count)


if __name__ == "__main__":
    main()
