"""Enumerate balanced triangles and squares, diamonds and complete four-piece unions."""
from collections import Counter
from itertools import combinations, product


def require(ok, context):
    if not ok:
        raise ValueError(context)


# Ordinary positions are numbered from zero, with marks at even starts.
# Rails are directed from the same theta terminal, with marks at starts 1 and 3.
ORDINARY = ((0, 2), (0, 4))
SPLIT = (("split", 1), ("split", 3))
SAME = (("same", 3),)
CENTERS = tuple((0, i, j) for i, j in combinations((2, 4, 6, 8), 2))


TRIPLES = tuple(("split", i, j) for i, j in product((1, 3), repeat=2))


def rail(data):
    return isinstance(data[0], str)


def build(edges, data, twists):
    # Contact j identifies a pair of vertices 2j, 2j+1.
    graph = [set() for _ in range(2*len(edges))]

    def fresh():
        graph.append(set())
        return len(graph)-1

    def insert(path):
        for u, v in zip(path, path[1:]):
            require(u != v, (path, u))
            graph[u].add(v)
            graph[v].add(u)

    def line(size, contacts):
        path = [None]*size
        for start, x in contacts:
            require(path[start:start+2] == [None, None], (path, start))
            path[start], path[start+1] = x, x ^ 1
        return [fresh() if x is None else x for x in path]

    for i, positions in enumerate(data):
        marks = [2*j + (twists[j] if i == v else 0)
                 for j, (u, v) in enumerate(edges) if i in (u, v)]
        require(len(marks) == len(positions), positions)
        if rail(positions):
            a, b = fresh(), fresh()
            groups = [[(0, marks[0])], [], []]
            groups[int(positions[0] == "split")].append((positions[1]-1, marks[1]))
            if len(marks) == 3:
                groups[2].append((positions[2]-1, marks[2]))
            for contacts in groups:
                insert([a] + line(4, contacts) + [b])
        else:
            path = line(10, zip(positions, marks))
            insert(path + [path[0]])
    require(all(2 <= len(row) <= 3 for row in graph), (data, twists))
    return graph


def possible(graph, expected):
    count = 0

    def visit(path):
        nonlocal count
        for v in graph[path[-1]]:
            if v == path[0] and len(path) > 2 and path[1] < path[-1]:
                if len(path) < 10 or len(path) in (16, 32):
                    return False
                if len(path) == 10:
                    count += 1
                    if count > expected:
                        return False
            elif v > path[0] and v not in path and len(path) < 32:
                if not visit(path + (v,)):
                    return False
        return True

    if not all(visit((v,)) for v in range(len(graph))):
        return False
    require(count == expected, (graph, count, expected))
    return True


def run(name, edges, choices, balanced):
    seen = Counter()
    left = Counter()
    for data in product(*choices):
        theta = sum(map(rail, data))
        for twists in product((0, 1), repeat=len(edges)):
            if balanced and sum(twists) % 2:
                continue
            seen[theta] += 1
            if possible(build(edges, data, twists), len(data)+2*theta):
                left[theta] += 1
                require(name == "triangle" and theta == 0, (data, twists))
    print(name, "placements", sorted(seen.items()), "survivors", sorted(left.items()))
    return seen, left


def main():
    triangle = ((0, 1), (1, 2), (2, 0))
    square = ((0, 1), (1, 2), (2, 3), (3, 0))
    diamond = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3))
    pair = ORDINARY + SPLIT
    require(run("triangle", triangle, [pair]*3, True) ==
            ({0: 32, 1: 96, 2: 96, 3: 32}, {0: 1}), "triangle census")
    require(run("square", square, [pair+SAME]*4, True) ==
            ({0: 128, 1: 768, 2: 1728, 3: 1728, 4: 648}, {}), "square census")
    require(run("diamond_O", diamond, [CENTERS, CENTERS, pair, pair], False) ==
            ({0: 4608, 1: 9216, 2: 4608}, {}), "ordinary centers")
    require(run("diamond_T", diamond, [TRIPLES, TRIPLES, pair, pair], False) ==
            ({2: 2048, 3: 4096, 4: 2048}, {}), "theta centers")
    require(run("complete_T", diamond + ((2, 3),), [TRIPLES]*4, False) ==
            ({4: 16384}, {}), "complete graph")


if __name__ == "__main__":
    main()
