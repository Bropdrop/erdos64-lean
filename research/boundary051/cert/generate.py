"""Generate reduced rooted tables for packet 051, one mark count at a time."""

import sys
from itertools import chain, combinations, permutations, product
from pathlib import Path


def image(edges, perm):
    return tuple(sorted(tuple(sorted(perm[v] for v in edge)) for edge in edges))


def classes(deg):
    blocks = [tuple(i for i, d in enumerate(deg) if d == k) for k in range(5)]
    for pieces in product(*(permutations(b) for b in blocks)):
        yield sum(pieces, ())


def basis(V, edges):
    tree = [[] for _ in range(V)]
    cycles = []
    for e, (a, b) in enumerate(edges):
        todo = [(a, -1, 1 << e)]
        while todo:
            u, prev, bits = todo.pop()
            if u == b:
                cycles.append(bits)
                break
            todo.extend((v, u, bits | mask) for v, mask in tree[u] if v != prev)
        else:
            tree[a].append((b, 1 << e))
            tree[b].append((a, 1 << e))
    return cycles


def encode(edges):
    return "".join(str(i) for e in edges for i in e) or "-"


def skeletons(t):
    """One representative per nonroot direct graph, with all possible root attachments."""
    pairs = tuple(combinations(range(t), 2))
    seen = set()
    for size in range(min(2 * t, len(pairs)) + 1):
        for direct in combinations(pairs, size):
            deg = [0] * t
            for u, v in direct:
                deg[u] += 1
                deg[v] += 1
            if deg != sorted(deg) or deg[-1] > 4 or direct in seen:
                continue
            aut = []
            for p in classes(deg):
                new = image(direct, p)
                seen.add(new)
                if new == direct:
                    aut.append(p)
            possible = [v for v in range(t) if deg[v] < 4]
            covered = set()
            for k in range(min(len(possible), 5) + 1):
                for near in combinations(possible, k):
                    if near in covered:
                        continue
                    group = []
                    for p in aut:
                        copy = tuple(sorted(p[v] for v in near))
                        covered.add(copy)
                        if copy == near:
                            group.append(p + (t,))
                    full = tuple(sorted(direct + tuple((u, t) for u in near)))
                    rem = tuple(4 - x - (u in near) for u, x in enumerate(deg))
                    for d in (4, 5):
                        if k > d or (d == 5 and k == 0) or (sum(rem) + d - k) % 3:
                            continue
                        yield d, full, list(rem) + [d - k], group


def instances(n):
    t = n - 1
    large = [set(s) for size in range(3, n // 2 + 1)
             for s in combinations(range(n), size)]
    for d, direct, rem, group in skeletons(t):
        budget = {(u, v): (d - 2 if v == t else 2) - 2 * ((u, v) in direct)
                  for u, v in combinations(range(n), 2)}
        used = {}
        seen = set()

        def fill(i=0, lower=()):
            while i < n and not rem[i]:
                i += 1
                lower = ()
            if i == n:
                yield ()
                return
            if i > t - 2 or 3 * max(rem) > sum(rem):
                return
            for j, k in combinations(range(i + 1, n), 2):
                if (j, k) < lower or not rem[j] or not rem[k]:
                    continue
                members = (i, j, k)
                pairs = [(i, j), (i, k), (j, k)]
                if any(not budget[p] or (p[1] != t and used.get(p, members) != members)
                       for p in pairs):
                    continue
                for v in members:
                    rem[v] -= 1
                prior = used.copy()
                for p in pairs:
                    budget[p] -= 1
                    used[p] = members
                yield from ((members,) + rest for rest in fill(i, (j, k)))
                used.clear()
                used.update(prior)
                for p in pairs:
                    budget[p] += 1
                for v in members:
                    rem[v] += 1

        for triples in fill():
            if triples in seen:
                continue
            seen.update(image(triples, p) for p in group)
            if all(sum(any(v in a for v in e) and any(v not in a for v in e)
                       for e in direct + triples) >= 6 for a in large):
                yield d, direct, triples


def solve(n, direct, triples):
    t = n - 1
    total = n + len(triples)
    edges = list(direct) + [(v, n + j) for j, tri in enumerate(triples) for v in tri]
    root = [1 << i for i, e in enumerate(edges) if t in e]
    tests = list(chain(((p, ()) for p in combinations(root, 2)),
                       (((q[0], y), tuple(u for u in q if u not in (q[0], y)))
                        for q in combinations(root, 4) for y in q[1:])))
    masks = [0] * len(tests)
    look = {}
    for k, (one, two) in enumerate(tests):
        look.setdefault(sum(one + two), []).append((k, sum(two)))
    cycles = basis(total, edges)
    active = 0
    for j in range(1, 1 << len(cycles)):
        active ^= cycles[(j & -j).bit_length() - 1]
        for k, split in look.get(active & sum(root), []):
            if masks[k]:
                continue
            connected = [1 << i for i in range(total + 1)]
            for i, (u, v) in enumerate(edges):
                if active >> i & 1:
                    if split >> i & 1:
                        u, v = total, (u if v == t else v)
                    block = connected[u] | connected[v]
                    for a in range(total + 1):
                        if block >> a & 1:
                            connected[a] = block
            wanted = (1 << n) - 1 + (1 << total if split else 0)
            if connected[t] & wanted == wanted:
                masks[k] = active
        if all(masks):
            return ".".join(format(mask, "x") for mask in masks)
    raise ValueError((n, direct, triples, masks))


def generate(n):
    out = Path(__file__).with_name(f"rooted-{n}.txt")
    tmp = out.with_suffix(".tmp")
    totals = [0, 0]
    with tmp.open("w", encoding="ascii") as f:
        for d, direct, triples in instances(n):
            print(d, encode(direct), encode(triples), solve(n, direct, triples), file=f)
            totals[d - 4] += 1
    if any(totals):
        tmp.replace(out)
    else:
        tmp.unlink()
    print(f"{n} marks, {totals[0]} roots of degree four, {totals[1]} roots of degree five")


if __name__ == "__main__":
    generate(int(sys.argv[1]))
