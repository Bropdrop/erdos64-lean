#!/usr/bin/env python3
"""Integer recurrence for the mixed signed-window theorem."""


def check(a, r, cap, missing):
    h = (a-1)//2
    d = ((2*r+1)*cap + missing + 1)//2
    t = 2*(d-1)
    if (2*d - missing < (2*r+1)*cap or 2*t >= h or d > a//8-5):
        raise ValueError(("distance parameters", a, r, d))
    s = 1
    j = 0
    while s < h:
        z = min(s, h-s)
        s += (z*(h-z-t) + (2*h-t)-1)//(2*h-t)
        j += 1
    group = 2*j+1
    low = r-2*group-12
    cost = a + a//32
    gain = a-3*d-a//32
    margin = low*gain - (2*group+15)*cost - 6*a
    if low < 26 or 2*gain < cost or margin < 0:
        raise ValueError(("length range", a, j, margin))
    return group, margin


def main():
    for first, stop, r, cap in [(4887, 50000, 500, 1),
                                (12626, 50000, 580, 2),
                                (59000, 200000, 650, 8)]:
        rows = [check(a, r, cap, 0 if cap == 1 else a//32)
                for a in range(first, stop)]
        print("cap", cap, "orders", len(rows), "max group", max(j for j, _ in rows),
              "min margin", min(m for _, m in rows))


if __name__ == "__main__":
    main()
