"""All length sets on a ring with three fixed positions, from order 9 to 34."""


def step(a, b, short, join):
    # Two bitsets of possible prefix lengths, indexed by last option.
    # short = 0 is a fixed option whose length will be added on closure.
    if join:
        a, b = b, a
    return (a | (b << 1)) << short, ((a << 1) | b) << (8 - short) if short else 0


def check():
    # First position fixed. The three layers count additional fixed positions.
    layers = [{(1, 0)}, set(), set()]
    for m in range(2, 35):
        layers = [
            {step(a, b, d, c) for extra in range(min(j, 1) + 1)
             for a, b in layers[j - extra]
             for d in ((0,) if extra else (1, 3)) for c in (0, 1)}
            for j in range(3)
        ]
        if m < 9:
            continue
        # At m=14 it is enough to protect the chord and get a direct hit.
        fixed = 1 if m == 14 else 3
        allowance = 0 if m == 14 else (m + 1) // 2 - 2
        target = sum(1 << length for length in range(8, 8*m + 1, 8)
                     if (1 << (length-1).bit_length()) - length <= 8*allowance)
        closed = {a | (b << 1) for u, v in layers[fixed-1]
                  for a, b in ((u, v), (v, u))}
        odd = sum(1 << k for k in range(1, 8*m + 1, 2))
        count = 0
        for lengths in closed:
            if not lengths or (lengths & odd and lengths & ~odd):
                raise ValueError(("bad parity", m, lengths))
            if not lengths & odd:
                continue  # Adding an odd number of fixed odd lengths would give odd.
            for total in range(fixed, 7*fixed + 1, 2):
                if not (lengths << total) & target:
                    raise ValueError((m, total, lengths))
                count += 1
        if not count:
            raise ValueError(("missing cases", m))
        print("order", m, "fixed", fixed, "detour limit", allowance,
              "closed sets with fixed sums tested", count)


if __name__ == "__main__":
    check()
