"""Reduce the remaining orders five and six to at most thirteen faces."""
from check import DYADIC, add, combinations, require, segments
from eight import forced, unhit


def direct(z, h, target):
    if (z.bit_length() - 1 + h) % 2:
        return 0
    require(z << h & target, (bin(z), h))
    return 1


def double(table, ordinary):
    count = 0
    target = DYADIC | DYADIC >> 8 | DYADIC >> 16
    # Two forced three-edge arcs inside a single wide stretch, with
    # a free segment of t positions between them. The other two
    # segments have lengths i,j, oriented away from the protection.
    for t in range(22):
        mid = table[t][3, 3, 0]
        for i in range((21 - t) // 2 + 1):
            j = 21 - t - i
            for (a, b, k), left in table[i].items():
                if b != 3:
                    continue
                for c in (1, 3):
                    right = table[j].get((c, 3, 8 - k))
                    if not right or (a, c) not in ordinary:
                        continue
                    for x in combinations(left, mid):
                        for y in right:
                            z = add(x, y)
                            for h in ordinary[a, c]:
                                count += direct(z, h + 6, target)
    require(count > 0, count)
    return count


def main():
    table = segments(52)
    single = 0
    for k in range(5, 10):
        pending = []
        for s in [*range(14, 28), 52, 53]:
            ordinary = unhit(table, s, k)
            if not ordinary:
                continue
            pending.append(s)
            require(32 - k <= s <= 26, (s, k))
            if k == 9:
                continue  # All six blocks then have bounded order.
            if s == 24:
                require(k == 8, k)
                print("two detours", double(table, ordinary))
                continue
            for z, (lo, hi) in forced(table, s, k, 2, ordinary).items():
                for h in range(lo, hi + 1):
                    single += direct(z, h, DYADIC | DYADIC >> 8)
        print("unit joins", k, "first misses", pending)
    print("one detour", single)
    require(single > 0, single)


if __name__ == "__main__":
    main()
