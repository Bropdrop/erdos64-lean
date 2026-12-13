"""Residue sets for six ten-cycles and odd path contacts."""


def move(mask, cost):
    r = cost % 8
    return ((mask << r) | (mask >> (8-r))) & 255


def check():
    widths = (1, 3, 5)
    states = {(1, 0, a) for a in widths}
    for length in range(1, 7):
        new = set()
        for x, y, incoming in states:
            for outgoing in widths:
                total = 10 - incoming - outgoing
                # Position zero uses the shorter of the two complementary arcs.
                for d in range(1, total//2 + 1):
                    for p, q in ((x, y), (y, x)):
                        left = move(p | move(q, incoming), d)
                        right = move(q | move(p, incoming), total - d)
                        new.add((left, right, outgoing))
        states = new
        closed = {p | move(q, w) for x, y, w in states
                  for p, q in ((x, y), (y, x))}
        print(length, "positions", len(states), "states, minimum residues",
              min(mask.bit_count() for mask in closed))
    if closed != {0x55, 0xaa}:
        raise ValueError(closed)


if __name__ == "__main__":
    check()
