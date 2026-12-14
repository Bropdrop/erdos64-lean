"""Exhaust short balanced circuits and possible contacts of one extra face."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product


def require(ok, context):
    if not ok:
        raise ValueError(context)


@lru_cache(None)
def gaps(size):
    # Positive cyclic gaps, summing to five slots. For two incidences
    # orient the face so the first gap is shorter.
    return tuple(d for d in product(range(1, 5), repeat=size)
                 if sum(d) == 5 and (size > 2 or d[0] < d[1]))


def edges_of(n, chords):
    return [(i, (i+1) % n) for i in range(n)] + [(0, 2), (1, 3)][:chords]


def face_arcs(edges, signs, data):
    # Vertices 2j and 2j+1 are the endpoints of the j-th shared edge.
    for i, distances in enumerate(data):
        starts = [2*j + (signs[j] if v == i else 0)
                  for j, (u, v) in enumerate(edges) if i in (u, v)]
        for pos, step in enumerate(distances):
            yield (i, pos), starts[pos] ^ 1, starts[(pos+1) % len(starts)], step


def add(g, x, y, length):
    require(x != y and all(w != y for w, _ in g[x]), (x, y))
    g[x].append((y, length))
    g[y].append((x, length))


def core(size, arcs, expose=()):
    # Expose only the extra slots that will be used by the new face.
    g = [[] for _ in range(2*(size + len(expose)))]
    for j in range(size + len(expose)):
        add(g, 2*j, 2*j+1, 1)
    extra = {key[:2]: (2*(size+j), key[2]) for j, key in enumerate(expose)}
    require(len(extra) == len(expose), "repeated face")
    for tag, x, y, step in arcs:
        if tag not in extra:
            add(g, x, y, 2*step-1)
        else:
            z, r = extra[tag]
            add(g, x, z, 2*r-1)
            add(g, z+1, y, 2*(step-r)-1)
    return g


def direct(size, arcs):
    # Return None at a dyadic cycle. Otherwise record all slots on
    # some cycle of length 24. Each arc is traversed in full or omitted.
    g = core(size, arcs)
    tags = {(min(x, y), max(x, y)): tag for tag, x, y, k in arcs if k > 1}
    through = {tag: set() for tag in tags.values()}
    shortest = 33
    tens = 0

    def visit(path, total):
        nonlocal shortest, tens
        for y, length in g[path[-1]]:
            cost = total + length
            if cost > 32:
                continue
            if y == path[0] and len(path) >= 3 and path[1] < path[-1]:
                if cost in (4, 8, 16, 32):
                    return True
                shortest = min(shortest, cost)
                if cost == 10:
                    tens += 1
                if cost in (12, 22, 24):
                    for a, b in zip(path, path[1:] + path[:1]):
                        if (key := (min(a, b), max(a, b))) in tags:
                            through[tags[key]].add(cost)
            elif y > path[0] and y not in path and visit(path + [y], cost):
                return True
        return False

    if any(visit([x], 0) for x in range(len(g))):
        return None
    return through, shortest, tens


def closes(g, x, y, cost, seen):
    # Would adding one arc close a simple dyadic cycle?
    for z, d in g[x]:
        length = cost + d
        if z == y:
            if length in (4, 8, 16, 32):
                return True
        elif length < 32 and not (seen >> z & 1):
            if closes(g, z, y, length, seen | (1 << z)):
                return True
    return False


@lru_cache(None)
def placements(size):
    # Cyclic orders up to reversal and all twists of a new face.
    result = []
    for rest in permutations(range(1, size)):
        if size > 2 and rest[0] > rest[-1]:
            continue
        order = (0,) + rest
        for twists in product(range(2), repeat=size):
            starts = [2*j + twists[j] for j in order]
            for d in gaps(size):
                new_arcs = tuple((starts[i] ^ 1, starts[(i+1) % size], 2*step-1)
                                 for i, step in enumerate(d))
                result.append(new_arcs)
    return tuple(result)


def possible(edges, arcs, group):
    # A group means all the contacts of one face with the circuit.
    g = core(len(edges), arcs, group)
    offset = 2*len(edges)
    for joins in placements(len(group)):
        for j, (a, b, cost) in enumerate(joins):
            x, y = offset + a, offset + b
            if closes(g, x, y, cost, 1 << x):
                break
            add(g, x, y, cost)
        else:
            return True
        for a, b, cost in reversed(joins[:j]):
            g[offset+a].pop()
            g[offset+b].pop()
    return False


def survivor(n, edges, arcs, usable):
    slots = tuple((*tag, r) for tag, _, _, step in arcs for r in range(1, step))

    @lru_cache(None)
    def eligible(group):
        return possible(edges, arcs, group)

    @lru_cache(None)
    def fill(remaining, omissions):
        chosen = next((s for s in remaining if s[:2] in usable), None)
        if chosen is None:
            return True
        i = chosen[0]
        choices = [s for s in remaining if s[0] != i]
        for count in range(1, n):
            for other in combinations(choices, count):
                if len({s[0] for s in other}) < count:
                    continue
                group = tuple(sorted((chosen,) + other))
                if eligible(group) and fill(tuple(s for s in remaining if s not in group),
                                             omissions):
                    return True
        if omissions[i]:
            budget = list(omissions)
            budget[i] -= 1
            if fill(tuple(s for s in remaining if s != chosen), tuple(budget)):
                return True
        return False

    return lambda mindeg: fill(slots, (5-mindeg,)*n)


def solve(n, chords):
    edges = edges_of(n, chords)
    gap_data = [gaps(sum(i in e for e in edges)) for i in range(n)]
    counts = Counter()
    girths = Counter()
    ten_counts = Counter()
    exceptional_girths = Counter()
    for signs in product(range(2), repeat=len(edges)):
        if sum(signs[:n]) % 2:
            continue
        for data in product(*gap_data):
            counts['total'] += 1
            arcs = list(face_arcs(edges, signs, data))
            answer = direct(len(edges), arcs)
            if answer is None:
                continue
            through, shortest, tens = answer
            ten_counts[tens] += 1
            if tens == 4:
                exceptional_girths[shortest] += 1
            usable = {tag for tag, lengths in through.items() if 24 in lengths}
            counts['core'] += 1
            can = survivor(n, edges, arcs, usable)
            for degree in range(3, 6):
                if not can(degree):
                    break
                counts[degree] += 1
                require(tens == 5, (n, chords, data, signs, tens))
                if (n, chords, degree) == (4, 1, 3):
                    b, p, q = signs[0], data[0][1], data[2][1]
                    require(signs == (b, b, b, b, 1), signs)
                    require(data == ((1, p, 4-p), (2, 3), (1, q, 4-q), (2, 3)), data)
                    require(shortest == (7, 9, 10)[(p == 2) + (q == 2)], (data, shortest))
                    girths[shortest] += 1
                    free = through.keys() - usable
                    require(free == {(1, 0), (3, 0)}, free)
                    require(all({12, 22} <= through[k] for k in free), through)
    if (n, chords) == (4, 0):
        require(ten_counts == {5: 8}, ten_counts)
    if (n, chords) == (4, 1):
        require(ten_counts == {4: 3, 5: 44}, ten_counts)
        require(exceptional_girths == {3: 2, 5: 1}, exceptional_girths)
        print("Four-ten-cycle diamond girths", sorted(exceptional_girths.items()), flush=True)
        require(girths == {7: 8, 9: 8, 10: 2}, girths)
        print("Diamond girths", sorted(girths.items()), flush=True)
    result = tuple(counts[key] for key in ('total', 'core', 3, 4, 5))
    print(n, chords, *result, flush=True)
    return result


def main():
    print("order chords total direct-survivors min3 min4 min5", flush=True)
    require(solve(4, 1) == (2304, 47, 18, 0, 0), "diamond")
    require(solve(4, 0) == (128, 8, 8, 0, 0), "square")
    require(solve(5, 1) == (9216, 0, 0, 0, 0), "pentagon")
    require(solve(4, 2) == (41472, 0, 0, 0, 0), "tetrahedron")


if __name__ == '__main__':
    main()
