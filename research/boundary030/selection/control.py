"""Rational upper certificate for the all-theta selection obstruction."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product


# Interval endpoints in units 10^-8, then tangent coordinates in units 10^-5.
ROWS = [
    (1, 31251, 28696, 71102, 11850),
    (31251, 62501, 28639, 71012, 11834),
    (62501, 125001, 28611, 70897, 11813),
    (125001, 250001, 28554, 70750, 11781),
    (250001, 500000, 28478, 70541, 11736),
    (500000, 1000000, 28371, 70244, 11666),
    (1000000, 7187500, 27911, 68868, 11251),
    (7187500, 13375000, 27478, 67390, 10655),
    (13375000, 25750000, 27064, 65742, 9830),
    (25750000, 38125000, 26665, 63872, 8721),
    (38125000, 44312500, 26421, 62546, 7844),
    (44312500, 50500000, 26274, 61666, 7227),
    (50500000, 56687500, 26135, 60775, 6578),
    (56687500, 59781250, 26036, 60093, 6067),
    (59781250, 62875000, 25971, 59630, 5714),
    (62875000, 65968750, 25907, 59159, 5349),
    (65968750, 69062500, 25843, 58678, 4972),
    (69062500, 72156250, 25781, 58186, 4582),
    (72156250, 75250000, 25718, 57682, 4178),
    (75250000, 78343750, 25656, 57164, 3760),
    (78343750, 81437500, 25594, 56631, 3325),
    (81437500, 84531250, 25531, 56081, 2872),
    (84531250, 87625000, 25467, 55512, 2401),
    (87625000, 93812500, 25371, 54619, 1655),
    (93812500, 100000000, 25237, 53340, 578),
]


@lru_cache(None)
def basic(t):
    """Bounds for log(t) on [1,2] from 24 terms of the atanh expansion."""
    if not 1 <= t <= 2:
        raise ValueError(t)
    w = (t-1)/(t+1)
    partial = 2*sum(w**(2*i+1)/(2*i+1) for i in range(24))
    tail = 2*w**49/(49*(1-w*w))
    scale = 10**25
    return (F((scale*partial)//1, scale), F(1+(scale*(partial+tail))//1, scale))


def up(z, t):
    """Upper bound for z log(t), accounting for the sign of z."""
    t = F(t)
    if t <= 0:
        raise ValueError(t)
    k = 0
    while t < 1:
        t *= 2
        k -= 1
    while t > 2:
        t /= 2
        k += 1
    return z*basic(t)[z > 0] + z*k*basic(F(2))[z*k > 0]


def minus(x, t):
    """Tangent to -h at t, evaluated at x."""
    return up(-x, t) + t - x


def check(s, mid, hi, anchor, point):
    a, b, c = point
    u, v, w = anchor
    # The concave, normalized part uses supporting planes at the anchor.
    total = up((2-a-b)/2, hi) + up(1, 2) + up(b, 3)
    total += minus(a, u) + minus(c, w) + minus(b-c, v-w)
    total += minus(1-a-b, 1-u-v) + up(3-b, 3-v) + v-b
    total += minus(2+a-b, 2+u-v)/2
    # Evaluate the remaining secant/tangents at s, one of the two endpoints.
    rest = up(6-3*s, 6-3*s) + up(-6, 6) + up(F(5, 2), 5)
    rest += minus(1-s*(1+c), 1-mid*(1+w))
    rest += minus(5-s*(2+a+b-2*c), 5-mid*(2+u+v-2*w))/2
    return total + rest/s


def main():
    last = 1
    count = 0
    for lo, hi, a, b, c in ROWS:
        if not (lo == last < hi and a > 0 and 0 < c < b and a+b < 100000):
            raise ValueError((lo, hi, a, b, c))
        last = hi
        anchor = [F(z, 100000) for z in (a, b, c)]
        lo, hi = F(lo, 10**8), F(hi, 10**8)
        vertices = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 1)]
        for s, vertex in product((lo, hi), vertices):
            bound = check(s, (lo+hi)/2, hi, anchor, tuple(map(F, vertex)))
            if bound >= -F(1, 100):
                raise ValueError((lo, hi, vertex, bound))
            count += 1
    if last != 10**8:
        raise ValueError(last)
    print("intervals", len(ROWS), "vertices checked", count, "normalized rate below -1/100")


if __name__ == "__main__":
    main()
