"""Finite path profiles for a clean unbalanced wide-contact ring."""
from itertools import product


def require(ok, data):
    if not ok:
        raise ValueError(data)


def mask(*values):
    return sum(1 << value for value in set(values))


FORBIDDEN = mask(*range(11), 16, 32, 64, 128, 256, 512)
EVEN = mask(*range(0, 513, 2))


def missing(bits, limit):
    # Test only exterior lengths giving even total.
    require(0 < bits < 1 << 513, bits)
    odd = not bits & EVEN
    require(odd or not bits & (EVEN << 1), bits)
    return [k for k in range(1, limit + 1) if k % 2 == odd and not (bits << k) & FORBIDDEN]


def local(q, a, b, word, left, right):
    """q complete faces, optional endpoint faces, two optional excursions."""
    size = q + a + b
    graph = [[] for _ in range(6*size + 4)]

    def add(x, y, w=1):
        graph[x].append((y, w))
        graph[y].append((x, w))

    for i in range(size+1):
        x = 6*i
        for j in range(3):
            add(x+j, x+j+1)
        if i == size:
            break
        h = 3*word[i]
        add(x+h, x+4)
        add(x+4, x+5)
        add(x+5, x+6+h)
        add(x+3-h, x+9-h)
    if left:
        add(0, 3, 4*left+3)
    if right:
        add(6*size, 6*size+3, 4*right+3)
    first = (4, 5) if a else (1, 2)
    last = (6*size-2, 6*size-1) if b else (6*size+1, 6*size+2)
    return graph, first, last


def costs(graph, x, y):
    def visit(u, used):
        if u == y:
            return 1
        result = 0
        for v, d in graph[u]:
            if not (used >> v) & 1:
                result |= visit(v, used | 1 << v) << d
        return result

    return visit(x, 1 << x)


def near():
    cases = exceptions = 0
    for q in range(6):
        for a, b in ((0, 0), (1, 0), (1, 1)):  # reflect to place a singleton first
            size = q+a+b
            if size == 0 or size > 6:
                continue
            for word in product((0, 1), repeat=size):
                _, A, B = local(q, a, b, word, 0, 0)
                misses = []
                for x, y in product(A, B):
                    total = 0
                    for i in range(7-size):
                        for j in range(7-size-i):
                            g, _, _ = local(q, a, b, word, i, j)
                            total |= costs(g, x, y)
                    for k in missing(total, 9 if q == 0 else 8):
                        misses.append((x, y, k))
                require(len(misses) <= 1, (q, a, b, word, misses))
                for x, y, k in misses:
                    require(q == 0 and k in (7, 8), (word, x, y, k))
                    exceptions += 1
                cases += 1
    print("near cases", cases, "single-endpoint exceptions", exceptions)


def minimal(rows):
    """Discard supersets only for the same stage and same boundary data."""
    kept = []
    for row in sorted(set(rows), key=lambda r: sum(x.bit_count() for x in r)):
        if not any(all(x & y == y for x, y in zip(row, old)) for old in kept):
            kept.append(row)
    return kept


def port(i, detour):
    # 0,1 are the two ends on a rung. 2..5 specify the side of
    # a long gap and distance one or two to its inward rail end.
    if i < 2:
        return mask(1+i), mask(2-i)
    d = 1 + (i & 1)
    x, y = mask(d), mask(d+3)
    if detour:
        x |= mask(10-d)
        y |= mask(7-d)
    return (x, y) if i < 4 else (y, x)


def plus(X, Y):
    result = 0
    while Y:
        b = Y & -Y
        result |= X << (b.bit_length()-1)
        Y -= b
    return result


def far():
    tests = 0
    for i in range(6):
        # First pair excludes any detour. The second permits one at start.
        rows = [port(i, False) + port(i, True)]
        for q in range(1, 41):
            run = [(x << d, y << (4-d), u << d, v << (4-d))
                   for x, y, u, v in rows for d in (1, 3)]
            if q >= 5:
                for j in range(6):
                    if q == 5 and min(i, j) < 2:
                        # At q=5 and no singleton or just one, use near
                        # enumeration with up to six faces instead.
                        continue
                    r, s = port(j, False)
                    R, S = port(j, True)
                    for x, y, u, v in run:
                        bits = plus(x, r) | plus(y, s)
                        if min(i, j) >= 2:  # both singleton, allow one detour
                            bits |= plus(x, R) | plus(y, S) | plus(u, r) | plus(v, s)
                        require(not missing(bits, 8), (i, j, q, bits))
                        tests += 1
            rows = minimal((x | y << 3, y | x << 3, u | v << 3, v | u << 3)
                           for x, y, u, v in run)
    print("far masks checked", tests)


def strip():
    # Ten faces with fixed boundary sides, including both boundary rungs.
    for word in product((1, 3), repeat=10):
        x, y = 1, 1 << 3
        for d in word:
            x, y = x << d, y << (4-d)
            x, y = x | y << 3, y | x << 3
        require(x & mask(*range(24, 48, 2)) == mask(*range(24, 48, 2)), (word, x))
        require(y & mask(*range(25, 48, 2)) == mask(*range(25, 48, 2)), (word, y))
    print("ten-face strips checked", 2**10)


def odd_returns():
    # The first face has its longer gap on top. Remember both starts.
    rows = [(1 << 3, 0, 0, 1 << 1)]
    count = 0
    for m in range(2, 72):
        rows = minimal(((x | y << 3) << d, (y | x << 3) << (4-d),
                        (u | v << 3) << d, (v | u << 3) << (4-d))
                       for x, y, u, v in rows for d in (1, 3))
        if m >= 7 and m % 2:
            want = mask(*range(2*m+4, 5*m-2, 2))
            for x, y, u, v in rows:
                singleton = (x | y << 3) >> 1
                rung = (y | u) << 2
                require(singleton & want == want and rung & want == want, (m, x, y, u, v))
                count += 1
    print("odd return masks checked", count)


def pairs():
    # Sum of two odd orders. The larger ring takes its maximum return
    # when extra exterior detours are used, the smaller gives up loss.
    exceptions = {(18, 24): (3, 4), (20, 20): (2, 2), (20, 24): (2, 6),
                  (22, 16): (1, 0), (22, 20): (1, 4), (24, 12): (1, 6)}
    tests = 0
    for s in range(14, 80, 2):
        for extra in (0, 8, 12, 16, 20, 24):
            lo, hi = 2*s+8+extra, 5*s-6+extra
            hit = any(lo <= 1 << k <= hi for k in range(2, 10))
            require(hit == ((s, extra) not in exceptions), (s, extra))
            if not hit:
                count, loss = exceptions[s, extra]
                require(hi + 8*count - loss == 128, (s, extra))
            tests += 1
    print("small pairs checked", tests, "extra detour cases", len(exceptions))


if __name__ == "__main__":
    near()
    far()
    strip()
    odd_returns()
    pairs()
