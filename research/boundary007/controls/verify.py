#!/usr/bin/env python3
"""Check every path for the two controls without invoking the generator."""

from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


def pair(x, y):
    return min(x, y), max(x, y)


def edges(prefix, v=None):
    a, b, c, d, u, w = (prefix + x for x in "abcduw")
    v = v or prefix + "v"
    return {pair(x, y) for tri in [(v, a, c), (w, b, d)]
            for x, y in combinations(tri, 2)} | {pair(a, b), pair(c, u), pair(d, u)}


def graph(name):
    if name == "F3":
        graph_edges = edges("00", "X") | edges("01") | edges("10") | edges("11")
        graph_edges |= edges("20") | edges("21")
        graph_edges |= {pair("X", "10v"), pair("X", "20v")}
        graph_edges |= {pair(i + "0w", i + "1v") for i in "012"}
        graph_edges |= {pair(i + "1w", "Y") for i in "012"}
        expected = {2: 6, 3: 36, 4: 1}
    elif name == "H15":
        graph_edges = edges("A") | edges("B")
        graph_edges |= {pair("Av", "Bv"), pair("Aw", "Z"), pair("Z", "Bw")}
        expected = {2: 3, 3: 12}
    else:
        raise ValueError("unknown control")
    vertices = {z for e in graph_edges for z in e}
    adj = {x: set() for x in vertices}
    for x, y in graph_edges:
        require(x < y, "loop or misordered edge")
        adj[x].add(y)
        adj[y].add(x)
    require(Counter(map(len, adj.values())) == expected, "degree sequence")
    return adj


def check():
    adj = {name: graph(name) for name in ["F3", "H15"]}
    pending = {name: set(combinations(sorted(g), 2)) for name, g in adj.items()}
    counts = {name: Counter() for name in adj}
    for line in (ROOT / "paths.txt").read_text(encoding="ascii").splitlines():
        name, *path = line.split()
        require(name in adj, "wrong name")
        g = adj[name]
        require(len(path) in (3, 5, 9, 17), "length is not a permitted power plus one")
        x, y = path[0], path[-1]
        require((x, y) in pending[name], "wrong endpoints or duplicate")
        require(len(set(path)) == len(path), "repeated vertex")
        require(all(b in g[a] for a, b in zip(path, path[1:])), "missing edge")
        if len(path) == 3:
            z = path[1]
            require(z[-1] in ("a", "b") and len(g[z]) == 3, "exception not permanent")
        pending[name].remove((x, y))
        counts[name][len(path) - 1] += 1
    for name in sorted(adj):
        require(not pending[name], "missing pair")
        print(name, "pair counts by length", sorted(counts[name].items()))


if __name__ == "__main__":
    check()
