"""Two local tests for the shortest dyadic terminal path argument. Stdlib only."""

from collections import Counter


def add_path(graph, *vertices):
    assert len(set(vertices)) == len(vertices)
    for u, v in zip(vertices, vertices[1:]):
        assert v not in graph.get(u, ())
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)


def add_chain(graph, u, v, length, prefix):
    add_path(graph, u, *(f"{prefix}{i}" for i in range(1, length)), v)


def high_vertex(bridge_length):
    graph = {}
    for i in (0, 1):
        a, b = f"a{i}", f"b{i}"
        add_path(graph, "x", a)
        add_chain(graph, a, "z", 2, f"left{i}_")
        add_chain(graph, "z", b, 4, f"right{i}_")
        add_path(graph, b, "y")
        add_chain(graph, a, b, bridge_length, f"bridge{i}_")
    return graph


def bead():
    # Seven-vertex graph of packet 007, with x=v and y=w.
    graph = {}
    for v, a, b in (("x", "a", "c"), ("y", "b", "d")):
        add_path(graph, v, a, b)
        add_path(graph, b, v)
    add_path(graph, "a", "b")
    add_path(graph, "c", "u", "d")
    return graph


def power(n):
    return n >= 2 and (n & (n - 1)) == 0


def edges(graph):
    return {(u, v) for u in graph for v in graph[u] if u < v}


def paths(graph, source, target):
    stack = [(source,)]
    while stack:
        path = stack.pop()
        if path[-1] == target:
            yield path
            continue
        for w in graph[path[-1]]:
            if w not in path:
                stack.append(path + (w,))


def cycles(graph):
    # A cycle occurs once when its last edge is inserted.
    partial = {v: set() for v in graph}
    lengths = Counter()
    for u, v in sorted(edges(graph)):
        for path in paths(partial, u, v):
            lengths[len(path)] += 1
        partial[u].add(v)
        partial[v].add(u)
    return lengths


def check_connectivity(graph):
    for removed in graph:
        start = next(v for v in graph if v != removed)
        reached = {start}
        todo = [start]
        while todo:
            for v in graph[todo.pop()] - reached - {removed}:
                reached.add(v)
                todo.append(v)
        assert reached == graph.keys() - {removed}


def audit(graph):
    for u, neighbors in graph.items():
        assert u not in neighbors
        assert all(u in graph[v] for v in neighbors)
    check_connectivity(graph)
    assert len(graph["x"]) == len(graph["y"]) == 2
    assert "x" not in graph["y"]
    contacts = graph["x"] | graph["y"]
    assert len(contacts) == 4 and all(len(graph[v]) == 3 for v in contacts)
    spectrum = cycles(graph)
    assert not any(power(k) for k in spectrum)
    all_paths = list(paths(graph, "x", "y"))
    lengths = Counter(len(p) - 1 for p in all_paths)
    selected = [p for p in all_paths if power(len(p) - 1)]
    assert selected
    covered = [{tuple(sorted(e)) for e in zip(p, p[1:])} for p in selected]
    avoidance = Counter(sum(e not in path_edges for path_edges in covered)
                        for e in edges(graph))
    assert 0 not in avoidance
    degrees = Counter(map(len, graph.values()))
    deficit = sum(max(0, 3 - d) * n for d, n in degrees.items())
    print("order", len(graph), "size", len(edges(graph)), "degrees",
          dict(sorted(degrees.items())), "deficit", deficit)
    print("cycles", dict(sorted(spectrum.items())))
    print("terminal paths", dict(sorted(lengths.items())))
    print("number of avoiding dyadic paths per edge", dict(sorted(avoidance.items())))
    return selected, deficit, spectrum, lengths, avoidance


def check_aligned():
    print("Two pairs of arms with bridges of length seven")
    graph = high_vertex(7)
    selected, deficit, spectrum, lengths, avoidance = audit(graph)
    assert len(graph) == 27 and len(edges(graph)) == 30
    assert deficit == 22 and len(graph["z"]) == 4
    assert spectrum == {6: 1, 10: 1, 13: 2, 15: 4, 17: 2, 18: 1, 20: 1, 24: 1}
    assert lengths == {8: 4, 9: 2, 13: 2, 17: 2, 22: 2}
    assert avoidance == {2: 16, 4: 14}
    assert len(selected) == 4 and all(len(p) - 1 == min(lengths) for p in selected)
    layers = [set(column) for column in zip(*selected)]
    assert sum(map(len, layers)) == len(set.union(*layers))
    singletons = {i: next(iter(layer)) for i, layer in enumerate(layers)
                  if len(layer) == 1}
    assert singletons == {0: "x", 3: "z", 8: "y"}
    assert set.intersection(*map(set, selected)) == {"x", "z", "y"}
    cuts = sorted(singletons)
    blocks = [b - a for a, b in zip(cuts, cuts[1:])]
    assert blocks == [3, 5] and all(not power(k) for k in blocks)
    print("singleton layers", singletons, "block lengths", blocks)


def check_unaligned():
    print("Seven-vertex bead")
    graph = bead()
    selected, deficit, spectrum, lengths, avoidance = audit(graph)
    assert len(graph) == 7 and len(edges(graph)) == 9
    assert deficit == 3 and max(map(len, graph.values())) == 3
    assert spectrum == {3: 2, 5: 1, 6: 2, 7: 1}
    assert lengths == {3: 1, 4: 3, 5: 3, 6: 1}
    assert avoidance == {1: 3, 2: 6}
    words = sorted("".join(p) for p in selected)
    assert words == ["xabdy", "xcaby", "xcudy"]
    assert min(lengths) == 3 and all(len(p) - 1 == 4 for p in selected)
    assert set.intersection(*map(set, selected)) == {"x", "y"}
    assert {p.index("a") for p in selected if "a" in p} == {1, 2}
    print("dyadic paths", words)


def check_near(p):
    graph = {}
    for v, a, b in (("x", "a", "c"), ("y", "b", "d")):
        add_path(graph, v, a, b)
        add_path(graph, b, v)
    add_chain(graph, "a", "b", p - 3, "left_")
    add_chain(graph, "c", "d", p - 2, "right_")
    selected, deficit, spectrum, lengths, avoidance = audit(graph)
    assert deficit == 2 * p - 5
    assert spectrum == {3: 2, 2*p-3: 1, 2*p-2: 2, 2*p-1: 1}
    assert lengths == {p-1: 1, p: 3, p+1: 3, p+2: 1}
    assert max(map(len, graph.values())) == 3
    assert len(selected) == 3 and all(len(w)-1 == p for w in selected)
    assert avoidance == {1: p-1, 2: p+2}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Rerun without -O so assertions are checked.")
    check_aligned()
    check_unaligned()
    for p in (4, 8, 16, 32):
        print("Paths one step longer than shortest", p)
        check_near(p)
