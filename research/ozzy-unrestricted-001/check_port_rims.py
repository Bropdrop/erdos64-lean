"""Complete the small four-port branches from check_ports.cpp and test controls."""
from collections import Counter
from itertools import combinations, permutations
import subprocess
import sys


def paths(graph, site, end, prefix=()):
    if site == end:
        yield len(prefix)
        return
    for neighbor in graph[site]:
        if neighbor not in prefix:
            yield from paths(graph, neighbor, end, prefix + (site,))


def links(words):
    return [tuple(map(int, word.split("-"))) for word in words]


def build(order, edges):
    # Each cycle appears at the insertion of its last edge. The other
    # edges give a simple path between the two endpoints then present.
    graph = [set() for _ in range(order)]
    cycles = set()
    for a, b in edges:
        assert a != b and b not in graph[a]
        cycles.update(p + 1 for p in paths(graph, a, b))
        graph[a].add(b)
        graph[b].add(a)
    return graph, cycles


def power(n):
    return n >= 4 and not n & (n - 1)


def valid(n, edges, ports, positions, rim):
    ring = [(n + i, n + (i + 1) % rim) for i in range(rim)]
    attachments = [(a, n + i) for a, i in zip(ports, positions)]
    _, cycles = build(n + rim, edges + ring + attachments)
    return max(cycles) == rim and not any(map(power, cycles))


def check_case(row, stats):
    _, g, end, n, *words = row.split()
    g, end, n = int(g), int(end), int(n)
    edges = links(words)
    graph, cycles = build(n, edges)
    assert not any(map(power, cycles))
    ports = [i for i in range(n) if len(graph[i]) == 2]
    assert len(ports) == 4 and 0 in ports and end in ports
    assert 6 <= n <= 9
    bound = {6: 28, 7: 42}.get(n, 44)
    lengths = {(a, b): set(paths(graph, a, b)) for a in ports for b in ports if a != b}
    assert max(lengths[0, end]) + 2 <= g
    assert not any(power(p + g + 2) for p in lengths[0, end])
    stats["small rows"] += 1
    for rim in range(4 * g, bound):
        if power(rim):
            continue
        for x, y in permutations(set(ports) - {0, end}):
            order = [0, end, x, y]
            for u in range(2 * g, rim - 2 * g + 1):
                for v in range(u + g, rim - g + 1):
                    pos = [0, g, u, v]
                    stats["placements"] += 1
                    # Reject using either rim arc and one detour.
                    def blocked(i, j):
                        d = pos[j] - pos[i]
                        return any(p + 2 > min(d, rim - d)
                                   or power(p + 2 + d)
                                   or power(p + 2 + rim - d)
                                   for p in lengths[order[i], order[j]])
                    if any(blocked(i, j) for i, j in combinations(range(4), 2)):
                        continue
                    # Tests using a single detour are insufficient here.
                    stats["full graph checks"] += 1
                    assert not valid(n, edges, order, pos, rim), (row, rim, order, pos)


def controls():
    fixtures = [
        (7, "0-1 0-5 1-2 1-3 2-3 3-4 4-5 4-6 5-6",
         [2, 0, 6], [0, 14, 28], 43),
        (6, "0-1 0-2 1-2 0-3 3-4 4-5 5-1",
         [2, 3, 4, 5], [0, 7, 14, 21], 28),
        (7, "0-1 0-5 1-2 1-6 2-3 2-4 2-6 3-4 4-5",
         [0, 3, 6, 5], [0, 7, 20, 27], 42),
        (9, "0-1 0-4 1-2 1-5 1-7 2-3 3-4 3-6 4-8 5-6 5-7 7-8",
         [0, 2, 8, 6], [0, 10, 22, 39], 58),
    ]
    for n, words, ports, pos, rim in fixtures:
        edges = links(words.split())
        graph, _ = build(n, edges)
        assert set(ports) == {i for i in range(n) if len(graph[i]) == 2}
        for deleted in range(n):
            seen = {int(deleted == 0)}
            todo = list(seen)
            while todo:
                for y in graph[todo.pop()] - seen - {deleted}:
                    seen.add(y)
                    todo.append(y)
            assert len(seen) == n - 1
        assert valid(n, edges, ports, pos, rim)
        print("Control", n, "ports", ports, "positions", pos, "rim", rim)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    stats = Counter()
    data = subprocess.check_output([sys.argv[1]], text=True)
    summaries = []
    for row in data.splitlines():
        if row.startswith("case "):
            check_case(row, stats)
        else:
            print(row)
            words = row.split()
            if row.startswith("ports "):
                summaries.append((int(words[3]), int(words[words.index("total")+1])))
            elif row.startswith("three-port search "):
                summaries.append(("triple", int(words[words.index("total")+1])))
            else:
                assert row == "profiles 1283", row
    assert summaries == list(zip(range(2, 9), (0, 2, 11, 55, 55, 1796, 38417))) + [
        ("triple", 158144)
    ], summaries
    assert stats == {"small rows": 65, "placements": 12776, "full graph checks": 6}
    print(dict(stats))
    controls()


if __name__ == "__main__":
    main()
