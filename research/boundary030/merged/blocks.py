"""Joining the six short representatives. See README.md."""
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "doubles"))
from check import block as base, graph, join, require

CODES = {0: (0, 1), 1: (0, 2), 3: (0, 2), 7: (1, 4), 9: (1, 6), 10: (2, 0)}


def links(word, mask, chord=0):
    kinds = ''.join("O" if code < 2 else "T" for code in word)
    edges = []
    for i, code in enumerate(word):
        j = (i + 1) % len(word)
        a = CODES[code][1]
        b = CODES[word[j]][0]
        t = ((mask >> i) & 1) ^ (kinds[i] == "T" and not a) ^ (kinds[j] == "T" and not b)
        edges.append((i, a, j, b, (-1) ** t))
    if chord:
        edges.append((0, chord, 2, chord - 1, -1))
    return kinds, edges


def build(kinds, edges):
    result = base(kinds[0])
    remaining = [(0, t) for t in range(len(result[1]))]
    for h, k in enumerate(kinds[1:], 1):
        matches = []
        for i, a, j, b, s in edges:
            if i == h and j < h:
                matches.append((remaining.index((j, b)), a, s))
            elif j == h and i < h:
                matches.append((remaining.index((i, a)), b, s))
        current = base(k)
        result = join(result, current, matches)
        remaining = [t for u, t in enumerate(remaining) if all(u != i for i, j, s in matches)]
        remaining += [(h, t) for t in range(len(current[1])) if all(t != j for i, j, s in matches)]
    return result


def short(word, mask=0, chord=0):
    return build(*links(word, mask, chord))


@lru_cache(None)
def block(k):
    if k == "R":
        return short((3, 3, 3))
    if k == "Q":
        return short((0, 1, 0, 9), 0, 3)
    if k in ("S", "V", "W", "X"):
        return short((3, 7, 9) if k in "SV" else (3, 9, 7), 3 if k in "VX" else 0)
    return base(k)


def double_rows(rows):
    """One placement per rotation/reflection orbit of the O piece."""
    shapes = set()
    for row in rows:
        _, k, h, *raw = row.split()
        i, j, s, u, v, t = map(int, raw)
        require(h == "O" and k in "RSVWX" and i < u, row)
        shapes.add((k, i, u, ((v - j) * (-1) ** s) % 5, (-1) ** (s ^ t)))
    return sorted(shapes)


def check_doubles(rows):
    # One crossed link from the triangle of D to the ordinary side of
    # another D. Avoid a possible second link on the ordinary side of D.
    first = set()
    second = set()
    shapes = double_rows(rows)
    for k, i, u, v, sign in shapes:
        f, marks = join(block(k), block("O"), [(i, 0, 1), (u, v, sign)])
        g = graph(f)
        require(len(marks) == 16, marks)
        spare = [sum(1 << x for x in e) for e in marks[13:]]
        for number, (start, end) in enumerate(marks):
            lengths = [set() for _ in spare]

            def visit(z, d, seen):
                if z == end:
                    if d > 1:
                        for j, mask in enumerate(spare):
                            if number >= 13 or not (seen & mask):
                                lengths[j].add(d)
                    return
                for w in g[z]:
                    if not (seen >> w) & 1:
                        visit(w, d + 1, seen | (1 << w))

            visit(start, 0, 1 << start)
            if number < 13:
                first.update(map(frozenset, lengths))
            else:
                second.add(frozenset(lengths[0]))
    for x in first:
        for y in second:
            require(any(a + b in (16, 32, 64) for a in x for b in y), (x, y))
    result = (len(shapes), len(first), len(second))
    require(result == (119, 507, 54), result)
    print("D shapes", len(shapes), "crossed return sets", len(first), len(second))


def main():
    import subprocess
    import tempfile

    data = []
    for k in "OTBURSVWXQ":
        f, marks = block(k)
        g = graph(f)
        data.append(f"{k} {len(g)} {len(marks)}")
        for adj in g:
            data.append(" ".join(map(str, [len(adj), *sorted(adj)])))
        data.extend(f"{x} {y}" for x, y in marks)
    with tempfile.TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "links")
        source = str(Path(__file__).with_name("links.cpp"))
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        source, "-o", binary], check=True)
        result = subprocess.run([binary], input="\n".join(data), text=True,
                                stdout=subprocess.PIPE, check=True)
    rows = []
    for line in result.stdout.splitlines():
        if line.startswith("CASE "):
            rows.append(line)
        else:
            print(line)
    require(rows == Path(__file__).with_name("cases.txt").read_text().splitlines(), "cases")
    check_doubles(rows)


if __name__ == "__main__":
    main()
