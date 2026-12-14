"""Two 17-link shapes. Check path spectra, segment costs and simultaneous coverage."""

from functools import cache
from itertools import combinations


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def graph(b):
    """The central pentagons are 0..4. Attach the leaves at 0 and b."""
    adj = [set() for _ in range(92)]

    def link(x, y):
        require(x != y and y not in adj[x], ("duplicate edge", x, y))
        adj[x].add(y)
        adj[y].add(x)

    for i in range(15):
        for j in range(5):
            link(5*i + j, 5*i + (j+1) % 5)
    z = 75
    for cycle in [(0, 1, 2, 3, 4), (0, 5, 6, 7, 8, 9), (b, 10, 11, 12, 13, 14)]:
        def contacts(i):
            if i not in (0, b):
                return (5*i, 5*i + 1)
            if len(cycle) == 5:
                return (5*i, 5*i + 3)
            return (5*i + 1, 5*i + 2)
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            link(contacts(i)[1], z)
            link(z, contacts(j)[0])
            z += 1
    require(z == 92, z)
    return adj


def lengths(adj, blocks, x, y):
    """Simple paths with an optional extra three edges on each unused long arc."""
    visited = [False]*92
    choices = set()
    for i in blocks:
        if i not in (x//5, y//5):
            for v in range(5*i+2, 5*i+5):
                visited[v] = True
            choices.add((5*i, 5*i+1))
            choices.add((5*i+1, 5*i))
    ans = set()

    def walk(u, d, k):
        if u == y:
            ans.update(range(d, d + 3*k + 1, 3))
            return
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                walk(v, d + 1, k + ((u, v) in choices))
        visited[u] = False
    walk(x, 0, 0)
    return tuple(sorted(ans))


@cache
def complements(t, f):
    """Bit d records whether the indicated connector can close with length d."""
    mask = 0
    for x in range(t-f):
        lo = 3*t - 1 + f + 3*x
        for k in range(2, 11):
            upper = (1 << k) - lo
            if upper >= 0:
                mask |= (((1 << (f+1))-1) << upper) >> f
    return mask


@cache
def all_large(spec, f):
    """Two residue envelopes for all t >= 45+f. See the doubling argument."""
    shifted = {d + f + y for d in spec for y in range(f+1)}
    low, high = {}, {}
    for r in (0, 2):
        vals = [w for w in shifted if w % 3 == r]
        require(vals and max(vals) - min(vals) <= 132, ("span", spec, f))
        low[r], high[r] = min(vals), max(vals)
    return min(high[0] - 2*low[2], high[2] - 2*low[0]) >= 3*f - 4


def restored_cost(spec, t, f):
    """Restore shortest deleted intervals up to the first crossing of a power."""
    basic = t + 3*f
    if f < 3:
        return basic
    low = 3*t - 1 + f + min(spec)
    high = 6*t - 4 - f + max(spec)
    power = 1 << (low - 1).bit_length()
    steps = min(power - high, (power - 3*t + 1 - 2*f - max(spec) + 6)//7)
    if not 1 <= steps <= f - 2:
        return basic
    # Use only the contiguous part ending at the largest inside length,
    # after adding at least r remaining far turns.
    r = f - steps
    z = max(spec)
    for d in reversed(spec):
        if d < z - r - 1:
            break
        z = d
    jump = (r + max(spec) - z + 6)//3
    return max(basic, t + 3*(steps - 1) + (f - steps + 1)*jump)


@cache
def distances(spec, same):
    """Lower bounds on repeated blocks and original links, capped at 30 and 291."""
    bits = sum(1 << d for d in spec)
    score, budget = 30, 291
    short = set()
    for f in range(73):
        if f < score and not all_large(spec, f):
            score = f
        for t in range(max(f+1, 3 if same else 1), max(45+f, 291-3*f)):
            if bits & complements(t, f):
                continue
            if same and f == 0:
                short.add(t)
            else:
                score = min(score, f)
                budget = min(budget, restored_cost(spec, t, f))
    if same:
        require(all_large(spec, 0), ("long near loop", spec))
    return score, budget, short


def ports(i):
    return (5*i+2, 5*i+3, 5*i+4)


def other(x):
    a, b, c = ports(x//5)
    return (a, c) if x == b else (b,)


def cost_at(table, x, y):
    return table[min(x, y), max(x, y)]


def large_circuit(blocks, table, limit):
    """Can disjoint circuits of cost below limit cover all but at most one block?"""
    sets = set()

    def extend(start, x, used, total):
        # start is the required last arrival, x is the current departure.
        for i in blocks:
            if i == start//5:
                if i != x//5 and total + cost_at(table, x, start) < limit:
                    sets.add(used)
            elif i > start//5 and not (used >> i) & 1:
                for y in ports(i):
                    new = total + cost_at(table, x, y)
                    if new < limit:
                        for z in other(y):
                            extend(start, z, used | (1 << i), new)

    for i in blocks:
        for start in ports(i):
            for x in other(start):
                extend(start, x, 1 << i, 0)

    @cache
    def cover(rem):
        if rem.bit_count() <= 1:
            return True
        return any(cover(rem ^ mask) for mask in sets if rem & mask == mask)

    require(not cover(sum(1 << i for i in blocks)), ("covered", limit))
    return sets


# Dual weights in units of quarters. Columns are position 4 and position 3 or 5.
# Rows are indexed by pentagon, including zeros at the two occupied joints.
WEIGHTS = {
    (2, "repeat"): ([0, 0, 0, 8, 8, 35, 19, 3, 15, 31, 29, 13, 1, 17, 33],
                    [0, 0, 0, 8, 8, 35, 19, 3, 15, 31, 33, 17, 5, 21, 37]),
    (2, "link"): ([0, 0, 0, 36, 36, 296, 204, 0, 108, 272, 272, 108, 0, 204, 296],
                  [0, 0, 0, 36, 36, 308, 216, 12, 152, 284, 284, 108, 12, 216, 308]),
    (1, "repeat"): ([0, 0, 10, 30, 22, 36, 26, 10, 22, 36, 36, 22, 10, 26, 36],
                    [0, 0, 10, 32, 22, 36, 28, 12, 24, 36, 36, 24, 12, 28, 36]),
    (1, "link"): ([0, 0, 0, 276, 132, 332, 260, 188, 236, 308, 308, 236, 16, 260, 332],
                  [0, 0, 0, 288, 132, 344, 272, 200, 248, 320, 320, 248, 28, 272, 344]),
}


def charge(b, name, table):
    mid, outer = WEIGHTS[b, name]

    def w(x):
        return (mid if x % 5 == 3 else outer)[x//5]

    for (x, y), cost in table.items():
        require(w(x) + w(y) <= 4*cost, (x, y, w(x), w(y), cost))
    weights = [u + v for u, v in zip(mid, outer)]
    discount = max(0, max(weights) - (20 if name == "link" else 0))
    return (sum(weights) - discount + 3)//4


def check(b):
    adj = graph(b)
    blocks = [i for i in range(15) if i not in (0, b)]
    repeat, link, one = {}, {}, []
    for i in blocks:
        for x, y in zip(ports(i), ports(i)[1:]):
            r, l, short = distances(lengths(adj, blocks, x, y), True)
            require((r, l) == (30, 291), (x, y, r, l))
            require(short == ({5, 6} if i < 5 else {5}), (x, y, short))
            repeat[x, y], link[x, y] = r, l
    for i, j in combinations(blocks, 2):
        for x in ports(i):
            for y in ports(j):
                r, l, _ = distances(lengths(adj, blocks, x, y), False)
                require(r >= 1, (x, y))
                if r == 1:
                    one.append((x, y))
                repeat[x, y], link[x, y] = r, l
    require(one == ([(38, 63)] if b == 2 else []), one)
    print("attachment", b, "pairs", len(link), "possible single far", one)
    sets = set()
    for name, table, limit in [("repeat", repeat, 23 if b == 2 else 30), ("link", link, 244 if b == 2 else 278)]:
        cheap = large_circuit(blocks, table, limit)
        sets.update(cheap)
        total = charge(b, name, table)
        print(name, "max at least", limit, "cheaper sets", len(cheap), "sum at least", total)
    @cache
    def cover(rem):
        if rem.bit_count() <= 1:
            return True
        return any(cover(rem ^ mask) for mask in sets if rem & mask == mask)
    require(not cover(sum(1 << i for i in blocks)), ("either test", b))
    print("cheaper by either test", len(sets), "no disjoint cover leaving at most one block")


if __name__ == "__main__":
    check(2)
    check(1)
