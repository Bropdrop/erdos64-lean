"""Generate the complete O, T, P path table and test orders five and six."""
from itertools import permutations
from pathlib import Path
import subprocess
import tempfile

from profiles import block, paths, require

DIR = Path(__file__).resolve().parent


def canonical(row, spare):
    # Renaming the spare marks preserves all collision signatures.
    def code(a,b):
        data = sorted((x^a,y^b,w,t) for x,y,w,t in row)
        cols = sorted(spare, key=lambda j: tuple(t>>j & 1 for x,y,w,t in data))
        return tuple((x,y,w,sum(((t>>j)&1)<<i for i,j in enumerate(cols)))
                     for x,y,w,t in data)

    return min(code(a,b) for a in (0,1) for b in (0,1))


def table():
    rows = []
    for k, count in [("O",2), ("T",11), ("P",30)]:
        m = len(block(k)[1])
        local = set()
        for i,j in permutations(range(m),2):
            row = list(paths(k,i,j))
            spare = [u for u in range(m) if u not in (i,j)]
            require(all(any(t>>u & 1 for x,y,w,t in row) for u in spare), (k,i,j))
            require(all(1 <= w <= 19 for x,y,w,t in row) and len(row) <= 12, row)
            require(all(any(y == z for x,y,w,t in row) for z in (0,1)), row)
            require(len({(x+y+w)%2 for x,y,w,t in row}) == 1, row)
            local.add(canonical(row, spare))
        require(len(local) == count, (k,len(local)))
        rows.extend(sorted(local))
    return rows


def main():
    with tempfile.TemporaryDirectory() as tmp:
        with (Path(tmp) / "paths.hpp").open("w") as f:
            print("const vector<Arc> paths[] = {", file=f)
            for row in table():
                arcs = ["{" + ",".join(map(str,a)) + "}" for a in row]
                print("  {" + ",".join(arcs) + "},", file=f)
            print("};", file=f)
        binary = Path(tmp) / "signatures"
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        "-I", tmp, str(DIR / "signatures.cpp"), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], check=True)


if __name__ == "__main__":
    main()
