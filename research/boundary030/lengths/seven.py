"""Verify the complete path table, then test orders seven and eight."""
from functools import cache
from itertools import permutations
from pathlib import Path
import re


def require(test, data):
    if not test:
        raise ValueError(data)


def path_table():
    source = Path(__file__).with_name("check.cpp").read_text()
    chunk = source.split("const vector<Arc> paths[] = {")[1].split("};")[0]
    table = []
    for row in chunk.strip().splitlines():
        parts = re.findall(r"\{(\d+),(\d+),(\d+),(\d+)\}", row)
        require(parts and row.strip() == "{" + ", ".join("{" + ",".join(p) + "}"
                                                          for p in parts) + "},", row)
        table.append(tuple(tuple(map(int, p)) for p in parts))
    require(len(table) == 13, table)
    return tuple(table)


def options(rails, marks, i, j):
    g = [[] for _ in range(16)]
    for rail in rails:
        for x, y in zip(rail, rail[1:]):
            if (x, y) not in (marks[i], marks[j]):
                g[x].append(y)
                g[y].append(x)

    def search(path, x):
        u = path[-1]
        if u in marks[j]:
            mask = sum(1 << k for k, (a, b) in enumerate(marks) if a in path and b in path)
            yield x, marks[j].index(u), len(path)-1, mask
            return
        for v in g[u]:
            if v not in marks[i] and v not in path:
                yield from search(path + [v], x)

    for a, u in enumerate(marks[i]):
        yield from search([u], a)


def key(row):
    # Label the ends by a shortest path and forget the names of spare marks.
    u, v, _, _ = min(row, key=lambda arc: arc[2])
    data = sorted((x ^ u, y ^ v, w, mask) for x, y, w, mask in row)
    labels = [e[:3] for e in data]
    require(len(set(labels)) == len(labels), data)
    profiles = [tuple(e[3] >> k & 1 for e in data) for k in range(7)]
    return tuple(labels), tuple(sorted(p for p in profiles if any(p)))


def verify(table):
    graphs = [
        [tuple(range(10)) + (0,)],
        [(0,2,3,1), (1,4,5,6,7,8,9,0), (1,10,11,12,13,14,15,0)],
    ]
    types = set()
    count = 0
    for rails in graphs:
        marks = [p[t:t+2] for p in rails for t in range(1, len(p)-1, 2)]
        for i, j in permutations(range(len(marks)), 2):
            row = list(options(rails, marks, i, j))
            labels, profiles = key(row)
            require(len(profiles) == len(marks)-2, row)
            types.add((labels, profiles))
            count += 1
    require(types == set(map(key, table)), types)
    print("ordered pairs", count, "types", len(types))

    specials = []
    for index, row in enumerate(table):
        for k in range(7):
            low = min(w for x, y, w, mask in row if not (mask >> k & 1))
            require(low <= 7, (index, k, low))
            if low == 7:
                specials.append(row)
    require({tuple(sorted(e[2] for e in row)) for row in specials} == {(4,7,8,11)}, specials)
    require(max(min(e[2] for e in row) for row in table) <= 6, table)
    return tuple(specials)


def extend(states, table):
    new = set()
    for p, q in states:
        for a, b in [(p | q << 1, q | p << 1), (q | p << 1, p | q << 1)]:
            for row in table:
                ends = [0, 0]
                for x, y, w, _ in row:
                    ends[y] |= (a, b)[x] << w
                new.add(tuple(sorted(ends)))
    # Use componentwise inclusion, allowing interchange at the next join.
    kept = []
    for a, b in sorted(new, key=lambda pair: sum(map(int.bit_count, pair))):
        if not any((a & p == p and b & q == q) or (b & p == p and a & q == q)
                   for p, q in kept):
            kept.append((a, b))
    return kept


def close(states, table, costs):
    direct = sum(1 << i for i in (2,4,6,8,10,16,32,64))
    via_mark = sum(1 << i for i in (24,48,56))
    for p, q in states:
        for a, b in [(p | q << 1, q | p << 1), (q | p << 1, p | q << 1)]:
            for s in costs:
                for twist in (0,1):
                    for row in table:
                        masks = [((a, b)[x] << (s + w + (y ^ twist)), t) for x, y, w, t in row]
                        if masks[0][0].bit_length() % 2 == 0:  # odd total
                            continue
                        if any(z & direct for z, t in masks):
                            continue
                        needed = available = 0
                        for z, t in masks:
                            needed |= t
                            if z & via_mark:
                                available |= t
                        require(needed == available, (a,b,s,twist,row))


def endings(states):
    kept = []
    candidates = [(p | q << 1, q | p << 1) for p, q in states]
    for a, b in sorted(candidates, key=lambda pair: sum(map(int.bit_count, pair))):
        if not any((a & p == p and b & q == q) or (b & p == p and a & q == q)
                   for p, q in kept):
            kept.append((a, b))
    return kept




@cache
def sums(a, b):
    z = 0
    while a:
        z |= b << ((a & -a).bit_length() - 1)
        a &= a-1
    return z


@cache
def tests(z):
    # Bit h records a successful translation by h, with h = s + length at u.
    # Negative bit offsets are omitted for small target values.
    return tuple(sum(1 << h for h in range(2,20)
                     if any(k >= h and z >> (k-h) & 1 for k in targets))
                 for targets in [(2,4,6,8,10,16,32,64), (24,48,56)])


def arbitrary(left, right, table):
    count = 0
    for p, q in left:
        for a, b in [(p,q), (q,p)]:
            for r, t in right:
                for c, d in [(r,t), (t,r)]:
                    z = ((sums(a,c), sums(a,d)), (sums(b,c), sums(b,d)))
                    flags = [[tests(x) for x in v] for v in z]
                    for i, row in enumerate(table):
                        if i == 1:
                            continue  # ordinary separated marks
                        x0, y0, w0, _ = row[0]
                        even = (z[x0][y0].bit_length()-1 + w0) % 2 == 0
                        check = 0b1010100 if even else 0b0101010
                        for x, y, w, mask in row:
                            check &= ~(flags[x][y][0] >> w)
                            if not check:
                                break
                        while check:
                            s = (check & -check).bit_length()-1
                            check &= check-1
                            choices = 0
                            for x, y, w, mask in row:
                                if flags[x][y][1] >> (s+w) & 1:
                                    choices |= mask
                            require(choices.bit_count() >= 3, (a,b,c,d,i,s))
                    count += 1
    return count


def main():
    table = path_table()
    specials = verify(table)
    states = [(1,0)]
    ends = [endings(states)]
    for _ in range(6):
        states = extend(states, table)
        ends.append(endings(states))
    print("closed states", list(map(len, ends)), flush=True)
    for n in (5,6):
        counts = [arbitrary(ends[j], ends[n-j], table) for j in range(n//2+1)]
        print("order", n+2, "oriented pairs", counts, flush=True)
        counts = []
        for special in range(1,n+1):
            states = [(1,0)]
            for i in range(1,n+1):
                states = extend(states, specials if i == special else table)
            close(states, table, [7])
            counts.append(len(states))
        print("cost seven, order", n+2, "states", counts, flush=True)


if __name__ == "__main__":
    main()
