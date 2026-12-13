"""Cover tests for simultaneous exits from three- and four-edge stems."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from check import build, good, pairs, require

CASES = []


def exclude(name, g):
    labels = {x: i for i, x in enumerate(g)}
    edges = [f"{labels[x]} {labels[y]}" for x in g for y in g[x] if x < y]
    CASES.append(" ".join([name, str(len(g)), str(len(edges)), *edges]))


def cycles(g):
    def walk(x, path):
        for y in g[x]:
            if y == start and len(path) > 2 and path[1] < x:
                yield path
            elif y > start and y not in path:
                yield from walk(y, path+[y])

    for start in g:
        yield from walk(start, [start])


def faces(g):
    return [{tuple(sorted((x, y))) for x, y in zip(p, p[1:]+p[:1])}
            for p in cycles(g) if len(p) == 10]


def overlapping(g):
    f = faces(g)
    for a in f:
        for p, q in combinations([a & b for b in f if len(a & b) == 3], 2):
            if len(p & q) == 1:
                return True
    return False


def control(name, g):
    lengths = set(map(len, cycles(g)))
    require(min(lengths) == 10 and all(k % 8 for k in lengths), (name, lengths))
    use = Counter(e for f in faces(g) for e in f)
    require(all((x, y) in use for x in g for y in g[x] if x < y), name)
    remaining = {x for x in g if len(g[x]) == 2}
    sizes = []
    while remaining:
        start = next(x for x in remaining if len(g[x] & remaining) == 1)
        path = [start]
        while True:
            x = path[-1]
            remaining.remove(x)
            if not remaining & g[x]:
                break
            y, = remaining & g[x]
            path.append(y)
        sizes.append(len(path))
        if name == "both33":
            require(len(path) % 2 == 0, path)
            for x, y in zip(path[::2], path[1::2]):
                require(use[tuple(sorted((x, y)))] <= 2, path)
    if name == "both33":
        require(max(use.values()) == 3 and len(faces(g)) == 6, name)
    print("control", name, sorted(lengths), sorted(sizes), flush=True)


def three():
    a = [0, 4, 5, 6, 7, 8, 9, 3]
    b = [0, 10, 11, 12, 13, 14, 15, 3]
    core = [[0, 1, 2, 3], a, b]
    for name, target in [("LC", (1, 2, 9)), ("LL", (1, b[3], 6)),
                         ("same", (2, a[-4], 6)), ("different", (2, b[-4], 6))]:
        surviving = []
        for p, q, key in pairs((1, a[3], 6), target):
            g = build(core+[p, q])
            if not good(g):
                continue
            surviving.append(key)
            if name == "LL" or (name == "LC" and key == (1,)):
                exclude("3"+name+str(key[0]), g)
            elif name in ("same", "different"):
                require(not key, name)
                control(name, g)
        print("three", name, surviving, flush=True)

    left = [1, 16, 17, 18, 19, 20, a[3]]
    for rail, h, j in product((a, b), (3, 4), (3, 4)):
        right = [2, 21, 22, 23, 24, 25, rail[-4]]
        central = left[:h+1] + list(range(30, 38-h-j)) + right[:j+1][::-1]
        g = build(core+[left, right, central])
        require(good(g) == (rail == a and h == j == 3), (rail, h, j))
        if good(g):
            control("both33", g)
            all_four = build(core+[left, right, central, [10, 40, 41, 42, 43, 15]])
            control("all4", all_four)
            use = Counter(e for f in faces(all_four) for e in f)
            require([use[i, i+1] for i in range(3)] == [4, 4, 4], use)

    c = left[:4]+[30, 31, 32, 33, 34, 2]
    d = left[:5]+[40, 41, 42, 34, 2]
    control("prefix3", build(core+[left, c]))
    control("prefix4", build(core+[left, d, [20, 50, 51, 52, 53, 54, 9]]))
    control("two", build(core+[left, c, d, [20, 50, 51, 52, 53, 54, 42]]))


def four():
    a = [0, 5, 6, 7, 8, 9, 4]
    b = [0, 10, 11, 12, 13, 14, 4]
    core = [list(range(5)), a, b]

    def inspect(name, first, second, allowed):
        surviving = []
        for p, q, key in pairs(first, second):
            g = build(core+[p, q])
            if not good(g):
                continue
            if overlapping(g):
                print("overlap", name, key, flush=True)
                continue
            surviving.append(key)
            if name == "4LC3" and key == (4,):
                exclude("no5_4LC34", g)
            if key not in allowed:
                exclude(name+"_"+str(len(surviving)), g)
        require(all(k in surviving for k in allowed), (name, allowed, surviving))
        print("four", name, surviving, flush=True)

    for f, h, key in pairs((1, a[2], 7), (1, b[2], 7)):
        g = build(core+[f, h])
        require(not good(g) or overlapping(g), key)
    for t in (3, 5):
        inspect("4LC"+str(t), (1, a[t-1], 10-t), (1, 2, 9),
                [(4,)] if t == 3 else [])
    for t, s in ((3, 3), (3, 5), (5, 5)):
        for name, rail in (("same", a), ("different", b)):
            if rail == a and t == s == 5:
                continue  # exact two-edge intersection on the common rail
            first = (1, a[t-1], 10-t)
            second = (3, rail[-s], 10-s)
            if first[1] == second[1]:
                first = (first[1], 1, 10-t)
                second = (second[1], 3, 10-s)
            inspect("4"+name+str(t)+str(s), first, second,
                    [(1,)] if name == "same" and (t, s) == (3, 5) else [])


def stem_sizes():
    def path(x, y):
        return ([2] + [2*(2**i)+(x >> (4-i)) for i in range(1, 5)]
                + [3*(2**i)+(y >> (4-i)) for i in range(4, 0, -1)] + [3, 2])

    def possible(extra):
        labels = [(0, 0), (2, 8), (8, 1)] + list(extra)
        for (x, y), (a, b) in combinations(labels, 2):
            if 8 - (x ^ a).bit_length() - (y ^ b).bit_length() not in (0, 2, 3, 4):
                return False
        g = build([path(*pair) for pair in labels])
        return good(g) and not overlapping(g)

    pool = [z for z in product(range(4), range(16)) if z not in ((0, 0), (2, 8))]
    singles = [z for z in pool if possible([z])]
    require(singles == sorted(list(product([0, 3], range(12, 16)))+[(3, 2), (3, 3)]), singles)
    require(not any(possible(pair) for pair in combinations(pool, 2)), pool)
    print("whole-stem extensions", len(pool), len(singles), 0, flush=True)

    left = path(8, 1)
    extra = [left[:4]+[100, 101, 102, 103, 104, 4, 2],
             left[:5]+[105, 106, 107, 104, 4, 2],
             [49, 120, 121, 122, 123, 124, 107]]
    high = build([path(0, 0), path(2, 8), path(3, 12), left] + extra)
    control("five", high)
    use = Counter(e for f in faces(high) for e in f)
    require([use[e] for e in [(2, 3), (2, 4), (4, 8)]] == [4, 5, 3], use)


if __name__ == "__main__":
    three()
    four()
    stem_sizes()
    require(len(CASES) == 8, len(CASES))
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "cover"
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        str(Path(__file__).with_name("cover.cpp")), "-o", str(exe)], check=True)
        result = subprocess.run([str(exe)], input="\n".join(CASES)+"\n", text=True,
                                check=True, stdout=subprocess.PIPE)
        lines = result.stdout.splitlines()
        print(result.stdout, end="")
        require([line.split()[0] for line in lines] ==
                [line.split()[0] for line in CASES], result.stdout)
