"""Check the local induced subgraphs used in SMALL.md, without a girth bound."""
from collections import Counter
from itertools import permutations, product


def require(ok, case):
    if not ok:
        raise ValueError(case)


def orders(neighbors):
    """Cyclic lists of alternating slots, modulo rotation and reflection."""
    for positions in permutations(range(1, 5), len(neighbors) - 1):
        if positions[0] > 2:
            continue
        seq = [neighbors[0]] + ["_"] * 4
        for i, w in zip(positions, neighbors[1:]):
            seq[i] = w
        yield "".join(seq)


def edge(u, v):
    return u + v if u < v else v + u


def parity(signs, vertices):
    return sum(signs[edge(v, vertices[i-1])] for i, v in enumerate(vertices)) % 2


def assignments(pattern):
    letters = "abcde"[:len(pattern)]
    keys = sorted(v+w for v, nbr in zip(letters, pattern) for w in nbr if v < w)
    for slots in product(*(orders(nbr) for nbr in pattern)):
        faces = dict(zip(letters, slots))
        for bits in product((0, 1), repeat=len(keys)):
            yield faces, dict(zip(keys, bits))


def test(faces, signs, bare=None):
    """Return None for a dyadic witness, else all 24-cycle slot signatures."""
    number = {e: 2*i for i, e in enumerate(sorted(signs))}
    adj = [[] for _ in range(2*len(number))]
    free = {v: [] for v in faces}
    slots = {}

    def port(v, w, side):
        e = edge(v, w)
        return number[e] + (side ^ (signs[e] if w < v else 0))

    def add(x, y, length, mask):
        adj[x].append((y, length, mask))
        adj[y].append((x, length, mask))

    for i in number.values():
        add(i, i+1, 1, 0)
    index = 0
    for v, ring in faces.items():
        positions = [i for i, w in enumerate(ring) if w != "_"]
        for i, j in zip(positions, positions[1:]+positions[:1]):
            gap = (j-i) % 5
            mask = 0
            if gap > 1:
                # All free slots inside this arc have identical support.
                mask = 1 << index
                index += 1
                free[v].append(mask)
                slots[mask] = [(v, (i+k) % 5) for k in range(1, gap)]
            add(port(v, ring[i], 1), port(v, ring[j], 0), 2*gap-1, mask)

    support = set()

    def forbidden(x, seen, length, mask):
        for y, d, m in adj[x]:
            total = length + d
            if y == start:
                if seen.bit_count() < 3:
                    continue
                if total in (4, 8, 16, 32):
                    return True
                if total == 24:
                    support.add(mask | m)
            elif y > start and not seen & (1 << y) and total < 32:
                if forbidden(y, seen | (1 << y), total, mask | m):
                    return True
        return False

    for start in range(len(adj)):
        if forbidden(start, 1 << start, 0, 0):
            return None
    if bare is not None:
        for bit, positions in slots.items():
            if all(not (m & bit) for m in support):
                bare.update(positions)
    return {v: {frozenset(m for m in support if m & bit) for bit in arcs}
            for v, arcs in free.items()}


def diamond_and_book():
    pairs = Counter()
    open_pairs = 0
    for faces, signs in assignments(["bcd", "acd", "ab", "ab"]):
        bare = set()
        if test(faces, signs, bare) is not None:
            k = parity(signs, "abc") + parity(signs, "abd")
            require(k > 0, (faces, signs))
            pairs[k] += 1
            if k == 2 and bare:
                open_pairs += 1
                require(bare == {("c", 1), ("d", 1)} and
                        faces["c"] == faces["d"] == "a_b__", (faces, signs, bare))
    print("diamonds without a direct witness by unbalanced count", sorted(pairs.items()))
    require(pairs == {1: 288, 2: 47}, pairs)
    print("two unbalanced triangles with uncovered slots", open_pairs)
    require(open_pairs == 18, open_pairs)
    checked = 0
    for faces, signs in assignments(["bcde", "acde", "ab", "ab", "ab"]):
        # At most one balanced triangle. Relabel it abc if present.
        if not (parity(signs, "abd") and parity(signs, "abe")):
            continue
        checked += 1
        require(test(faces, signs) is None, (faces, signs))
    print("book assignments", checked)
    require(checked == 36864, checked)


def square_extensions():
    root = "abcd"
    totals = Counter()
    for base, base_signs in assignments(["bd", "ca", "db", "ac"]):
        support = test(base, base_signs)
        if support is None:
            continue
        totals["square"] += 1
        require(all(frozenset() not in row for row in support.values()), base)
        require(support["a"].isdisjoint(support["b"]), (base, base_signs))
        gaps = [base[x].index(root[(i-1) % 4]) for i, x in enumerate(root)]
        require(gaps[0] == gaps[2] and gaps[1] == gaps[3] and min(gaps) == 1, gaps)
        for t in (3, 4):
            contacts = root[:t]
            for bits in product((0, 1), repeat=t):
                signs = dict(base_signs)
                signs.update({v+"e": b for v, b in zip(contacts, bits)})
                triangles = [parity(signs, "e"+contacts[i-1]+contacts[i])
                             for i in range(0 if t == 4 else 1, t)]
                if t == 4 and any(not (x or y)
                                  for x, y in zip(triangles, triangles[1:]+triangles[:1])):
                    continue
                if t == 3 and not any(triangles):
                    continue
                places = [[j for j, y in enumerate(base[x]) if y == "_"] for x in contacts]
                for loc in product(*places):
                    extended = dict(base)
                    for x, j in zip(contacts, loc):
                        extended[x] = base[x][:j] + "e" + base[x][j+1:]
                    for seq in orders(contacts):
                        extended["e"] = seq
                        totals[t] += 1
                        other = test(extended, signs)
                        if other is None:
                            continue
                        require(t == 3, (extended, signs))
                        totals["three left"] += 1
                        for a, c, d in product(other["a"], other["c"], other["d"]):
                            single = (a - c - d) | (c - a - d) | (d - a - c)
                            require(single, (extended, signs, a, c, d))
    print("square assignments", dict(totals))
    require(totals == {"square": 8, 3: 7776, 4: 46656, "three left": 54}, totals)


def balanced_center():
    checked = survived = 0
    for faces, signs in assignments(["bcde", "acd", "ab", "abe", "ad"]):
        if parity(signs, "abd") or not parity(signs, "abc") or not parity(signs, "ade"):
            continue
        checked += 1
        support = test(faces, signs)
        if support is not None:
            survived += 1
            require(frozenset() not in support["c"], (faces, signs))
    print("balanced central triangle", checked, "without direct witness", survived)
    require((checked, survived) == (27648, 35), (checked, survived))


def unbalanced_fan():
    checked = survived = 0
    for faces, signs in assignments(["bcde", "acd", "ab", "abe", "ad"]):
        if not all(parity(signs, t) for t in ("abc", "abd", "ade")):
            continue
        checked += 1
        support = test(faces, signs)
        if support is None:
            continue
        survived += 1
        require(frozenset() not in support["c"], (faces, signs, support))
        require(support["c"].isdisjoint(support["a"] | support["b"]),
                (faces, signs, support))
        ring = faces["a"]

        def near(x, y):
            return (ring.index(x) - ring.index(y)) % 5 in (1, 4)

        require(not near("b", "d") and (near("b", "c") or near("d", "e")),
                (faces, signs))
    print("unbalanced fan", checked, "without direct witness", survived)
    require((checked, survived) == (27648, 2), (checked, survived))


if __name__ == "__main__":
    diamond_and_book()
    square_extensions()
    balanced_center()
    unbalanced_fan()
