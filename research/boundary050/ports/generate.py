"""Generate an independent trail witness for each rooted test. See FINITE.md."""

from itertools import combinations, permutations, product
from pathlib import Path
import sys


def image(edges, perm):
    return tuple(sorted(tuple(sorted(perm[v] for v in edge)) for edge in edges))


def classes(deg):
    blocks = [tuple(i for i, d in enumerate(deg) if d == k) for k in range(5)]
    for pieces in product(*(permutations(b) for b in blocks)):
        yield sum(pieces, ())


def reduced(n):
    vertices = range(n)
    pairs = list(combinations(vertices, 2))
    masks = [set(side) for q in range(3, n // 2 + 1)
             for side in combinations(vertices, q)]
    for h in range(0, (4 * n) // 3 + 1, 2):
        seen = set()
        for direct in combinations(pairs, (4 * n - 3 * h) // 2):
            deg = [0] * n
            for a, b in direct:
                deg[a] += 1
                deg[b] += 1
            if max(deg) > 4 or deg != sorted(deg) or direct in seen:
                continue
            group = []
            for p in classes(deg):
                alt = image(direct, p)
                seen.add(alt)
                if alt == direct:
                    group.append(p)

            need = [4 - d for d in deg]
            budget = {pair: 3 - 2 * (pair in direct) for pair in pairs}
            seen_t = set()

            def complete(i=0, prior=()):
                while i < n and need[i] == 0:
                    i += 1
                    prior = ()
                if i == n:
                    yield ()
                    return
                for j, k in combinations(range(i + 1, n), 2):
                    if (j, k) < prior or not need[j] or not need[k]:
                        continue
                    against = [(i, j), (i, k), (j, k)]
                    if not all(budget[p] for p in against):
                        continue
                    edge = (i, j, k)
                    for v in edge:
                        need[v] -= 1
                    for p in against:
                        budget[p] -= 1
                    yield from ((edge,) + tail for tail in complete(i, (j, k)))
                    for p in against:
                        budget[p] += 1
                    for v in edge:
                        need[v] += 1

            for triples in complete():
                if triples in seen_t:
                    continue
                seen_t.update(image(triples, p) for p in group)
                if all(sum(any(v in a for v in e) and any(v not in a for v in e)
                           for e in direct + triples) >= 5 for a in masks):
                    yield direct, triples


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


def witnesses(n, direct, triples):
    V = n + len(triples)
    edges = list(direct) + [(v, n + j) for j, t in enumerate(triples) for v in t]
    incident = [[] for _ in range(V)]
    for i, (u, v) in enumerate(edges):
        incident[u].append((1 << i, v))
        incident[v].append((1 << i, u))
    hit = [sum(bit for bit, _ in around) for around in incident[:n]]
    tests = [{a[0] + b[0]: k for k, (a, b) in enumerate(combinations(around, 2))}
             for around in incident[:n]]
    answer = [[0] * 9 for _ in range(n)]
    missing = 9 * n

    def reach(start, avoid=-1):
        found = {start}
        stack = [start]
        while stack:
            for bit, v in incident[stack.pop()]:
                if bit & used and v != avoid and v not in found:
                    found.add(v)
                    stack.append(v)
        return found

    cycles = basis(V, edges)
    used = 0
    for k in range(1, 1 << len(cycles)):
        used ^= cycles[(k & -k).bit_length() - 1]
        if not all(used & mask for mask in hit):
            continue
        if not set(range(n)).issubset(reach(0)):
            continue
        for r in range(n):
            if used & hit[r] != hit[r]:
                keys = [tests[r][used & hit[r]]]
            elif all(answer[r][6:]):
                continue
            else:
                neighbors = [v for _, v in incident[r]]
                side = reach(neighbors[0], r)
                keys = [6 + i for i, v in enumerate(neighbors[1:])
                        if v not in side or all(z in side for z in neighbors)]
            for j in keys:
                if answer[r][j] == 0:
                    answer[r][j] = used
                    missing -= 1
        if not missing:
            return [".".join(format(z, "x") for z in row) for row in answer]
    raise ValueError((n, direct, triples, answer))


def encode(edges):
    return "".join(str(i) for e in edges for i in e) or "-"


def generate(n):
    out = Path(__file__).with_name(f"trails-{n}.txt")
    tmp = out.with_suffix(".tmp")
    count = 0
    with tmp.open("w", encoding="ascii") as f:
        for direct, triples in reduced(n):
            print(encode(direct), encode(triples), *witnesses(n, direct, triples), file=f)
            count += 1
    tmp.replace(out)
    print(f"{n} marks, {count} representatives, {count * n * 9} witnesses")


if __name__ == "__main__":
    generate(int(sys.argv[1]))
