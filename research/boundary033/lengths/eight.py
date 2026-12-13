"""Order-eight addendum. The ordinary lift has just one protected arc."""
from check import DYADIC, combinations, require, segments


def unhit(table, s, k):
    result = {}
    for (a, c, j), row in table[s - 1].items():
        if k != j or (k == 12 and a == c == 3):
            continue
        for d in range(1, 8 - a - c):
            for z in row:
                if (z.bit_length() - 1 + d) % 2 == 0 and not (z << d) & DYADIC:
                    result.setdefault((a, c), set()).add(d)
    return result


def forced(table, s, k, fixed, ordinary):
    bound = {}
    for t in range((s - fixed) // 2 + 1):
        if s == fixed + 6 and t % 2:
            continue
        other = table[s - fixed - t]
        for (a, b, j), left in table[t].items():
            for c in (1, 3):
                if (a, c) not in ordinary:
                    continue
                for d in (1, 3):
                    if fixed == 3 and (b, d) != (1, 1):
                        continue
                    right = other.get((c, d, k - j))
                    if not right:
                        continue
                    # p between a,c. The other position(s) between b,d.
                    lo = min(ordinary[a, c]) + (3 if fixed == 2 else 5)
                    hi = max(ordinary[a, c]) + (9 - b - d + 8 if fixed == 2 else 13)
                    for z in combinations(left, right):
                        x, y = bound.get(z, (lo, hi))
                        bound[z] = min(lo, x), max(hi, y)
    return bound


def sweep(table, s, k, fixed, ordinary, gain=32):
    count = 0
    pairs = 0
    for t in range(4, gain + 5, 4):
        pairs |= DYADIC >> t
    direct = DYADIC | (DYADIC >> 8)
    for z, (lo, hi) in forced(table, s, k, fixed, ordinary).items():
        for d in range(lo + (z.bit_length() - 1 + lo) % 2, hi + 1, 2):
            v = z << d
            require((v & direct) or (v & (v >> 4) & pairs),
                    (s, k, fixed, d, bin(v)))
            count += 1
    return count


def main():
    table = segments(26)
    total = [0, 0]
    for k in range(8, 13):
        pending = []
        for s in range(k, 28):
            ordinary = unhit(table, s, k)
            if not ordinary:
                continue
            pending.append(s)
            total[0] += sweep(table, s, k, 2, ordinary)
            if k < 12 and s > k:
                total[1] += sweep(table, s, k, 3, ordinary)
        print("unit joins", k, "ordinary misses at orders", pending)
    print("order-eight translations", *total)


if __name__ == "__main__":
    main()
