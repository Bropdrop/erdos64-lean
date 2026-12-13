"""Four consecutive wide partners. Check returns and exterior attachments."""
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.boundary030.chains.check import graph, issue, orderings, require


def expand(weighted):
    g = [[] for _ in weighted]
    marks = []
    centers = set()
    for u, row in enumerate(weighted):
        for v, length in row:
            if u >= v:
                continue
            path = [u] + list(range(len(g), len(g) + length - 1)) + [v]
            g.extend([] for _ in range(length - 1))
            for x, y in zip(path, path[1:]):
                g[x].append(y)
                g[y].append(x)
            if length == 3:
                if u ^ 1 == v:
                    centers.add(len(marks))
                marks.append(tuple(path[1:3]))
    require((len(g), len(marks), len(centers)) == (26, 9, 3), marks)
    return g, marks, centers


def lengths(g, start, end):
    found = set()

    def dfs(v, used):
        if v == end:
            found.add(len(used) - 1)
            return
        for w in g[v]:
            if w not in used:
                dfs(w, used | {w})

    dfs(start, {start})
    return found


def obstruction(g):
    # Root at the minimum vertex. The visited set excludes any repeated
    # vertex until the closing edge. Ignore length ten in this test.
    def dfs(v, used):
        for w in g[v]:
            if w == root and len(used) > 2:
                if len(used) < 10 or len(used) in (16, 32):
                    return True
            elif w > root and w not in used and len(used) < 32 and dfs(w, used | {w}):
                return True
        return False

    for root in range(len(g)):
        if dfs(root, {root}):
            return True
    return False


def attach(g, first, second, r, s):
    # Edges r,s of the two long rails, numbered from 1.
    out = [set(row) for row in g]
    a, b = list(range(8)), [0, 8, 9, 10, 11, 12, 13, 7]
    image = dict(zip(a[r-1:r+1], first))
    image.update(zip(b[s-1:s+1], second))
    for path in (a, b, [0, 14, 15, 7]):
        for u in path:
            if u not in image:
                image[u] = len(out)
                out.append(set())
        for u, v in zip(path, path[1:]):
            out[image[u]].add(image[v])
            out[image[v]].add(image[u])
    return out


def exterior(g, marks, centers):
    bits = range(2)
    for i, (a, b) in enumerate(marks):
        costs = lengths(g, a, b)
        require(14 in costs and (10 in costs or 12 in costs), (i, costs))
        require(i in centers or 19 in costs, (i, costs))
    tests = remaining = 0
    for i, j in combinations(range(9), 2):
        x, y = marks[i], marks[j]
        costs = {(a, b): lengths(g, x[a], y[b]) for a, b in product(bits, repeat=2)}

        def blocked(a, b, d):
            return any(n+d <= 10 or n+d in (16, 32) for n in costs[a, b])

        for a, b, d in product(bits, bits, range(1, 5)):
            require(blocked(a, b, d) or (d == 4 and {i, j} <= centers), (i, j, a, b, d))

        for r, s, u, v in product(range(2, 7), range(2, 7), bits, bits):
            # A core center can only meet a singleton on the new face.
            if (i in centers and r % 2) or (j in centers and s % 2):
                continue
            tests += 1
            # Endpoint 0 exits towards the near terminal, endpoint 1
            # towards the far one. Opposite terminals cost another 3.
            start, end = [r-1, 7-r], [s-1, 7-s]
            if any(blocked(a ^ u, b ^ v, start[a] + end[b] + 3*(a ^ b))
                   for a, b in product(bits, repeat=2)):
                continue
            remaining += 1
            require(obstruction(attach(g, x[::(-1)**u], y[::(-1)**v], r, s)),
                    (i, j, r, s, u, v))
    require(remaining == 4, remaining)
    return tests, remaining


def main():
    h = (1, 3, 3, 3)
    total = cores = trials = residuals = 0
    for p, q in product(range(1, 4), repeat=2):
        if p == q == 2:
            continue
        gaps = ((p, 6-p), (q, 6-q), (1, 3), (1, 3))
        for twists, placement in orderings(4):
            total += 1
            weighted = graph(h, placement, gaps)
            if issue(weighted, 4):
                continue
            require(p == q == 3, (gaps, twists))
            cores += 1
            checked, last = exterior(*expand(weighted))
            trials += checked
            residuals += last
    require((total, cores) == (128, 4), (total, cores))
    print("four-face placements", total, "remaining", cores)
    print("two-rail tests", trials, "residuals", residuals, "survivors 0")


if __name__ == "__main__":
    main()
