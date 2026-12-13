#!/usr/bin/env python3
"""Check every order below the analytic signed-window threshold."""

def check(k):
    r = 126
    h = k-1 if k % 2 else k//2
    b = r if k % 2 else 2*r+1
    d = (b+1)//2
    t = (4 if k % 2 else 2)*(b-1)
    if 2*d >= k-2-k//2 or 2*t >= h:
        raise ValueError(("contacts or offsets", k))
    j = 0
    s = 1
    while s < h:
        small = min(s, h-s)
        s += (small*(h-small-t)+2*h-t-1)//(2*h-t)
        j += 1
    low = r-2*j+1
    gain = k-1-3*d
    cost = 1+3*(k//2)-k
    margin = 2*low*gain+3*(k-2)-j*(k+2)-2*(j+2)*cost
    if (4*j > k-2 or low < j or gain < cost or
            low*gain-j*cost < cost or margin < 0):
        raise ValueError(("range", k, j, margin))
    return j, margin


def main():
    for start in (1221, 2464):
        rows = [check(k) for k in range(start, 11200, 2)]
        print("first k", start, "orders", len(rows), "largest J", max(j for j, _ in rows),
              "minimum doubled margin", min(m for _, m in rows))


if __name__ == "__main__":
    main()
