"""All short extensions of the two possible hexagon patterns at a full vertex."""


def paths_graph(paths):
    graph = []
    for path in paths:
        for a, b in zip(path, path[1:]):
            while len(graph) <= max(a, b):
                graph.append(set())
            graph[a].add(b)
            graph[b].add(a)
    return graph


def lengths(graph, source, target):
    def visit(v, used):
        if v == target:
            yield len(used) - 1
        elif len(used) <= 15:
            for w in graph[v] - used:
                yield from visit(w, used | {w})

    yield from visit(source, {source})


def extensions(graph, start, end, length, exclude):
    """Yield a simple path while its edges are still installed in graph."""
    def step(path):
        a = path[-1]
        if len(path) > length:
            yield tuple(path)
            return
        for b in ([end] if len(path) == length else range(len(graph) + 1)):
            if b in path or b in exclude or (len(path) < length and b == end):
                continue
            if b in graph[a]:
                yield from step(path + [b])
            elif len(graph[a]) < 3 and (b == len(graph) or len(graph[b]) < 3):
                new = b == len(graph)
                if new:
                    graph.append(set())
                if new or not (set(lengths(graph, a, b)) & {2, 3, 4, 7, 15}):
                    graph[a].add(b)
                    graph[b].add(a)
                    yield from step(path + [b])
                    graph[a].remove(b)
                    graph[b].remove(a)
                if new:
                    graph.pop()

    yield from step([start])


def require(ok, case):
    if not ok:
        raise ValueError(case)


def main():
    theta = paths_graph([[0, i, 3 + i, 7] for i in range(1, 4)])
    for j in (2, 3):
        # The route avoids 0, and must use the third edge at 1 first.
        paths = [p for p in extensions(theta, 1, j, 4, {0}) if p[1] != 4]
        require(not paths, paths)
    print("Theta extensions excluded")

    graph = paths_graph([list(range(12)) + [0], [0, 12, 4], [8, 12]])
    near = list(extensions(graph, 1, 0, 5, {2}))
    require(near == [(1, 13, 14, 15, 11, 0)], near)
    print("Only near extension", near)
    far = []
    for p in extensions(graph, 1, 2, 5, {0}):
        far.append(p)
        # 1 and 7 have used their third incidence on the new hexagon.
        # Verify that no near turn is present or extendible at any leaf.
        for i, j, k in ((1, 0, 2), (3, 4, 2), (5, 4, 6), (7, 8, 6),
                        (9, 8, 10), (11, 0, 10)):
            require(not list(extensions(graph, i, j, 5, {k})), ("near", i))
            if i not in (1, 7):
                require(not list(extensions(graph, i, k, 5, {j})), ("far", i))
    require(far == [(1, 13, 6, 7, 14, 2)], far)
    print("Only far extension", far, "with no near extension or other far turn")


if __name__ == "__main__":
    main()
