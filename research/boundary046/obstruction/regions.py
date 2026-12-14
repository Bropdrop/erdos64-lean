"""Check every exceptional rooted graph and its exact terminal spectra."""
from itertools import combinations, permutations
from pathlib import Path

PAIRS = [(1, 2), (1, 3), (2, 3)]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def graph(n, text):
    g = {i: set() for i in range(1, n+1)}
    for word in text.split():
        u, v = map(int, word)
        require(u != v and v not in g[u], word)
        g[u].add(v)
        g[v].add(u)
    return g


def expand(g, u):
    """Expand a trivalent nonterminal into a triangle."""
    x, y = len(g)+1, len(g)+2
    a, b, c = sorted(g[u])
    g[b].remove(u)
    g[b].add(x)
    g[c].remove(u)
    g[c].add(y)
    g[u], g[x], g[y] = {a, x, y}, {b, u, y}, {c, u, x}


def inspect(name, g, endpoints):
    n = len(g)
    require({v for v in g if len(g[v]) == 2} == {1, 2, 3}, name)
    require(all(len(g[v]) >= 3 for v in g if v > 3), name)
    require(all(i != j and i in g[j] for i in g for j in g[i]), name)
    cycles = set()
    paths = {pair: set() for pair in PAIRS}

    def walk(s, u, seen):
        if len(seen) >= 3 and s in g[u]:
            cycles.add(len(seen))
        if (s, u) in paths:
            paths[s, u].add(len(seen))
        for j in g[u] - seen:
            walk(s, j, seen | {j})

    for v in g:
        walk(v, v, {v})
    require(all(c & (c-1) for c in cycles), cycles)
    for pair, (lo, hi) in zip(PAIRS, endpoints, strict=True):
        require(paths[pair] == set(range(lo, hi+1)), (name, pair, paths[pair]))
    print(name, "order", n, "cycles", sorted(cycles), "path intervals", endpoints)


def matches(g, site, masks, types):
    n = len(g)
    if n != len(masks):
        return False
    for ports in permutations((1, 2, 3)):
        for others in permutations(range(4, n+1)):
            perm = (0,) + ports + others
            if site and types[perm[site]-1] != "1":
                continue
            if all(sum(1 << perm[j] for j in g[i]) + int(i <= 3) ==
                   masks[perm[i]-1] for i in g):
                return True
    return False


def main():
    a = graph(6, "14 15 24 25 34 36 46 56")
    b = graph(8, "14 15 26 27 36 38 45 47 48 56 78")
    seen = set()
    for line in Path(__file__).with_name("counts.txt").read_text().splitlines():
        if not line.startswith("survivor "):
            continue
        _, order, _, high, _, types, _, *rows = line.split()
        rows = list(map(int, rows))
        require(len(rows) == int(order)-1 == len(types) and high == "1", line)
        if sorted(types) == sorted("000100") and matches(a, 5, rows, types):
            seen.add("A")
        elif types == "00000000" and matches(b, None, rows, types):
            seen.add("B")
        else:
            raise ValueError(line)
    require(seen == {"A", "B"}, seen)
    expand(a, 5)
    k = graph(5, "14 15 24 25 34 35")
    expand(k, 5)
    inspect("K", k, [(3, 7)]*3)
    inspect("A", a, [(3, 8)]*3)
    inspect("B", b, [(4, 8), (4, 8), (3, 8)])
    # Check every three-term and four-term common sum.
    for size, expected in [(3, ["111", "133", "177"]), (4, ["1113", "1337"])]:
        found = []
        for indices in combinations(range(size+3), 3):
            a1, a2, a3 = indices
            counts = (a1, a2-a1-1, a3-a2-1, size+2-a3)
            lo = sum(m*x for m, x in zip(counts, (1, 2, 4, 6)))
            hi = sum(m*x for m, x in zip(counts, (1, 3, 7, 15)))
            if not any(lo <= p <= hi for p in (4, 8, 16, 32)):
                found.append("".join(t*m for m, t in zip(counts, "137W")))
        require(sorted(found) == expected, found)
        print("surviving multisets of size", size, expected)


if __name__ == "__main__":
    main()
