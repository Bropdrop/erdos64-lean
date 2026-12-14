#!/usr/bin/env python3
"""Reconstruct the frontier and replay every terminal completion subtree."""
import argparse
import concurrent.futures
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
CAP, DEPTH = 23, 6
CERT = HERE / "frontier.txt"


def evaluate(binary, seed, *args):
    return subprocess.check_output([binary, str(CAP), str(seed), *map(str, args)], text=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--checkpoints", type=Path,
                        help="resume locally generated results by source digest and branch")
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("positive worker count required")
    with tempfile.TemporaryDirectory() as temp:
        binary = Path(temp) / "search"
        source = HERE / "search.cpp"
        subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-O3",
                        str(source), "-o", str(binary)], check=True)
        expected = CERT.read_text().splitlines()
        tasks = []
        for seed in (0, 1):
            for row in evaluate(binary, seed, "--frontier", DEPTH).splitlines():
                prefix = tuple(map(int, row.split()))
                if len(prefix) != DEPTH:
                    raise ValueError("wrong prefix depth")
                tasks.append((seed, *prefix))
        if len(set(tasks)) != len(tasks) or len(tasks) != len(expected):
            raise ValueError("frontier count mismatch")
        folder = Path(temp)
        if args.checkpoints:
            key = hashlib.sha256(source.read_bytes()).hexdigest()
            folder = args.checkpoints / f"{key}-{CAP}-{DEPTH}"
            folder.mkdir(parents=True, exist_ok=True)

        def replay(index):
            task = tasks[index]
            path = folder / (".".join(map(str, task)) + ".log")
            if not path.exists():
                output = evaluate(binary, *task)
                tmp = path.with_suffix(".tmp")
                tmp.write_text(output)
                os.replace(tmp, path)
            row = path.read_text().rstrip("\n")
            if row != expected[index]:
                raise ValueError(("subtree mismatch", task, row, expected[index]))
            values = row.split()
            return int(values[values.index("nodes")+1]), int(values[values.index("leaves")+1])

        with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
            counts = list(pool.map(replay, reversed(range(len(tasks)))))
        print("cap", CAP, "prefix depth", DEPTH, "jobs", len(tasks), "reported nodes",
              sum(n for n, _ in counts), "reported leaves", sum(n for _, n in counts))
        print("frontier sha256", hashlib.sha256(CERT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
