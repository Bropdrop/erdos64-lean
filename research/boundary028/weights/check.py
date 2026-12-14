"""Integer certificate for the uncovered-edge estimate at unique turns."""

from pathlib import Path
from runpy import run_path

RIM = run_path(str(Path(__file__).resolve().parents[2] / "boundary027/rim/check.py"))
WEIGHT = {
    "00000000": -748, "00010000": -496, "00011000": -208,
    "00100000": -496, "00100100": -244, "00101000": -244,
    "00110000": -208, "00110100": -52,  "00111000": -52,
    "00111100": 44, "01000000": -496, "01000010": -244,
    "01000100": -244, "01001000": -244, "01001100": 8,
    "01010000": -244, "01010010": 8,  "01010100": 8,
    "01011000": -82, "01011010": 44,   "01011100": 122,
    "10000000": -319, "10000001": 0,    "10000010": -378,
    "10000100": -229,    "10001000": -193, "10001010": -67,
    "10001100": -43,   "10010000": -157,    "10010001": -59,
    "10010010": -67,   "10010100": -67,  "10011000": -67,
    "10011001": -70,  "10011010": 0,    "10011100": -49,
    "10100000": -8,    "10100001": -59,  "10100010": -67,
    "10100100": -67,  "10100101": -118, "10101000": -67,
    "10101001": -118, "10101010": 59,   "10101100": -22,
    "11000000": -264, "11000010": 0,    "11000100": 0,
    "11001000": -67,  "11001010": 59,   "11001100": 5,
    "11010000": -67,  "11010010": 47,   "11010100": 35,
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def canonical(word):
    return max(word, word[::-1])


def hubs(word):
    return {i for i in range(10) if word[i-1] == word[i] == "1"}


def allowed(word):
    h = hubs(word)
    return all((i+3) % 10 not in h for i in h)


def face_check():
    count = 0
    used = set()
    for number in range(1024):
        x = format(number, "010b")
        if not allowed(x):
            continue
        h = hubs(x)
        z = sum(x[i-1] == x[i] == "0" for i in range(10))
        if not h and not z:
            continue  # alternating
        b = sum(x[i] == "1" and x[i-1] == x[(i+1) % 10] == "0" for i in range(10))
        roots = [canonical((x+x)[i+1:i+9]) for i in h]
        used.update(roots)
        require(30*(1+b)+3*z-len(h) <= 114*z + sum(WEIGHT[r] for r in roots), x)
        count += 1
    require(count == 646 and used == set(WEIGHT), (count, used))
    print("nonalternating words", count, "rooted words", len(used))


def transfer(sectors):
    # For each oriented hub-hub spoke, keep the two words read away
    # from its rim end. Reversing the spoke exchanges these two cases.
    special = ("10010101", "10011100")
    reverse = tuple(sorted("1"+w[:0:-1] for w in special))
    result = 0
    for i in range(3):
        pair = tuple(sorted((sectors[i], sectors[i-1][::-1])))
        if pair == special:
            result += 30
        if pair == reverse:
            result -= 30
    return result


def rim_check():
    patterns = list(RIM["candidates"](10))
    require(len(patterns) == 177, len(patterns))
    n = len(patterns)
    adjacent = [0] * n
    bits = [sum(1 << j for j in e) for e, _ in patterns]
    for i, p in enumerate(patterns):
        for j in range(i):
            if RIM["compatible"](p, patterns[j], 10):
                adjacent[j] |= 1 << i

    masks = set()

    def visit(mask, pool):
        masks.add(mask)
        while pool:
            low = pool & -pool
            i = low.bit_length()-1
            pool -= low
            visit(mask | bits[i], pool & adjacent[i])

    visit(0, (1 << n)-1)
    triples = set()
    for mask in masks:
        sectors = [format((mask >> i) & 255, "08b")[::-1] for i in (0, 8, 16)]
        arms = [canonical(w) for w in sectors]
        if all(allowed("1"+a+"1") for a in arms):
            require(sum(WEIGHT[a] for a in arms) + transfer(sectors) <= 0, sectors)
            triples.add(tuple(sorted(arms)))
    require((len(masks), len(triples)) == (24468, 1851), (len(masks), len(triples)))
    print("rim masks", len(masks), "rooted triples", len(triples))


if __name__ == "__main__":
    face_check()
    rim_check()
