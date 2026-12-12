#!/usr/bin/env python3
"""Generate or replay independently checked perfect-matching proof trees."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "certificates"


def partitions(n, lower=3):
    """Nondecreasing parts with no lifted C4, C8 or C16."""
    if not n:
        yield ()
    for m in range(lower, n + 1):
        if m != 4:
            for rest in partitions(n - m, m):
                yield (m,) + rest


def roots(n):
    for parts in partitions(n):
        if n > 16 and 8 in parts:
            continue  # now C32 is permitted too
        # Each edge occurs in exactly two of the three Hamiltonian squares,
        # so one return permutation has positive sign. For n>=16 use that
        # square, whose number of cycles must have the parity of n.
        if n >= 16 and (len(parts) - n) % 2:
            continue
        if len(parts) == 1:
            # The shorter arc between endpoints of the shortest chord.
            for y in range(2, 2 * n + 1, 4):
                yield (y, n)
        else:
            # Any component has a crossing chord in a connected cover.
            # Choose a rare size first to keep the list of target sizes small.
            ordered = list(parts)
            first = min(parts, key=Counter(parts).get)
            ordered.remove(first)
            ordered.insert(0, first)
            for i in range(1, len(ordered)):
                if i == 1 or ordered[i] != ordered[i - 1]:
                    yield (4 * sum(ordered[:i]) + 2, *ordered)


def digest(file):
    h = hashlib.sha256()
    with file.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def compile_cpp(name, work, longer=False):
    program = work / (name + ("32" if longer else ""))
    flags = ["-DLONG_PATHS"] if longer else []
    subprocess.run(["c++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic", *flags,
                    str(ROOT / (name + ".cpp")), "-o", str(program)], check=True)
    return program


def key(args):
    return "_".join(map(str, (sum(args[1:]), *args))) + ".bin.gz"


def prove(args, gen, check, work, cache, fresh):
    proof = work / "current.bin"
    packed = cache / key(args) if cache else None
    params = list(map(str, args))
    with proof.open("wb") as out:
        if packed and packed.exists() and not fresh:
            with gzip.open(packed, "rb") as src:
                shutil.copyfileobj(src, out)
        else:
            subprocess.run([gen] + params, stdout=out, check=True)
    with proof.open("rb") as src:
        run = subprocess.run([check] + params, stdin=src, text=True, check=True,
                             stdout=subprocess.PIPE)
    nodes, c4, c8, c16, c32 = map(int, run.stdout.split())
    if packed and (fresh or not packed.exists()) and cache != STATIC:
        cache.mkdir(parents=True, exist_ok=True)
        tmp = packed.with_suffix(".tmp")
        with proof.open("rb") as src, tmp.open("wb") as dst:
            with gzip.GzipFile(filename="", fileobj=dst, mode="wb", mtime=0) as out:
                shutil.copyfileobj(src, out)
        tmp.replace(packed)
    return dict(args=args, nodes=nodes, c4=c4, c8=c8, c16=c16, c32=c32,
                bytes=proof.stat().st_size, sha256=digest(proof))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=13, choices=range(1, 21))
    parser.add_argument("--cache", type=Path, default=STATIC,
                        help="read or create per-root checkpoints outside the source tree")
    parser.add_argument("--fresh", action="store_true", help="regenerate even cached roots")
    parser.add_argument("--record", type=Path, help="write a new result instead of comparing")
    opt = parser.parse_args()
    cache = opt.cache.resolve()
    if cache == STATIC and not opt.fresh:
        # The static replay through degree 13 needs no generator.
        for d in range(1, min(13, opt.through) + 1):
            for args in roots(d):
                if not (STATIC / key(args)).is_file():
                    raise RuntimeError(f"missing certificate {key(args)}")
    report = []
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        check = compile_cpp("checker", work)
        generators = {}
        for d in range(1, opt.through + 1):
            counts = Counter()
            for args in roots(d):
                longer = d > 16
                if longer not in generators and (opt.fresh or not (cache / key(args)).is_file()):
                    generators[longer] = compile_cpp("generator", work, longer)
                gen = generators.get(longer)
                start = time.monotonic()
                row = prove(args, gen, check, work, cache, opt.fresh)
                report.append(row)
                counts.update({k: row[k] for k in ("nodes", "c4", "c8", "c16", "c32", "bytes")})
                print(f"  {key(args)} {row['nodes']} nodes "
                      f"{time.monotonic() - start:.2f}s", flush=True)
            print(f"d={d} {dict(counts)}", flush=True)
    encoded = json.dumps(report, indent=2) + "\n"
    if opt.record:
        opt.record.write_text(encoded)
    else:
        expected = json.loads((ROOT / "results.json").read_text())
        expected = [r for r in expected if sum(r["args"][1:]) <= opt.through]
        if expected != json.loads(encoded):
            raise RuntimeError("certificate statistics or hashes changed")
    print(f"Verified {len(report)} roots through degree {opt.through}")


if __name__ == "__main__":
    main()
