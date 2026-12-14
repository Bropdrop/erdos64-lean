#!/usr/bin/env python3
"""Exhaust the suppressed edge words in the seven cluster subgraphs."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import runpy

ARMS = {"D": {1}, "E": {2, 3}, "P": {3, 4}, "T": {2, 5, 6, 7}}
POWERS = (4, 8, 16)
MOTIFS = {
    "triple": [(0, 1)] * 3,
    "two doubles": [(0, 1)] * 2 + [(1, 2)] * 2,
    "double on triangle": [(0, 1)] * 2 + [(0, 2), (1, 2)],
    "K4": [(0, 1), (0, 2), (1, 2), (0, 3), (2, 3), (3, 1)],
    "fan": [(0, 1), (0, 2), (1, 2), (0, 3), (2, 3), (0, 4), (3, 4)],
    "K2,4": [(i, v) for v in range(2, 6) for i in range(2)],
    "K3,3-e": [(0, 1), (0, 2), (3, 1), (3, 2), (0, 4), (3, 4), (1, 5), (2, 5)],
}


def contacts():
    forest = Path(__file__).resolve().parents[2] / "boundary014/forest/check.py"
    ref = runpy.run_path(str(forest))
    for kind, (marks, _, _) in ref["UNITS"].items():
        for start in marks:
            lengths = {l for l, _ in ref["arms"]((kind, start))}
            options = [a for a, need in ARMS.items() if need <= lengths]
            if not options:
                raise ValueError((kind, start, lengths))
            print(kind, start, sorted(lengths), options)
            for end in marks:
                # Internal distance + two contact edges.
                if 1 + len(ref["path"](kind, start, end)) > 7:
                    raise ValueError((kind, start, end))


@lru_cache(None)
def legal(left, right, d):
    return all(a+d+b not in POWERS for a in ARMS[left] for b in ARMS[right])


def words():
    result = []
    for size in range(6):
        level = ["".join(w) for w in product(ARMS, repeat=size)
                 if all(legal(w[i], w[j], j-i)
                        for j in range(size) for i in range(j))]
        print("words", size, level)
        if size == 5 and level:
            raise ValueError("long edge")
        result.extend(level)
    return result


def possible(edges, prefix):
    count = 1 + max(max(e) for e in edges)
    adj = [[] for _ in range(count)]
    label = [None] * count
    for (u, v), word in zip(edges, prefix):
        for letter in word:
            w = len(adj)
            adj[u].append(w)
            adj.append([u])
            label.append(letter)
            u = w
        if v in adj[u]:
            return False
        adj[u].append(v)
        adj[v].append(u)

    def valid(start, here, seen, length):
        for w in adj[here]:
            if w == start and length + 1 in POWERS:
                return False
            if seen & (1 << w):
                continue
            if label[start] and label[w] and not legal(label[start], label[w], length+1):
                return False
            if length + 1 < max(POWERS) and not valid(start, w, seen | (1 << w), length+1):
                return False
        return True

    return all(valid(i, i, 1 << i, 0) for i in range(len(adj)))


def main():
    contacts()
    options = words()
    for name, edges in MOTIFS.items():
        frontier = [()]
        counts = [1]
        for _ in edges:
            frontier = [row + (word,) for row in frontier for word in options
                        if possible(edges, row + (word,))]
            counts.append(len(frontier))
        print(name, counts)
        if frontier:
            raise ValueError((name, frontier[0]))


if __name__ == "__main__":
    main()
