"""Check triangles and squares containing P. Run as a script from any directory."""
from itertools import product
from pathlib import Path
import subprocess
import tempfile

from profiles import HERE, OLD, block, graph, links, profiles, require


def central(k, i):
    require(k in "POT", k)
    return k == "P" and i < 2 or k == "T" and i == 0


def circuits(rows, output):
    def pair(a, b, index):
        left, right = list(rows[a].cuts.values()), list(rows[b].cuts.values())
        i, j = divmod(index, len(right))
        return left[i], right[j]

    for line in output.splitlines():
        tag, *raw = line.split()
        values = list(map(int, raw))
        if tag == "T":
            require(len(values) == 3, line)
            for s in product(*(rows[i].occurrences for i in values)):
                yield s, ()
        else:
            require(tag == "S", line)
            a, b, c, d, i, j = values
            for s in product(*pair(a, b, i), *pair(c, d, j)):
                for bits in product((0, 1, -1), repeat=2):
                    chords = tuple((h, s[h][4], h + 2, s[h + 2][4], t)
                                   for h, t in enumerate(bits) if t)
                    yield tuple(p[:4] for p in s), chords


def placement(seq, chords):
    links = [(h, j, (h + 1) % len(seq), seq[(h + 1) % len(seq)][1], (-1)**s)
             for h, (k, i, j, s) in enumerate(seq)]
    links.extend(chords)
    if any(central(seq[h][0], i) and central(seq[g][0], j) for h, i, g, j, _ in links):
        return None
    return tuple(s[0] for s in seq), tuple(links)


def core(kinds, links):
    """Construct the exact union and compute owner masks for all remaining marks."""
    data = [block(k) for k in kinds]
    used = set()
    image = {}
    for i, j, x, y, s in links:
        require((i, j) not in used and (x, y) not in used, links)
        used.update(((i, j), (x, y)))
        for a, b in zip(data[i][1][j], data[x][1][y][::s]):
            image[x, b] = i, a
    ids = {}

    def vertex(i, v):
        k = image.get((i, v), (i, v))
        if k not in ids:
            ids[k] = len(ids)
        return ids[k]

    faces = [[vertex(i, v) for v in f] for i, (ff, _) in enumerate(data) for f in ff]
    g = graph(faces)
    free = []
    for i, (_, mm) in enumerate(data):
        for j, (a, b) in enumerate(mm):
            if (i, j) not in used:
                u, v = vertex(i, a), vertex(i, b)
                owners = sum(1 << t for t, f in enumerate(faces) if u in f and v in f)
                require(owners.bit_count() == 1 + central(kinds[i], j), (kinds, i, j))
                free.append((owners, u, v, int(central(kinds[i], j))))
    edges = [(u, v) for u, row in enumerate(g) for v in sorted(row) if u < v]
    return (int(len(kinds) == 4), len(g), len(faces), len(edges), len(free),
            *(t for e in edges + free for t in e))


def check_cores(rows, output, binary):
    cases = set()
    for seq, chords in circuits(rows, output):
        p = placement(seq, chords)
        if p is not None:
            cases.add(p)
    with tempfile.TemporaryFile("w+") as f:
        print(len(cases), file=f)
        for kinds, links in sorted(cases):
            print(*core(kinds, links), file=f)
        f.seek(0)
        subprocess.run([binary], stdin=f, check=True)


def build(tmp, name):
    binary = tmp / name
    subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                    "-I", tmp, HERE / (name + ".cpp"), "-o", binary], check=True)
    return binary


def main():
    links()
    rows = profiles()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # Import Graph and cover verbatim. The subsequent Role and main
        # routines deal specifically with the earlier O/T census.
        source = (OLD / "short/check.cpp").read_text()
        header, _ = source.split("struct Role {")
        (tmp / "exterior.h").write_text(header)
        text = [str(len(rows))]
        for r in rows:
            for line in r.lines():
                text.append(" ".join(map(str, line)))
        result = subprocess.run([build(tmp, "circuits")], input="\n".join(text) + "\n",
                                stdout=subprocess.PIPE, text=True, check=True)
        check_cores(rows, result.stdout, build(tmp, "core"))


if __name__ == "__main__":
    main()
