"""Prune four-miss cores using simultaneous constraints on neighboring faces."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

ROOT = tuple(range(10))
ROTATIONS = tuple(product((-1, 1), ROOT))


def require(ok, context):
    if not ok:
        raise ValueError(context)


def read(line):
    mask, size, *edges = map(int, line.split())
    require(len(edges) % 2 == 0 and size >= 10, line)
    graph = [set() for _ in range(size)]
    for a, b in zip(edges[::2], edges[1::2]):
        require(0 <= a < b < size and b not in graph[a], (a, b))
        graph[a].add(b)
        graph[b].add(a)
    require(all(2 <= len(row) <= 3 for row in graph), size)
    require(all(len(graph[i]) == 3 and (i+1) % 10 in graph[i] for i in ROOT), mask)
    return mask, graph


def faces(graph):
    def visit(path):
        if len(path) == 10:
            if path[0] in graph[path[-1]] and path[1] < path[-1]:
                yield path
            return
        for w in graph[path[-1]]:
            if w > path[0] and w not in path:
                yield from visit(path + (w,))

    for v in range(len(graph)):
        yield from visit((v,))


def trace(face, visible):
    # Record directed intervals in the orientation of face. Multiplicity
    # does not enter this necessary test.
    arcs = set()
    for other in visible:
        if face == other:
            continue
        common = {i for i, v in enumerate(face) if v in other}
        if not common:
            continue
        k = len(common) - 1
        (start,) = [i for i in common if (i-1) % 10 not in common]
        require(k in (1, 3, 4, 5), (face, other))
        arcs.add((start, k))
    return frozenset(arcs)


def decode(mask):
    require(0 <= mask < 2**20, mask)
    # Bit 19 is the left request of edge 0. Bit 18 is its right request.
    return tuple(((j+1)//2 % 10, 1 if j % 2 == 0 else -1)
                 for j in range(20) if mask & (1 << (19-j)))


def marking(face, gaps, graph):
    # Each value gives the missing unordered pair of neighbors, or None.
    # A degree-two vertex has just one place for a further neighbor.
    labels = dict.fromkeys(face)
    for i, direction in gaps:
        v = face[i]
        require(labels[v] is None, gaps)
        outside = next(iter(graph[v] - {face[i-1], face[(i+1) % 10]}), -1)
        labels[v] = frozenset((face[(i+direction) % 10], outside))
    return labels


def rotated_types(gaps, arcs):
    for sign, offset in ROTATIONS:
        marks = tuple(sorted(((i*sign+offset) % 10, sign*d) for i, d in gaps))
        # Under reversal the old final endpoint becomes the new initial one.
        intervals = frozenset(((i*sign+offset-(k if sign < 0 else 0)) % 10, k)
                              for i, k in arcs)
        yield marks, intervals


def possible(arcs):
    # Two long contacts at four distinct endpoints have disjoint exterior
    # paths. Test both ways of joining them by consecutive gaps on the face.
    long = [(i, (i+k) % 10, 10-k) for i, k in arcs if k >= 3]
    for (a, b, x), (c, d, y) in combinations(long, 2):
        if len({a, b, c, d}) < 4:
            continue
        ends = sorted([a, b, c, d])
        gaps = [(ends[(j+1) % 4] - ends[j]) % 10 for j in range(4)]
        for j in (0, 1):
            # Reconnecting each path to itself gives two cycles.
            pair = {ends[j], ends[j+1]}
            if pair != {a, b} and pair != {c, d} and x+y+gaps[j]+gaps[j+2] == 16:
                return False
    return True


class Core:
    def __init__(self, mask, graph):
        visible = tuple(faces(graph))
        require(ROOT in visible, mask)
        self.graph = graph
        self.mask = mask
        self.gaps = decode(mask)
        signs = [d for _, d in sorted(self.gaps)]
        alternate = all(d != signs[i-1] for i, d in enumerate(signs))
        require(len(signs) == 4 and alternate == (mask != 4227), mask)
        self.arcs = trace(ROOT, visible)
        self.labels = marking(ROOT, self.gaps, graph)
        self.neighbors = [(f, trace(f, visible)) for f in visible
                          if f != ROOT and set(f).intersection(ROOT)]
        self.covered = {(f[i], frozenset((f[i-1], f[(i+1) % 10])))
                        for f in visible for i in ROOT}
        observed = {(i, pair) for i in ROOT for pair in map(frozenset, combinations(graph[i], 2))
                    if (i, pair) not in self.covered}
        require(len(observed) == 4 and
                observed == {(v, pair) for v, pair in self.labels.items() if pair}, mask)

    def prepare(self, catalog):
        self.options = []
        for face, seen in self.neighbors:
            short = {arc for arc in seen if arc[1] == 1}
            choices = []
            for gaps, variants in catalog.items():
                labels = marking(face, gaps, self.graph)
                if any((v in self.labels and self.labels[v] != pair) or (v, pair) in self.covered
                       for v, pair in labels.items()):
                    continue
                supports = set()
                for promised, indices in variants.items():
                    if short <= promised and possible(promised | seen):
                        supports.update(indices)
                if supports:
                    choices.append((labels, supports))
            self.options.append(choices)

    def survives(self, active):
        domains = [[labels for labels, supports in choices if supports & active]
                   for choices in self.options]
        return consistent(domains)


def consistent(domains):
    if not domains:
        return True
    chosen = min(range(len(domains)), key=lambda i: len(domains[i]))
    for assignment in domains[chosen]:
        smaller = [[opt for opt in domain if all(v not in opt or opt[v] == value
                                                for v, value in assignment.items())]
                   for j, domain in enumerate(domains) if j != chosen]
        if consistent(smaller):
            return True
    return False


def prune(filename):
    cores = [Core(*read(line)) for line in Path(filename).read_text().splitlines()]
    catalog = defaultdict(lambda: defaultdict(set))
    for j, core in enumerate(cores):
        for gaps, arcs in rotated_types(core.gaps, core.arcs):
            catalog[gaps][arcs].add(j)
    require(len(cores) == 214 and len(catalog) == 135, 'input inventory')
    require(all(possible(core.arcs) for core in cores), 'core contacts')
    for core in cores:
        core.prepare(catalog)

    active = set(range(len(cores)))
    for step, expected in enumerate([214, 158, 66, 30, 3, 3]):
        if step:
            active = {j for j in active if cores[j].survives(active)}
        if step == 2:
            second = active.copy()
        require(len(active) == expected, (step, len(active)))
        if step >= 1:
            require(all(cores[j].mask != 4227 for j in active), step)
        if step == 2:
            require({cores[j].mask for j in active} == {4626, 18450}, step)
        if step >= 3:
            require({cores[j].mask for j in active} == {18450}, step)
        print("round", step, "cores", len(active), "mask counts",
              sorted(Counter(cores[j].mask for j in active).items()))
    require(active == {185, 191, 205}, "final indices")
    signature = {(0, 1), (1, 1), (2, 3), (3, 1), (5, 1), (6, 1), (7, 3), (8, 1)}
    for j in sorted(active):
        core = cores[j]
        require(core.mask == 18450 and core.arcs == signature, j)
        print("index", j, "order", len(core.graph), "missing", core.gaps)
    return cores, second


if __name__ == '__main__':
    prune(sys.argv[1])
