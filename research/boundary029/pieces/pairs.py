"""Multiple marks common to two F0 or paired F1 pieces. See README.md."""

import sys
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "small"))
from check import possibilities, require


def structure(kind):
    if kind == "O":
        return [list(range(10))], [(i, i + 1) for i in range(0, 10, 2)]
    faces = [[0, 1, 2, 3] + list(range(i, i + 6)) for i in (4, 10)]
    return faces, [(1, 2)] + [(i, i + 1) for i in range(4, 16, 2)]


def owners(kind, i):
    if kind == "O":
        return (0,)
    if i == 0:
        return (0, 1)
    return ((i - 1) // 3,)


def image(i, swap, reverse):
    if i == 0:
        return 0
    rail, pos = divmod(i - 1, 3)
    return 1 + 3 * (rail ^ swap) + (2 - pos if reverse else pos)


def orbit(links):
    # Used only when both pieces are T.
    for x, y, u, v in product(range(2), repeat=4):
        z = tuple(
            sorted(
                (image(i, x, y), image(j, u, v), (-s if y ^ v else s))
                for i, j, s in links
            )
        )
        yield z
        yield tuple(sorted((j, i, s) for i, j, s in z))


def assignments(A, B, k):
    _, X = structure(A)
    _, Y = structure(B)
    for left in combinations(range(len(X)), k):
        for right in permutations(range(len(Y)), k):
            pairs = []
            for i, j in zip(left, right):
                if A == B == "T" and i == j == 0:
                    break
                pairs.extend(product(owners(A, i), owners(B, j)))
            else:
                if len(set(pairs)) != len(pairs):
                    continue
                for signs in product((-1, 1), repeat=k):
                    links = tuple(zip(left, right, signs))
                    if A == B == "T" and links != min(orbit(links)):
                        continue
                    yield links


def glued(A, B, links):
    F, X = structure(A)
    H, Y = structure(B)
    left = {v: v for f in F for v in f}
    right = {v: len(left) + v for f in H for v in f}
    for i, j, s in links:
        right.update(zip(Y[j], X[i][::s]))
    g = [set() for _ in range(len(left) + len(right))]
    faces = F + [[right[v] for v in h] for h in H]
    for f in faces:
        for i, u in enumerate(f):
            v = f[i - 1]
            g[u].add(v)
            g[v].add(u)
    # Extra identifications of edges outside the designated marks are forbidden.
    expected = 10 * (len(F) + len(H)) - 3 * (len(F) + len(H) - 2) - len(links)
    if sum(map(len, g)) != 2 * expected:
        return None, None, None
    records = []
    for kind, slots, mapping, taken, offset in [
        (A, X, left, {i for i, j, s in links}, 0),
        (B, Y, right, {j for i, j, s in links}, len(F)),
    ]:
        for i, edge in enumerate(slots):
            if i in taken:
                continue
            ids = frozenset(offset + t for t in owners(kind, i))
            p = [mapping[v] for v in edge]
            records.append((ids, p, 1, "must" if len(ids) == 2 else "or"))
            if len(ids) == 1:
                records.append((ids, p, 3, "or"))
    return g, records, faces


def cycle_counts(g):
    counts = Counter()

    def visit(start, v, seen, n):
        for w in g[v]:
            if w == start and n >= 3:
                counts[n] += 1
            elif w > start and not seen >> w & 1:
                visit(start, w, seen | 1 << w, n + 1)

    for root in range(len(g)):
        visit(root, root, 1 << root, 1)
    return counts


def extend(g, R, m):
    for i, (ids, p, t, role) in enumerate(R):
        if t == 3:
            continue
        if any(possibilities(g, R, m, i)):
            continue
        if role == "must" or not any(possibilities(g, R, m, i + 1)):
            return False
    return True


def run(A, B, k):
    m = (2 if A == "T" else 1) + (2 if B == "T" else 1)
    generated = core = 0
    survivors = Counter()
    for links in assignments(A, B, k):
        generated += 1
        g, R, faces = glued(A, B, links)
        if not g:
            continue
        counts = cycle_counts(g)
        if min(counts) < 10 or counts[16] or counts[32] or counts[10] != 2 * m:
            continue
        core += 1
        if not extend(g, R, m):
            continue
        require(A == B == "T" and k == 2, links)
        # Both surviving core types also admit indefinite tree extensions.
        require(all(n % 8 for n in counts), counts)
        boundary = {i for i, row in enumerate(g) if len(row) == 2}
        ends = [v for ids, p, t, role in R if t == 1 for v in p]
        require(set(ends) == boundary and len(ends) == len(boundary), ends)
        for v in set().union(*map(set, faces)):
            turns = Counter()
            for face in faces:
                if v in face:
                    pos = face.index(v)
                    turns[frozenset((face[pos - 1], face[(pos + 1) % 10]))] += 1
            if v in boundary:
                (expected,) = [len(ids) for ids, p, t, role in R if t == 1 and v in p]
                require(list(turns.values()) == [expected], turns)
            else:
                require(
                    len(g[v]) == 3 and sorted(turns.values()) in ([1, 1], [1, 2]), turns
                )
        survivors[links] += 1
    print(A + B, k, generated, core, len(survivors), list(survivors))
    return generated, core, tuple(sorted(survivors))


if __name__ == "__main__":
    expected = {
        ("O", "T", 2): (720, 0, ()),
        ("T", "T", 2): (90, 7, (((0, 2, -1), (2, 5, -1)), ((1, 1, -1), (6, 6, -1)))),
        ("T", "T", 3): (507, 0, ()),
        ("T", "T", 4): (717, 0, ()),
    }
    for parameters, answer in expected.items():
        require(run(*parameters) == answer, parameters)
