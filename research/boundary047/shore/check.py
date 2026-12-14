"""Verify the seventeen-vertex control by enumerating simple cycles and exterior paths."""
from collections import defaultdict

graph = defaultdict(set)
for edge in ("14 15 26 27 36 38 45 47 48 56 78 "
             "1b 2A 3D bc cd db cu uv vc uU UA vV VD").split():
    x, y = edge
    assert x != y and y not in graph[x]
    graph[x].add(y)
    graph[y].add(x)


def paths(start, end, used):
    if start == end:
        return {len(used)}
    lengths = set()
    for child in graph[start] - used:
        lengths.update(paths(child, end, used | {start}))
    return lengths


def cycles(start, current, used):
    lengths = set()
    if len(used) >= 2 and start in graph[current]:
        lengths.add(len(used)+1)
    for child in graph[current] - used:
        if child > start:
            lengths.update(cycles(start, child, used | {current}))
    return lengths


assert len(graph) == 17
assert {v for v in graph if len(graph[v]) < 3} == set("dUAVD")
assert min(map(len, graph.values())) == 2
inside = set("12345678")
for x, y in ("bA", "bD", "AD"):
    lengths = {d - len(inside) for d in paths(x, y, inside)}
    assert lengths == ({5, 6} if x == "A" else {4, 5, 6})
    print(x+y, *sorted(lengths))
sizes = set().union(*(cycles(x, x, set()) for x in graph))
assert not sizes.intersection({4, 8, 16})
print("simple cycle lengths", *sorted(sizes))
