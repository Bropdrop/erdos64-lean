"""Canonicalize the surviving marked piece circuits from check.cpp."""

from collections import Counter
from itertools import permutations, product


def image(kind, mark, code):
    reverse = code % 2
    other = code // 2
    if kind == "O":
        return (other + (-1) ** reverse * mark) % 5
    if not mark:
        return 0
    rail, pos = divmod(mark - 1, 3)
    return 1 + 3 * (rail ^ other) + (2 - pos if reverse else pos)


def canonical(kinds, links):
    def link(i, j, a, b, sign, perm, codes):
        a = image(kinds[i], a, codes[i])
        b = image(kinds[j], b, codes[j])
        sign ^= (codes[i] ^ codes[j]) & 1
        if perm[i] < perm[j]:
            return perm[i], perm[j], a, b, sign
        return perm[j], perm[i], b, a, sign

    return min(
        tuple(sorted(link(*row, perm, codes) for row in links))
        for perm in permutations(range(len(kinds)))
        if "".join(kinds[h] for h in perm) == kinds
        for codes in product(*[range(10 if a == "O" else 4) for a in kinds])
    )


def triangle(word, bits):
    marks = {3: (0, 2), 7: (1, 4), 9: (1, 6), 10: (2, 0)}
    links = []
    for i in range(3):
        j = (i + 1) % 3
        links.append((i, j, marks[word[i]][1], marks[word[j]][0], (bits >> i) & 1))
    return canonical("TTT", links)


def square(chord):
    return canonical("OOOT", [(0, 1, 1, 0, 0), (1, 2, 2, 0, 0), (2, 3, 1, 1, 0),
                             (3, 0, 6, 0, 0), (0, 2, chord, chord-1, 1)])


def main():
    reps = {
        triangle((3, 3, 3), 0): "R",
        triangle((3, 7, 9), 0): "S",
        triangle((3, 7, 9), 3): "V",
        triangle((3, 9, 7), 0): "W",
        triangle((3, 9, 7), 3): "X",
        square(3): "Q",
    }
    counts = Counter()
    for word in [(3, 3, 3), (3, 7, 9), (3, 9, 7), (7, 9, 10), (7, 10, 9), (10, 10, 10)]:
        for bits in [0, 3, 5, 6]:
            counts[reps[triangle(word, bits)]] += 1
    for chord in (3, 4):
        counts[reps[square(chord)]] += 1
    if counts != dict(R=8, S=4, V=4, W=4, X=4, Q=2):
        raise ValueError(counts)
    print("marked circuit representatives", sorted(counts.items()))


if __name__ == "__main__":
    main()
