"""Triangles of straight circuits containing a repeated pair of lengths 4 and 6."""

from itertools import product


def admits_power(order, far):
    possible = {0}
    for i in range(order):
        choices = (4, 5) if i < far else (3, 6)
        possible = {a + b for a in possible for b in choices}
    return any(n >= 4 and n & (n-1) == 0 for n in possible)


def check():
    count = 0
    for z in range(3, 9):
        for j in range(1, z):
            # ca, da record whether the chosen halves of C,D are preferred.
            # cx, dy are the preferred endpoint indices at x,y.
            # near is the index one step from y. zx, zy prefer arcs of Z.
            for ca, da, cx, dy, near, zx, zy in product(range(2), repeat=7):
                count += 1
                for endpoint, arc in product(range(2), repeat=2):
                    m = 1 + (1 if endpoint == near else 2) + (j, z-j)[arc]
                    f = ((not (ca and da)) +
                         (endpoint != cx or arc != zx) +
                         (endpoint != dy or arc != zy))
                    if admits_power(m, f):
                        break
                else:
                    raise ValueError((z, j, ca, da, cx, dy, near, zx, zy))
    print("Triangles with a doubled pair, ordered cases", count)


if __name__ == "__main__":
    check()
