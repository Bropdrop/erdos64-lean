"""Path matrices for complete block and mark lists, with a twist at the outgoing end."""
from collections import defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pieces import E, D, graph, block, require

keys = list("OTPBURSVWXQ") + D + E


def rows(k):
    f, marks = block(k)
    g = graph(f)
    name = k if isinstance(k, str) else "D" if k in D else "E"
    terminals = {v: (j, t) for j, p in enumerate(marks) for t, v in enumerate(p)}
    require(len(terminals) == 2 * len(marks), k)
    for x, y in marks:
        require(len(g[x]) == len(g[y]) == 2 and y in g[x], (k, x, y))
    returns = []
    matrices = []
    for i, first in enumerate(marks):
        mat = [[0] * 4 for _ in marks]

        def travel(v, n, seen):
            if n and v in terminals:
                j, t = terminals[v]
                if not seen >> marks[j][1-t] & 1:
                    mat[j][2*a+t] |= 1 << n
            for w in g[v]:
                if not seen >> w & 1:
                    travel(w, n+1, seen | 1 << w)

        for a, v in enumerate(first):
            travel(v, 0, (1 << first[0]) | (1 << first[1]))
        matrices.append(mat)
        answer = 0

        def walk(v, n, seen):
            nonlocal answer
            if v == first[1]:
                if n > 1:
                    answer |= 1 << n
                return
            for w in g[v]:
                if not seen >> w & 1:
                    walk(w, n+1, seen | 1 << w)

        walk(first[0], 0, 1 << first[0])
        require(answer < 1 << 64 and answer >> 9 & 1, (k, i))
        returns.append(answer)

    for i, mat in enumerate(matrices):
        for j, x in enumerate(mat):
            if i != j:
                require(any(t & 4095 for t in x) and all(t < 1 << 64 for t in x), (k, i, j))
                for twist in (0, 1):
                    row = (name, returns[i], returns[j], *(x[z ^ twist] for z in range(4)))
                    yield row, (i, j, twist)


def data():
    require(len(D) == 30 and len(E) == 150, (len(D), len(E)))
    grouped = defaultdict(list)
    for n, k in enumerate(keys):
        for row, indices in rows(k):
            grouped[row].append((n, *indices))
    ordered = sorted(grouped)
    return ordered, {i: grouped[row] for i, row in enumerate(ordered)}
