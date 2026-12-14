"""Verify the symbolic five-edge obstruction in FIVE.md for every h >= 5."""

from itertools import product

# Pairs are (alpha, gamma). The final possibility has even routes.
TYPES = [(-1, -1), (-1, 0), (0, -1), (0, 0), (-1, 1)]
WITNESSES = [
    "ijrqwsz iwszvx iwszvx iwqptsz iwszjrqptyvx",
    "iwqpsz ijzstw iwtyvx iwqpsz iwtyrqpszvx",
    "iwqpsz iwtyvx iwtyvx iwqpsz iwtyrqpszvx",
    "ijrqwsz iwszvx iwszvx ijrqwstyvz iwszjrqptyvx",
    "iwtyvxjrqpsz iwqpszjryvx iwqpszjryvx iwtyvxjrqpsz ijrqwtyvx",
]


def require(ok, context):
    if not ok:
        raise ValueError(context)


def contact_types():
    # s = alpha + gamma, t = alpha - gamma
    found = set()
    for delta in (0, 1):
        for s, t in product(range(-2 - delta, delta + 1), range(delta - 2, 3 - delta)):
            if (s + t) % 2 or s == -2 - delta or abs(t) == delta:
                continue
            pair = ((s + t) // 2, (s - t) // 2)
            if pair == (1, -1) and delta == 0:  # excluded via the arc of B
                continue
            found.add((pair, delta))
    require(found == {(pair, int(pair[0] == pair[1])) for pair in TYPES}, found)


def core(first, second):
    # Coefficient pairs represent c*h + d. Along A, ry has length 2*h-5.
    edges = {e: (0, 1) for e in "yv vx xp pq qr vz qw st ij".split()}
    edges["ry"] = (2, -5)
    alpha, gamma = first
    u, o = "ts" if alpha == gamma else "st"
    edges.update({"zs": (1, gamma - 1), "yt": (1, -2 - gamma),
                  "p" + u: (1, alpha), "w" + o: (1, -3 - alpha)})
    alpha, gamma = second
    u, o = "ji" if alpha == gamma else "ij"
    edges.update({"wi": (1, gamma - 1), "rj": (1, -2 - gamma),
                  "x" + u: (1, alpha), "z" + o: (1, -3 - alpha)})
    require(len(edges) == 18, edges)
    require(all(c >= 0 and 5*c + d > 0 for c, d in edges.values()), edges)
    return {frozenset(e): length for e, length in edges.items()}


def main():
    contact_types()
    count = 0
    for i, j in product(range(5), repeat=2):
        lengths = core(TYPES[i], TYPES[j])
        word = WITNESSES[i].split()[j]
        require(len(word) >= 3 and len(word) == len(set(word)), word)
        edges = [frozenset(pair) for pair in zip(word, word[1:] + word[0])]
        if i == j == 4:
            # Only in this case may extra contacts exist. Avoid both long arms.
            require(not ({frozenset("zs"), frozenset("wi")} & set(edges)), word)
        length = tuple(map(sum, zip(*(lengths[e] for e in edges))))
        require(length in {(4, -4), (8, -8)}, (i, j, length))
        count += 1
    print(f"verified {count} simple core cycles, lengths 4h-4 or 8h-8 for every h >= 5")


if __name__ == "__main__":
    main()
