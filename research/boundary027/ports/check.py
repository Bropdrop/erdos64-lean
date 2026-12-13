"""Diamond port paths and returns through two to five ordinary faces."""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import sys

sys.dont_write_bytecode = True
spec = spec_from_file_location("clusters", Path(__file__).resolve().parents[1]
                               / "clusters" / "check.py")
clusters = module_from_spec(spec)
spec.loader.exec_module(clusters)
require = clusters.require

BITS = (0, 1)
C = [("c1", side) for side in BITS]
D = [("d1", side) for side in BITS]
FULL = {9, 11, 13, 17, 19, 21, 25, 29}
SEPARATE = {9, 11, 17, 21}
HITS = sum(1 << k for k in (4, 8, 16, 32, 64))


def diamonds():
    """Reproduce the surviving normalized placements from clusters/SMALL.md."""
    for faces, signs in clusters.assignments(["bcd", "acd", "ab", "ab"]):
        if not all(clusters.parity(signs, t) for t in ("abc", "abd")):
            continue
        bare = set()
        if clusters.test(faces, signs, bare) is None or not bare:
            continue
        require(bare == {("c", 1), ("d", 1)}, (faces, signs, bare))
        yield faces, signs


def union(faces, signs):
    """Construct the uncompressed union using the two endpoints per slot."""
    adj = {}
    for v, ring in faces.items():
        nodes = []
        for j, w in enumerate(ring):
            if w == "_":
                key = v + str(j)
                rev = 0
            else:
                key = clusters.edge(v, w)
                rev = signs[key] if w < v else 0
            nodes.extend([(key, rev), (key, rev ^ 1)])
        for x, y in zip(nodes, nodes[1:] + nodes[:1]):
            adj.setdefault(x, set()).add(y)
            adj.setdefault(y, set()).add(x)
    require(len(adj) == 30 and sum(map(len, adj.values())) == 70, (faces, signs))
    return adj


def spectrum(g, a, b, blocked):
    lengths = set()

    def dfs(u, visited, d):
        if u == b:
            lengths.add(d)
            return
        for v in g[u] - visited:
            dfs(v, visited | {v}, d + 1)

    dfs(a, blocked | {a}, 0)
    return lengths


def append_face(mat, short, r):
    """r indexes the previous endpoint coinciding with this short arc's start."""
    out = []
    for row in mat:
        x, y = row[r], row[1-r]
        out.append(((x | (y << 1)) << short, (y | (x << 1)) << (8-short)))
    return out


def returns(across, s):
    checked = 0
    for faces in product(product((1, 3), BITS), repeat=s):
        # Rows indicate starting endpoint on c. Columns track the current end.
        mat = [(1, 0), (0, 1)]
        for short, r in faces:
            mat = append_face(mat, short, r)
        for flip in BITS:
            # The final short arc ends at endpoint 'flip' on d.
            checked += 1
            lengths = 0
            for a, b in product(BITS, repeat=2):
                i = b ^ flip
                chain = mat[a][i] | (mat[a][1-i] << 1)
                for d in across[a][b]:
                    lengths |= chain << d
            require(lengths & HITS, (faces, flip, across))
    return checked


if __name__ == "__main__":
    cases = list(diamonds())
    print("diamond placements", len(cases))
    require(len(cases) == 18, len(cases))
    counts = {s: 0 for s in range(2, 6)}
    for slots, labels in cases:
        g = union(slots, labels)
        for (a, b), other in ((C, D), (D, C)):
            require(FULL <= spectrum(g, a, b, set()), (slots, labels, a))
            require(SEPARATE <= spectrum(g, a, b, set(other)), (slots, labels, a))
        across = [[spectrum(g, a, b, set(C+D) - {a, b}) for b in D] for a in C]
        for s in counts:
            counts[s] += returns(across, s)
    print("port lengths", sorted(FULL), "avoiding other port", sorted(SEPARATE))
    print("return patterns", counts)
    require(counts == {2: 576, 3: 2304, 4: 9216, 5: 36864}, counts)
