#!/usr/bin/env python3
"""Replay the isolated-pair proof and the additional local checks."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary029"
CHECKS = [
    "lifts/check.cpp", "arithmetic/check.py", "small/check.py", "small/triangle.py",
    "small/square.py", "small/control.py", "five/check.py", "pieces/pairs.py", "short/control.py", "six/check.py",
    "exits/centers.py", "exits/check.py", "exits/extensions.py", "mixed/check.cpp", "hubs/check.py",
]


def sources():
    files = [Path(__file__).resolve(), ROOT / "Erdos64/OddJoins.lean"]
    for folder in (DIR, ROOT / "research/boundary028"):
        files += sorted(p for p in folder.rglob("*") if p.suffix in {".md", ".cpp", ".py", ".txt"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def lifts_match(log):
    """Compare all counts and make the interface to six/check.py explicit."""
    exceptions = []
    for line in log.splitlines():
        if line.startswith("tilings "):
            _, word, width, bits, shortcut, odd, pair, count = line.split()
            if pair != "1":
                if (word, width, shortcut, pair, count) != ("111441", "34", "0", "0", "1"):
                    return False
                exceptions.append((int(bits), int(odd)))
    return (log == (DIR / "lifts/counts.txt").read_text() and
            sorted(exceptions) == [(34, 60), (39, 27), (43, 27), (46, 60),
                                   (51, 27), (54, 60), (58, 60), (63, 27)])


def run(check):
    source = str((DIR / check).relative_to(ROOT))
    commands = [["python3", "-B", source]]
    if check.endswith(".cpp"):
        commands = [["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                     source, "-o", "{tmp}/check"], ["{tmp}/check"]]
    rows = []
    with tempfile.TemporaryDirectory() as temp:
        for command in commands:
            result = subprocess.run([s.format(tmp=temp) for s in command], text=True,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
            rows.append(dict(check=check, argv=command, exit_code=result.returncode, log=result.stdout))
            print(check, *command, "exit", result.returncode, flush=True)
            if result.returncode:
                print(result.stdout)
                break
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary029.json")
    args = parser.parse_args()
    # extensions.py compiles and invokes exits/cover.cpp.
    if set(CHECKS) | {"exits/cover.cpp"} != {
            str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.suffix in {".py", ".cpp"}}:
        raise SystemExit("Unexpected packet 029 inventory")
    hashes = sources()
    with ThreadPoolExecutor(max_workers=3) as pool:
        batches = list(pool.map(run, CHECKS))
    rows = [row for batch in batches for row in batch]
    matched = lifts_match(batches[0][-1]["log"])
    passed = matched and all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Isolated pairs of ten-cycles under full coverage and missing turns",
                  source_sha256=hashes, lifts_match=matched, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
